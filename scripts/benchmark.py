"""Local reproducible performance sample; no external network."""
import argparse
import json
import os
import platform
import statistics
import sys
import time
import tracemalloc
from importlib.metadata import version
from pathlib import Path

import duckdb
import geopandas as gpd
from fastapi.testclient import TestClient

from move import analysis, demo
from move.acquire import size
from move.api import app, dataset, eligible_stations
from move.config import root
from move.pipeline import build, load_profile


def timed(function, repeat):
    elapsed = []
    peak = 0
    for _ in range(repeat):
        tracemalloc.start()
        started = time.perf_counter()
        function()
        elapsed.append((time.perf_counter() - started) * 1000)
        peak = max(peak, tracemalloc.get_traced_memory()[1])
        tracemalloc.stop()
    return {"median_ms": round(statistics.median(elapsed), 3),
            "range_ms": [round(min(elapsed), 3), round(max(elapsed), 3)], "python_peak_bytes": peak}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeat", type=int, default=5, choices=range(3, 21))
    parser.add_argument("--mode", choices=("DEMO", "REAL_PARTIAL"), default="DEMO")
    args = parser.parse_args()
    os.environ["MOVE_MODE"] = args.mode
    path = load_profile(args.mode)
    manifest, frames, _, _, _ = dataset(path)
    profile_demo = args.mode == "DEMO"
    tracts = frames.get("tracts")
    stations = frames["stations"] if profile_demo else eligible_stations(frames)
    territories = frames["territories"]
    client = TestClient(app)
    client.get("/api/v1/health").raise_for_status()
    if profile_demo:
        graph = demo.walking_graph(stations)
    else:
        graph = None
    with duckdb.connect(config={"threads": "2", "memory_limit": "256MB"}) as db:
        db.execute("CREATE TABLE indicators AS SELECT * FROM read_parquet(?)",
                   [str(path / "gold" / "indicators.parquet")])
        actions = {
            "process_cache_hit": lambda: build(args.mode),
            "load_geoparquet": lambda: gpd.read_parquet(path / "silver" / "territories.parquet"),
            "point_in_polygon": lambda: stations.sjoin(territories, predicate="within"),
            "duckdb_aggregate": lambda: db.execute("SELECT sum(population) FROM indicators").fetchone(),
            "moran_999": lambda: analysis.spatial_statistics(territories, territories.population / territories.area_km2),
            "asgi_health": lambda: client.get("/api/v1/health").raise_for_status(),
        }
        if tracts is not None:
            actions["h3_resolution8"] = lambda: analysis.to_h3(tracts, 8)
            actions["population_buffer_overlay"] = lambda: analysis.coverage(tracts, stations, 1000)
        if graph is not None:
            actions["walking_route"] = lambda: analysis.route(graph, "W0:0", "W7:5")
        else:
            actions["territorial_buffer_overlay"] = lambda: analysis.territorial_coverage(territories, stations, 1000)
            actions["asgi_territorial_cache_hit"] = lambda: client.get("/api/v1/territorial-coverage").raise_for_status()
            client.get("/api/v1/territorial-coverage").raise_for_status()
        results = {key: timed(action, args.repeat) for key, action in actions.items()}
    print(json.dumps({"mode": manifest["mode"], "python": sys.version.split()[0], "system": platform.platform(),
                      "cpu_visible": os.cpu_count(), "repetitions": args.repeat,
                      "cache": "processo aquecido; sem limpar cache do SO",
                      "versions": {pkg: version(pkg) for pkg in ["duckdb", "geopandas", "shapely", "h3"]},
                      "territories": len(territories), "tracts": len(tracts) if tracts is not None else 0, "stations": len(stations), "data_bytes": size(root()),
                      "profile": Path(path).name, "results": results}, indent=2))


if __name__ == "__main__":
    main()
