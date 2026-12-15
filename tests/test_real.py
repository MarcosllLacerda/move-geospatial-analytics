import geopandas as gpd
import pytest
from fastapi.testclient import TestClient
from shapely.geometry import Point, box

from move import analysis, real
from move.api import app
from move.config import METRIC_CRS, root
from move.pipeline import load_profile
from move.sources import RMSP


def test_census_39_municipalities_and_reconciliation(tmp_path):
    codes = sorted(RMSP)
    source = tmp_path / "census.csv"
    source.write_text(
        "code_muni;2022\n" + "".join(f"{code};{90 + index}\n" for index, code in enumerate(codes)),
        encoding="utf-8-sig",
    )
    rows = real.census_observations(source, "fixture", (2022,))
    assert len(rows) == 39
    assert {row["id"] for row in rows} == RMSP
    assert sum(row["population"] for row in rows) == sum(range(90, 129))
    with source.open("a", encoding="utf-8") as stream:
        stream.write(f"{codes[0]};1\n")
    with pytest.raises(ValueError, match="duplicado"):
        real.census_observations(source, "fixture", (2022,))


@pytest.mark.parametrize("values,message", [
    (["130"], "incompleta"),
    (["130", "-50"], "inválida"),
    (["130", "X"], "inválida"),
])
def test_census_rejects_incomplete_or_invalid_counts(tmp_path, values, message):
    path = tmp_path / "census.csv"
    path.write_text("code_muni;2022\n" + "".join(f"{code};{value}\n" for code, value in zip("AB", values)))
    with pytest.raises(ValueError, match=message):
        real.census_observations(path, "fixture", (2022,), {"A", "B"})


def test_station_assignment_preserves_boundary_ambiguity():
    territories = gpd.GeoDataFrame({"id": ["A", "B"]}, geometry=[box(0, 0, 1000, 1000),
                                    box(1000, 0, 2000, 1000)], crs=METRIC_CRS)
    stations = gpd.GeoDataFrame({"id": ["x", "y", "z"]},
                                geometry=[Point(300, 400), Point(1000, 400), Point(2100, 400)],
                                index=[2, 0, 1], crs=METRIC_CRS)
    result = real.associate_stations(stations, territories)
    assert result.territory_id.iloc[0] == "A"
    assert result.territory_id.isna().sum() == 2
    assert result.territorial_match.tolist() == ["Única", "Ambígua", "Sem correspondência"]


def test_only_curated_interchanges_are_deduplicated():
    def record(identifier, name, line):
        return {"source_ids": str(identifier), "name": name, "eligible": True,
                "lines": {f"100-linha-{line}": f"Linha {line}"}}

    records = {6642: record(6642, "Engenheiro Goulart", 13), 3430: record(3430, "Engenheiro Goulart", 12),
               3255: record(3255, "Lapa", 7), 3332: record(3332, "Lapa", 8)}
    assert real.deduplicate_stations(records) == 1
    assert records[6642]["source_ids"] == "6642,3430"
    assert records[6642]["line"] == "Linha 12 / Linha 13"
    assert {3255, 3332}.issubset(records)


def test_territorial_union_and_station_h3():
    x, y = 500_000, 7_400_000
    territories = gpd.GeoDataFrame({"id": ["A", "B"], "name": ["A", "B"], "area_km2": [1, 1]},
                                    geometry=[box(x, y, x + 1000, y + 1000),
                                              box(x + 1000, y, x + 2000, y + 1000)], crs=METRIC_CRS)
    stations = gpd.GeoDataFrame(geometry=[Point(x + 900, y + 500), Point(x + 1100, y + 500)], crs=METRIC_CRS)
    results = [analysis.territorial_coverage(territories, stations, meters) for meters in (100, 500, 2000)]
    covered = [result["area_km2"] for result in results]
    assert covered[0] < covered[1] < covered[2]
    assert covered[2] == pytest.approx(2)
    assert 0 < results[1]["overlap_km2"] < covered[1]
    for result in results:
        assert sum(row["covered_km2"] for row in result["rows"]) == pytest.approx(result["area_km2"])
        assert "population" not in result
    assert analysis.station_h3(stations, 8)["stations"] == 2


def test_cached_real_integration(monkeypatch):
    import os

    if os.getenv("MOVE_TEST_REAL") != "1":
        pytest.skip("Validação opt-in com Bronze adquirido localmente.")
    assert (root() / "bronze" / "manifest.json").exists()
    assert load_profile("REAL_PARTIAL").is_dir()
    monkeypatch.setenv("MOVE_MODE", "REAL_PARTIAL")
    client = TestClient(app)
    metadata = client.get("/api/v1/metadata").json()
    assert metadata["mode"] == "REAL PARTIAL"
    assert metadata["summary"]["populated_territories"] == 39
    assert metadata["summary"]["population_year"] == 2022
    census = client.get("/api/v1/population").json()["series"]
    assert [row["year"] for row in census] == [2000, 2010, 2022]
    assert census[-1]["population"] == metadata["summary"]["population"]
    rail = client.get("/api/v1/transport")
    assert rail.status_code == 200
    assert rail.json()["eligible"] == metadata["summary"]["eligible_stations"]
    territorial = client.get("/api/v1/territorial-coverage").json()
    assert territorial["population_coverage"] is None
    assert abs(territorial["coverage_reconciliation_km2"]) < 1e-6
    sample = client.get("/api/v1/coverage")
    assert sample.status_code == 200
    assert sample.json()["complete_municipality"] is False
    assert sample.json()["population"] < metadata["summary"]["population"]
    assert sample.json()["covered"] + sample.json()["outside"] == pytest.approx(sample.json()["population"])
    assert client.get("/api/v1/h3").json()["population"] == pytest.approx(sample.json()["population"])
    assert client.get("/api/v1/networks").status_code == 409
    assert client.get("/api/v1/spatial-statistics").json()["observations"] == 39
    assert client.get("/api/v1/exports/csv").status_code == 200
