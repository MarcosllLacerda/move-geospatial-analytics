"""Reconcile the optional DuckDB Spatial query with a Shapely buffer."""
from pathlib import Path

import duckdb
import pandas as pd
import shapely

from move import demo


def main():
    frames, _, _ = demo.sample()
    territories, stations = frames["territories"], frames["stations"]
    sql = (Path("sql") / "spatial.sql").read_text(encoding="utf-8")
    with duckdb.connect(config={"threads": "2", "memory_limit": "256MB"}) as connection:
        for name, frame in {"territories": territories, "stations": stations}.items():
            connection.register(name, pd.DataFrame({"id": frame.id, "wkb": frame.geometry.to_wkb()}))
        observed = dict((identifier, covered) for identifier, _, covered in connection.execute(sql).fetchall())
    buffer = shapely.union_all(stations.geometry.buffer(1000, resolution=8))
    for territory in territories.itertuples():
        expected = territory.geometry.intersection(buffer).area / 1e6
        if abs(observed.get(territory.id, 0.0) - expected) > 1e-6:
            raise ValueError(f"Cobertura divergente para {territory.id}")
    print("Áreas reconciliadas em DuckDB Spatial e Shapely.")


if __name__ == "__main__":
    main()
