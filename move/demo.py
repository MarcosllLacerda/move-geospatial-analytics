"""Deterministic geometry and observations unrelated to real municipalities."""
import geopandas as gpd
from shapely.geometry import LineString, Point, box

from .config import METRIC_CRS

ORIGIN = (500_000, 7_550_000)
START_YEAR = 2000
CURRENT_YEAR = 2022


def sample():
    x0, y0 = ORIGIN
    territories, tracts, observations = [], [], []
    names = ("Alameda", "Cedro", "Horizonte", "Várzea", "Colina", "Ipê")
    for index, name in enumerate(names):
        x, y = x0 + index % 3 * 2_000, y0 + index // 3 * 2_000
        code = f"D{index + 1:02}"
        populations = []
        for tract in range(4):
            a, b = x + tract % 2 * 1_000, y + tract // 2 * 1_000
            population = 320 + 110 * (index % 3) + 180 * (index // 3) + 45 * tract**2 + 80 * index
            populations.append(population)
            tracts.append({"id": f"{code}-{tract + 1}", "territory_id": code,
                           "population": population, "geometry": box(a, b, a + 1_000, b + 1_000)})
        total = sum(populations)
        territories.append({"id": code, "name": f"Setor editorial {name}", "population": total,
                            "geometry": box(x, y, x + 2_000, y + 2_000)})
        for year, population in [(2000, round(total * (0.67 + index * 0.04))),
                                 (2010, round(total * (0.83 + index * 0.02))), (2022, total)]:
            observations.append({"id": code, "year": year, "population": population, "kind": "Sintético"})
    stations = [
        {"id": f"E{index + 1}", "name": f"Estação experimental {index + 1}",
         "line": "Leste" if index < 4 else "Norte", "status": "Simulada",
         "geometry": Point(x0 + x, y0 + y)}
        for index, (x, y) in enumerate([(250, 700), (1_600, 800), (3_250, 1_100), (5_100, 950),
                                       (3_200, 2_200), (3_500, 3_600), (5_250, 3_450)])
    ]
    lines = [
        {"id": f"L{index}", "name": name, "geometry": LineString([stations[i]["geometry"] for i in group])}
        for index, (name, group) in enumerate([("Leste", [0, 1, 2, 3]), ("Norte", [4, 5, 6])])
    ]
    connections = [(stations[a]["id"], stations[b]["id"]) for a, b in [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6)]]
    return {
        "territories": gpd.GeoDataFrame(territories, crs=METRIC_CRS),
        "tracts": gpd.GeoDataFrame(tracts, crs=METRIC_CRS),
        "stations": gpd.GeoDataFrame(stations, crs=METRIC_CRS),
        "lines": gpd.GeoDataFrame(lines, crs=METRIC_CRS),
    }, observations, connections


def walking_graph(stations):
    import networkx as nx

    graph = nx.Graph()
    for row in stations.itertuples():
        graph.add_node(row.id, xy=row.geometry.coords[0])
    x0, y0 = ORIGIN
    for col in range(13):
        for row in range(9):
            key = f"W{col}:{row}"
            graph.add_node(key, xy=(x0 + col * 500, y0 + row * 500))
            if col > 0 and col != 8:
                graph.add_edge(f"W{col - 1}:{row}", key, length=500)
            if row > 0:
                graph.add_edge(f"W{col}:{row - 1}", key, length=500)
    for row in stations.itertuples():
        x, y = row.geometry.coords[0]
        col, index = round((x - x0) / 500), round((y - y0) / 500)
        key = f"W{col}:{index}"
        graph.add_edge(row.id, key, length=row.geometry.distance(Point(graph.nodes[key]["xy"])))
    return graph
