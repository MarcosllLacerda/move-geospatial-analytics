"""Metric-space analyses and explicit statistical assumptions."""
import h3
import networkx as nx
import numpy as np
import shapely
from pyproj import Transformer
from scipy.stats import chi2, linregress, norm, pearsonr, spearmanr, t
from shapely.geometry import LineString, MultiPoint, Point, Polygon, mapping
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import adjusted_rand_score, calinski_harabasz_score, davies_bouldin_score, silhouette_score
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

from .config import METRIC_CRS, WEB_CRS

TO_WEB = Transformer.from_crs(METRIC_CRS, WEB_CRS, always_xy=True)
TO_METRIC = Transformer.from_crs(WEB_CRS, METRIC_CRS, always_xy=True)


def feature(geometry, properties=None):
    return {"type": "Feature", "geometry": mapping(shapely.transform(geometry, TO_WEB.transform, interleaved=False)),
            "properties": properties or {}}


def collection(features):
    return {"type": "FeatureCollection", "features": list(features)}


def coverage(tracts, stations, meters: int, method: str = "area", extra=()):
    geometries = np.array(list(stations.geometry) + list(extra), dtype=object)
    buffer = shapely.union_all(shapely.buffer(geometries, meters, quad_segs=24))
    intersections = tracts.geometry.intersection(buffer)
    areas = tracts.geometry.area
    shares = np.clip(intersections.area / areas, 0, 1)
    if method == "centroid":
        shares = tracts.geometry.centroid.covered_by(buffer).astype(float)
    rows = []
    for index, row in enumerate(tracts.itertuples()):
        estimated = float(row.population * shares.iloc[index])
        nearest = min((row.geometry.centroid.distance(point) for point in geometries), default=None)
        rows.append({"id": row.id, "territory_id": row.territory_id, "population": int(row.population),
                     "estimated_covered": estimated, "estimated_outside": row.population - estimated,
                     "covered_km2": intersections.iloc[index].area / 1e6,
                     "covered_area_pct": 100 * intersections.iloc[index].area / areas.iloc[index],
                     "estimated_coverage_pct": 100 * float(shares.iloc[index]),
                     "nearest_m": nearest})
    covered = sum(row["estimated_covered"] for row in rows)
    total = int(tracts.population.sum())
    clipped = buffer.intersection(tracts.geometry.union_all())
    return {"meters": meters, "method": method, "population": total, "covered": covered,
            "outside": total - covered, "coverage_pct": 100 * covered / total if total else None,
            "area_km2": clipped.area / 1e6, "rows": rows, "layer": collection([feature(clipped)])}


def territorial_coverage(territories, stations, meters: int, extra=(), *, measure_overlap=True):
    points = np.array([*stations.geometry, *extra], dtype=object)
    buffers = shapely.buffer(points, meters, quad_segs=24)
    merged = shapely.union_all(buffers)
    region = territories.geometry.union_all()
    clipped = merged.intersection(region)
    covered = clipped.area / 1e6
    total = region.area / 1e6
    area_by_territory = territories.geometry.intersection(merged).area / 1e6
    rows = [
        {"id": row.id, "name": row.name, "area_km2": row.area_km2,
         "covered_km2": float(area), "uncovered_km2": max(0.0, row.area_km2 - area),
         "covered_area_pct": 100 * area / row.area_km2}
        for row, area in zip(territories.itertuples(), area_by_territory, strict=True)
    ]
    result = {"meters": meters, "basis": "territorial", "area_km2": covered,
              "territory_km2": total, "uncovered_km2": max(0.0, total - covered),
              "covered_area_pct": 100 * covered / total, "rows": rows,
              "coverage_reconciliation_km2": float(area_by_territory.sum() - covered),
              "layer": collection([feature(clipped.simplify(8, preserve_topology=True))])}
    if measure_overlap:
        left, right = shapely.STRtree(buffers).query(buffers, predicate="intersects")
        unique = left < right
        overlap = shapely.union_all(shapely.intersection(buffers[left[unique]], buffers[right[unique]]))
        result["overlap_km2"] = overlap.intersection(region).area / 1e6
    return result


def station_h3(stations, resolution):
    from collections import Counter

    web = stations.to_crs(WEB_CRS)
    counts = Counter(h3.latlng_to_cell(point.y, point.x, resolution) for point in web.geometry)
    rows = [{"id": cell, "stations": count} for cell, count in sorted(counts.items())]
    return {"resolution": resolution, "stations": sum(counts.values()), "rows": rows,
            "layer": collection(
                {"type": "Feature", "properties": row, "geometry": mapping(Polygon(
                    [(lon, lat) for lat, lon in h3.cell_to_boundary(row["id"])]))}
                for row in rows
            )}


def choose_locations(points, select_count, baseline, evaluate, objective):
    """Greedy maximization over the supplied candidate set."""
    chosen = []
    gains = []
    result = baseline
    remaining = list(enumerate(points))
    for _ in range(select_count):
        alternatives = [(index, point, evaluate([*chosen, point])) for index, point in remaining]
        index, point, next_result = max(alternatives, key=lambda row: row[2][objective])
        marginal = next_result[objective] - result[objective]
        if marginal < 1e-9:
            break
        chosen.append(point)
        gains.append({"candidate": index + 1, "marginal_gain": marginal})
        remaining = [(key, value) for key, value in remaining if key != index]
        result = next_result
    return result, gains


def locate(tracts, stations, meters, points, select_count, baseline):
    return choose_locations(
        points, select_count, baseline,
        lambda candidates: coverage(tracts, stations, meters, extra=candidates), "covered",
    )


def to_h3(tracts, resolution):
    cells = {}
    for tract in tracts.itertuples():
        web_geometry = shapely.transform(tract.geometry, TO_WEB.transform, interleaved=False)
        shape = h3.geo_to_h3shape(web_geometry)
        candidates = h3.h3shape_to_cells_experimental(shape, resolution, contain="overlap")
        allocations = {}
        for cell in candidates:
            if cell not in cells:
                boundary = Polygon([(lon, lat) for lat, lon in h3.cell_to_boundary(cell)])
                cells[cell] = [shapely.transform(boundary, TO_METRIC.transform, interleaved=False), 0.0, 0.0]
            geom = cells[cell][0]
            intersect = geom.intersection(tract.geometry).area
            if intersect > 0:
                allocations[cell] = intersect
        area_sum = sum(allocations.values())
        if area_sum <= 0 or abs(area_sum / tract.geometry.area - 1) > 0.005:
            raise ValueError("A grade H3 não reconciliou a área")
        for cell, area in allocations.items():
            cells[cell][1] += tract.population * area / area_sum
            cells[cell][2] += area
    rows = [{"id": cell, "population": count, "area_km2": area / 1e6,
             "density": count / (area / 1e6)} for cell, (_, count, area) in sorted(cells.items()) if area > 0]
    return {"resolution": resolution, "population": sum(row["population"] for row in rows),
            "rows": rows, "layer": collection(feature(cells[row["id"]][0], row) for row in rows)}


def inequality(values):
    values = np.sort(np.asarray(values, dtype=float))
    if len(values) == 0 or np.any(values < 0):
        raise ValueError("Distribuição requer valores não negativos")
    share = np.r_[0, np.cumsum(values) / values.sum()] if values.sum() else np.linspace(0, 1, len(values) + 1)
    units = np.linspace(0, 1, len(share))
    return {"gini": float(1 - 2 * np.trapezoid(share, units)), "median": float(np.median(values)),
            "q25": float(np.quantile(values, 0.25)), "q75": float(np.quantile(values, 0.75)),
            "lorenz": np.column_stack((units, share)).tolist()}


def weights(frame, kind):
    if kind == "queen":
        matrix = np.array([[a.touches(b) for b in frame.geometry] for a in frame.geometry], dtype=float)
    else:
        points = frame.geometry.centroid
        xy = np.column_stack((points.x, points.y))
        distances = np.linalg.norm(xy[:, None] - xy[None, :], axis=2)
        np.fill_diagonal(distances, np.inf)
        matrix = np.zeros_like(distances)
        neighbors = np.argsort(distances, axis=1, kind="stable")[:, :min(4, len(frame) - 1)]
        np.put_along_axis(matrix, neighbors, 1.0, axis=1)
    return matrix


def fdr(pvalues):
    values = np.asarray(pvalues, dtype=float)
    order = np.argsort(values)
    count = len(values)
    adjusted = values[order] * count / np.arange(1, count + 1)
    result = np.empty(count)
    result[order] = np.minimum(1, np.minimum.accumulate(adjusted[::-1])[::-1])
    return result


def spatial_statistics(frame, values, *, kind="queen", permutations=999, seed=35):
    values = np.asarray(values, dtype=float)
    n = len(values)
    if n < 4 or not np.isfinite(values).all() or values.std() == 0:
        raise ValueError("Moran requer quatro ou mais valores finitos e variáveis")
    binary = weights(frame, kind)
    neighbors = binary.sum(axis=1)
    if not neighbors.sum():
        raise ValueError("Matriz espacial sem vizinhos")
    matrix = binary / np.maximum(neighbors[:, None], 1)
    z = (values - values.mean()) / values.std()
    lag = matrix @ z
    local = z * lag
    factor = n / matrix.sum() / (z @ z)
    observed = float(local.sum() * factor)
    generator = np.random.default_rng(seed)
    shuffled = np.vstack([generator.permutation(z) for _ in range(permutations)])
    local_null = shuffled * (shuffled @ matrix.T)
    global_null = factor * local_null.sum(axis=1)
    expected = -1 / (n - 1)

    local_expected = -neighbors.astype(bool).astype(float) / (n - 1)
    local_p = (np.sum(abs(local_null - local_expected) >= abs(local - local_expected), axis=0) + 1) / (permutations + 1)
    local_q = fdr(local_p)
    inclusive = binary + np.eye(n)
    count = inclusive.sum(axis=1)
    scale = values.std() * np.sqrt((n * (inclusive**2).sum(axis=1) - count**2) / (n - 1))
    gi = np.divide(inclusive @ values - values.mean() * count, scale,
                   out=np.zeros(n), where=scale > 0)
    gi_q = fdr(2 * norm.sf(np.abs(gi)))
    local_rows = []
    for index, code in enumerate(frame.id):
        quadrant = ("H" if z[index] >= 0 else "L") + ("H" if lag[index] >= 0 else "L")
        cluster = quadrant if local_q[index] <= 0.05 and neighbors[index] else "Não significativo"
        local_rows.append({"id": code, "local_i": local[index], "p": local_p[index], "q": local_q[index],
                           "cluster": cluster, "neighbors": int(neighbors[index]), "z": z[index],
                           "lag": lag[index], "gi_z": gi[index], "gi_q": gi_q[index]})
    return {"moran_i": observed, "expected": expected, "weights": kind, "seed": seed,
            "pseudo_p": float((np.sum(abs(global_null - expected) >= abs(observed - expected)) + 1)
                              / (permutations + 1)), "permutations": permutations,
            "isolates": int(np.sum(neighbors == 0)), "observations": n,
            "adjustment": "Benjamini-Hochberg", "rows": local_rows}


def clustering(rows, clusters, algorithm):
    values = np.array([[row["density"], row["estimated_coverage_pct"]] for row in rows])
    if not 2 <= clusters < len(values) or len(np.unique(values, axis=0)) < clusters:
        raise ValueError("Número de clusters incompatível com os perfis distintos")
    scaled = StandardScaler().fit_transform(values)
    def fit(matrix):
        estimator = KMeans(n_clusters=clusters, n_init=20, random_state=35) if algorithm == "kmeans" else (
            AgglomerativeClustering(n_clusters=clusters))
        return estimator.fit_predict(matrix)

    with threadpool_limits(limits=2):
        labels = fit(scaled)
        metrics = {"silhouette": silhouette_score(scaled, labels),
                   "davies_bouldin": davies_bouldin_score(scaled, labels),
                   "calinski_harabasz": calinski_harabasz_score(scaled, labels)}
        rng = np.random.default_rng(35)
        sample_size = max(clusters + 1, int(0.8 * len(values)))
        comparisons = []
        for _ in range(20):
            sample = np.sort(rng.choice(len(values), size=sample_size, replace=False))
            subset = values[sample]
            if len(np.unique(subset, axis=0)) >= clusters:
                candidate = fit(StandardScaler().fit_transform(subset))
                comparisons.append(adjusted_rand_score(labels[sample], candidate))
    return {**metrics, "algorithm": algorithm, "clusters": clusters,
            "stability_ari_median": float(np.median(comparisons)) if comparisons else None,
            "stability_repeats": len(comparisons), "stability_sample": sample_size,
            "rows": [{"id": row["id"], "cluster": int(label) + 1}
                     for row, label in zip(rows, labels, strict=True)]}


def association(rows):
    x = np.array([row["density"] for row in rows], dtype=float)
    y = np.array([row["estimated_coverage_pct"] for row in rows], dtype=float)
    if len(x) < 4 or np.std(x) == 0 or np.std(y) == 0:
        raise ValueError("A associação exige duas variáveis com variação observada")
    correlation = pearsonr(x, y)
    monotonic = spearmanr(x, y)
    model = linregress(x, y)
    residuals = y - model.intercept - model.slope * x
    critical = t.ppf(0.975, len(x) - 2)
    residual_variance = residuals ** 2
    variance_r = linregress(x, residual_variance).rvalue if np.ptp(residual_variance) else 0.0
    return {"n": len(x), "pearson": correlation.statistic, "pearson_p": correlation.pvalue,
            "spearman": monotonic.statistic, "spearman_p": monotonic.pvalue,
            "slope": model.slope, "intercept": model.intercept, "r_squared": model.rvalue**2,
            "slope_ci95": [model.slope - critical * model.stderr, model.slope + critical * model.stderr],
            "breusch_pagan_p": float(chi2.sf(len(x) * variance_r**2, 1)),
            "rows": [{"id": row["id"], "residual": residual} for row, residual in zip(rows, residuals, strict=True)],
            "meaning": "Associação exploratória; variável explicativa: densidade."}


def rail_graph(stations, connections):
    graph = nx.Graph()
    for row in stations.itertuples():
        graph.add_node(row.id, xy=row.geometry.coords[0], name=row.name)
    for source, target in connections:
        a, b = Point(graph.nodes[source]["xy"]), Point(graph.nodes[target]["xy"])
        graph.add_edge(source, target, length=a.distance(b))
    return graph


def graph_stats(graph):
    components = sorted((len(group) for group in nx.connected_components(graph)), reverse=True)
    degree = nx.degree_centrality(graph)
    between = nx.betweenness_centrality(graph, weight="length")
    closeness = nx.closeness_centrality(graph, distance="length")
    return {"nodes": graph.number_of_nodes(), "edges": graph.number_of_edges(), "components": components,
            "articulations": sorted(nx.articulation_points(graph)),
            "rows": [{"id": node, "degree": degree[node], "betweenness": between[node],
                      "closeness": closeness[node]} for node in sorted(graph.nodes)]}


def route(graph, source, target):
    if source not in graph or target not in graph:
        return {"state": "Fora da cobertura", "meters": None, "layer": collection([])}
    try:
        path = nx.shortest_path(graph, source, target, weight="length")
    except nx.NetworkXNoPath:
        return {"state": "Sem caminho na rede", "meters": None, "layer": collection([])}
    positions = [graph.nodes[node]["xy"] for node in path]
    geometry = LineString(positions) if len(positions) > 1 else Point(positions[0])
    meters = sum(graph[a][b]["length"] for a, b in zip(path, path[1:]))
    direct = Point(positions[0]).distance(Point(positions[-1]))
    return {"state": "Caminho estimado", "meters": meters, "direct_m": direct,
            "detour": meters / direct if direct else None,
            "path": path, "layer": collection([feature(geometry)])}


def isochrone(graph, station, minutes, speed):
    if station not in graph:
        raise ValueError("Estação fora do grafo")
    cutoff = minutes * speed * 1000 / 60
    reachable = nx.single_source_dijkstra_path_length(graph, station, cutoff=cutoff, weight="length")
    hull = MultiPoint([graph.nodes[node]["xy"] for node in reachable]).convex_hull
    return {"minutes": minutes, "speed": speed, "meters": cutoff, "reachable": len(reachable),
            "layer": collection([feature(hull)]), "meaning": "Envoltória convexa dos nós alcançáveis."}
