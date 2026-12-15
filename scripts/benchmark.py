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
from move.api import app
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
    args = parser.parse_args()
    frames, _, _ = demo.sample()
    tracts, stations = frames["tracts"], frames["stations"]
    path = load_profile("DEMO")
    client = TestClient(app)
    client.get("/api/v1/health").raise_for_status()
    graph = demo.walking_graph(stations)
    with duckdb.connect(config={"threads": "2", "memory_limit": "256MB"}) as db:
        db.execute("CREATE TABLE indicators AS SELECT * FROM read_parquet(?)",
                   [str(path / "gold" / "indicators.parquet")])
        actions = {
            "process_cache_hit": lambda: build("DEMO"),
            "load_geoparquet": lambda: gpd.read_parquet(path / "silver" / "tracts.parquet"),
            "point_in_polygon": lambda: stations.sjoin(tracts, predicate="within"),
            "buffer_overlay": lambda: analysis.coverage(tracts, stations, 1000),
            "duckdb_aggregate": lambda: db.execute("SELECT sum(population) FROM indicators").fetchone(),
            "h3_resolution8": lambda: analysis.to_h3(tracts, 8),
            "walking_route": lambda: analysis.route(graph, "W0:0", "W7:5"),
            "moran_999": lambda: analysis.spatial_statistics(tracts, tracts.population),
            "asgi_health": lambda: client.get("/api/v1/health").raise_for_status(),
        }
        results = {key: timed(action, args.repeat) for key, action in actions.items()}
    print(json.dumps({"mode": "DEMO", "python": sys.version.split()[0], "system": platform.platform(),
                      "cpu_visible": os.cpu_count(), "repetitions": args.repeat,
                      "cache": "processo aquecido; sem limpar cache do SO",
                      "versions": {pkg: version(pkg) for pkg in ["duckdb", "geopandas", "shapely", "h3"]},
                      "tracts": len(tracts), "stations": len(stations), "data_bytes": size(root()),
                      "profile": Path(path).name, "results": results}, indent=2))


if __name__ == "__main__":
    main()
