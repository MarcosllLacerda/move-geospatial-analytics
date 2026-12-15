from fastapi.testclient import TestClient

from move.analysis import TO_WEB
from move.api import app
from move.demo import ORIGIN
from move.pipeline import build

client = TestClient(app)
prefix = "/api/v1/"


def test_profile_replays_and_layer_is_valid(demo_profile):
    assert build("DEMO") == demo_profile
    result = client.get(prefix + "layers/territories")
    assert result.status_code == 200
    assert result.headers["content-type"] == "application/geo+json"
    assert len(result.json()["features"]) == 6
    assert client.get(prefix + "metadata").json()["mode"] == "DEMO"


def test_navigation_api(demo_profile):
    expected = {"municipalities": "rows", "transport": "stations", "coverage": "covered",
                "accessibility": "state", "isochrones": "reachable", "population": "series",
                "spatial-statistics": "moran_i", "inequality": "gini", "networks": "components",
                "clustering": "silhouette", "h3": "resolution", "maup": "rows"}
    for route, key in expected.items():
        reply = client.get(prefix + route)
        assert reply.status_code == 200, (route, reply.text)
        assert key in reply.json()


def test_scenario_and_validators(demo_profile):
    lon, lat = TO_WEB.transform(ORIGIN[0] + 500, ORIGIN[1] + 3500)
    result = client.post(prefix + "scenarios", json={"points": [{"lon": lon, "lat": lat}]})
    assert result.status_code == 200
    assert result.json()["gain"] > 0
    baseline = client.get(prefix + "coverage?meters=1000")
    assert result.json()["baseline"] == baseline.json()["covered"]
    assert client.post(prefix + "scenarios", json={"points": [{"lon": 0, "lat": 0}]}).status_code == 422
    assert client.post(prefix + "scenarios", content="x" * 4097).status_code == 413
    assert client.get(prefix + "coverage?meters=0").status_code == 422
    assert client.get(prefix + "layers/config").status_code == 422


def test_export_and_limits(demo_profile, monkeypatch):
    for name in ["html", "csv", "geojson", "geoparquet"]:
        assert "attachment" in client.get(prefix + f"exports/{name}").headers["content-disposition"]
    monkeypatch.setenv("MOVE_RESPONSE_BYTES", "200")
    assert client.get(prefix + "layers/territories").status_code == 413


def test_missing_real_does_not_use_demo(demo_profile, monkeypatch):
    monkeypatch.setenv("MOVE_MODE", "REAL_PARTIAL")
    assert client.get(prefix + "metadata").status_code == 503
