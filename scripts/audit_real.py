"""Independent scalar and statistical checks on the cached real profile."""

import hashlib
import json
import os

import geopandas as gpd
import numpy as np
import pandas as pd
from fastapi.testclient import TestClient
from scipy.spatial.distance import cdist
from scipy.stats import chi2, false_discovery_control, norm
from shapely.ops import unary_union

from move.api import app
from move.config import root
from move.pipeline import load_profile


def main():
    p = load_profile("REAL_PARTIAL")

    def load(name):
        return gpd.read_parquet(p / "silver" / f"{name}.parquet")

    m, s, t = map(load, ["territories", "stations", "tracts"])
    assert all(x.crs.to_epsg() == 31983 and x.geometry.is_valid.all() and x.id.is_unique for x in (m, s, t))
    assert (len(m), len(s), sum(s.eligible), len(t), sum(t.population)) == (39, 201, 169, 200, 95326)
    h = json.loads((p / "gold/history.json").read_text())
    for year, total in [(2000, 17878703), (2010, 19683975), (2022, 20731920)]:
        rows = [r for r in h if r["year"] == year]
        assert (
            len(rows) == 39
            and {r["id"] for r in rows} == set(m.id)
            and sum(r["population"] for r in rows) == total
        )
    for r in json.loads((root() / "bronze/manifest.json").read_text())["sources"]:
        if r.get("sha256"):
            ext = "csv" if r["format"] == "CSV" else "json"
            assert hashlib.sha256((root() / "bronze" / f"{r['id']}.{ext}").read_bytes()).hexdigest() == r["sha256"]
            print("SHA", r["id"], r["bytes"])
    for row in s.itertuples():
        matches = [rec.id for rec in m.itertuples() if rec.geometry.covers(row.geometry)]
        assert (matches[0] if len(matches) == 1 else None) == (
            None if pd.isna(row.territory_id) else row.territory_id
        )
    region = unary_union(list(m.geometry))
    last = 0
    for radius in (500, 1000, 2000):
        buffers = [g.buffer(radius, quad_segs=24) for g in s[s.eligible].geometry]
        footprint = unary_union(buffers)
        area = footprint.intersection(region).area
        assert last <= area <= region.area
        assert abs(sum(g.intersection(footprint).area for g in m.geometry) - area) < 1
        last = area
        print(
            "buffer",
            radius,
            area / 1e6,
            100 * area / region.area,
            sum(r.population * r.geometry.intersection(footprint).area / r.geometry.area for r in t.itertuples())
            / 953.26,
            sum(r.population for r in t.itertuples() if footprint.covers(r.geometry.centroid)) / 953.26,
        )
    density = np.asarray(m.population / (m.area_km2), dtype=float)
    z = (density - density.mean()) / density.std()
    for mode in ("queen", "knn"):
        pairs = []
        for i, a in enumerate(m.geometry):
            others = [j for j, b in enumerate(m.geometry) if i != j and (mode == "knn" or a.touches(b))]
            if mode == "knn":
                others = sorted(others, key=lambda j: a.centroid.distance(m.geometry.iloc[j].centroid))[:4]
            pairs.append(others)

        def local(v):
            return np.array([v[i] * np.mean(v[js]) if js else 0 for i, js in enumerate(pairs)])

        rng = np.random.default_rng(35)
        observed = local(z)
        draws = np.array([local(rng.permutation(z)) for _ in range(999)])
        expected = -1 / 38
        obs = observed.mean()
        p = (1 + sum(abs(draws.mean(axis=1) - expected) >= abs(obs - expected))) / 1000
        lp = (1 + np.sum(abs(draws - expected) >= abs(observed - expected), axis=0)) / 1000
        gi = []
        for i, js in enumerate(pairs):
            k = len(js) + 1
            gi.append(z[[i, *js]].sum() / np.sqrt(k * (39 - k) / 38))
        print(
            "moran",
            mode,
            obs,
            p,
            "isolates",
            sum(not j for j in pairs),
            "LISA BH",
            sum(false_discovery_control(lp) <= 0.05),
            "Gi* BH",
            sum(false_discovery_control(2 * norm.sf(np.abs(gi))) <= 0.05),
        )
    os.environ["MOVE_MODE"] = "REAL_PARTIAL"
    client = TestClient(app)

    def api(route):
        result = client.get(f"/api/v1/{route}")
        result.raise_for_status()
        return result.json()

    rows = {r["id"]: r for r in api("territorial-coverage")["rows"]}
    coverage = np.array([rows[i]["covered_area_pct"] for i in m.id])
    X = np.column_stack((np.ones(len(m)), density))
    coef = np.linalg.lstsq(X, coverage, rcond=None)[0]
    residual = coverage - X @ coef
    r2 = 1 - sum(residual**2) / sum((coverage - coverage.mean()) ** 2)
    test_values = residual**2
    test_residual = test_values - X @ np.linalg.lstsq(X, test_values, rcond=None)[0]
    bp = chi2.sf(len(m) * (1 - sum(test_residual**2) / sum((test_values - test_values.mean()) ** 2)), 1)
    fit = api("association")
    assert np.allclose([coef[1], r2, bp], [fit["slope"], fit["r_squared"], fit["breusch_pagan_p"]])
    cluster = api("clustering")
    labels = np.array([{r["id"]: r["cluster"] for r in cluster["rows"]}[i] for i in m.id])
    v = np.column_stack((density, coverage))
    v = (v - v.mean(axis=0)) / v.std(axis=0)
    dist = cdist(v, v)
    scores = []
    for i, label in enumerate(labels):
        own = labels == label
        if own.sum() == 1:
            scores.append(0)
            continue
        a = dist[i, own].sum() / (own.sum() - 1)
        b = min(dist[i, labels == k].mean() for k in set(labels) - {label})
        scores.append((b - a) / max(a, b))
    assert np.isclose(np.mean(scores), cluster["silhouette"])
    print("regression", coef, r2, bp, "silhouette", np.mean(scores), "stability", cluster["stability_ari_median"])


if __name__ == "__main__":
    main()
