import geopandas as gpd
import pytest
from shapely.geometry import Polygon, box

from move import analysis, demo
from move.pipeline import normalize


def test_reprojection_area_and_repair():
    frames, *_ = demo.sample()
    source = frames["territories"].to_crs(4326)
    normalized, report = normalize(source)
    assert normalized.area_km2.tolist() == pytest.approx([4] * 6, abs=1e-7)
    assert report["overlap_area_km2"] == pytest.approx(0, abs=1e-7)
    invalid = Polygon([(0, 0), (10, 10), (0, 10), (10, 0), (0, 0)])
    repaired, quality = normalize(gpd.GeoDataFrame({"id": ["test"]}, geometry=[invalid], crs=31983))
    assert quality["repaired"] == 1
    assert repaired.geometry.area.iloc[0] == pytest.approx(50)


def test_union_and_areal_conservation():
    frames, *_ = demo.sample()
    tracts, stations = frames["tracts"], frames["stations"]
    singleton = stations.iloc[[0]]
    duplicates = stations.iloc[[0, 0]]
    one = analysis.coverage(tracts, singleton, 500)
    two = analysis.coverage(tracts, duplicates, 500)
    assert one["covered"] == pytest.approx(two["covered"])
    assert one["covered"] + one["outside"] == pytest.approx(tracts.population.sum())
    full = analysis.coverage(tracts.iloc[[0]], singleton, 3000)
    assert full["covered"] == tracts.population.iloc[0]
    assert full["area_km2"] == pytest.approx(1)


@pytest.mark.parametrize("resolution", [7, 8, 9])
def test_hexagonal_allocation_conserves_mass(resolution):
    frames, *_ = demo.sample()
    tracts = frames["tracts"]
    result = analysis.to_h3(tracts, resolution)
    assert result["population"] == pytest.approx(tracts.population.sum(), rel=1e-10)
    assert len({row["id"] for row in result["rows"]}) == len(result["rows"])


def test_walk_paths_and_rail_components():
    frames, _, edges = demo.sample()
    graph = demo.walking_graph(frames["stations"])
    assert analysis.route(graph, "W0:0", "W2:1")["meters"] == pytest.approx(1500)
    assert analysis.route(graph, "W2:0", "W9:0")["state"] == "Sem caminho na rede"
    assert analysis.route(graph, "missing", "E1")["state"] == "Fora da cobertura"
    assert analysis.graph_stats(analysis.rail_graph(frames["stations"], edges))["components"] == [4, 3]
    short = analysis.isochrone(graph, "E1", 5, 4.5)
    long = analysis.isochrone(graph, "E1", 20, 4.5)
    assert long["reachable"] > short["reachable"]


def test_known_moran_lorenz_and_fdr():
    frame = gpd.GeoDataFrame({"id": ["A", "B", "C", "D"]},
                             geometry=[box(i, 0, i + 1, 1) for i in range(4)], crs=31983)
    result = analysis.spatial_statistics(frame, [0, 0, 1, 1], permutations=99)
    assert result["moran_i"] == pytest.approx(0.5)
    assert result["expected"] == pytest.approx(-1 / 3)
    assert analysis.inequality([5, 5, 5])["gini"] == pytest.approx(0)
    assert analysis.inequality([0, 1])["gini"] == pytest.approx(0.5)
    assert analysis.fdr([0.01, 0.04, 0.03]).tolist() == pytest.approx([0.03, 0.04, 0.04])


def test_greedy_candidate_selection_maximizes_first_gain():
    from shapely.geometry import Point

    frames, *_ = demo.sample()
    tracts, stations = frames["tracts"], frames["stations"]
    points = [Point(500250, 7550700), Point(500500, 7553500)]
    baseline = analysis.coverage(tracts, stations, 1000)
    expected = max(analysis.coverage(tracts, stations, 1000, extra=[point])["covered"] for point in points)
    expanded, chosen = analysis.locate(tracts, stations, 1000, points, 1, baseline)
    assert expanded["covered"] == pytest.approx(expected)
    assert chosen[0]["candidate"] == 2
