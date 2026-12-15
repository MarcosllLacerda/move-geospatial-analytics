"""Build independent, versioned GeoParquet profiles from verified input."""
import hashlib
import json
import tempfile
from pathlib import Path

import duckdb
import geopandas as gpd
import pandas as pd
import shapely
from filelock import FileLock
from shapely.geometry import MultiPolygon, box

from . import demo
from .acquire import sha256, size, write_json
from .config import MB, METRIC_CRS, WEB_CRS, limit, root
from .sources import RMSP


def polygonal(geometry):
    parts = [part for part in shapely.get_parts(shapely.make_valid(geometry))
             if part.geom_type in {"Polygon", "MultiPolygon"}]
    return shapely.union_all(parts) if parts else MultiPolygon()


def normalize(frame, expected_extent=None):
    if frame.crs is None or frame.id.isna().any() or frame.id.duplicated().any():
        raise ValueError("CRS ausente ou código territorial nulo/duplicado")
    if frame.geometry.isna().any() or frame.geometry.is_empty.any():
        raise ValueError("Geometria nula ou vazia")
    if expected_extent and not box(*expected_extent).covers(box(*frame.to_crs(WEB_CRS).total_bounds)):
        raise ValueError("Limites fora do recorte esperado")
    metric = frame.to_crs(METRIC_CRS).copy()
    invalid = ~metric.geometry.is_valid
    area_previous = metric.geometry.area
    metric.geometry = metric.geometry.map(polygonal)
    if (metric.geometry.is_empty | ~metric.geometry.is_valid | (metric.geometry.area <= 0)).any():
        raise ValueError("Geometria não reparável dentro do tipo poligonal")
    area = metric.geometry.area
    metric["area_km2"] = area / 1e6
    union = metric.geometry.union_all()
    return metric.sort_values("id").reset_index(drop=True), {
        "records": len(metric), "repaired": int(invalid.sum()),
        "repair_absolute_area_delta_m2": float((area - area_previous).abs().sum()),
        "overlap_area_km2": max(0.0, float(area.sum() - union.area) / 1e6),
        "multipart": int(metric.geometry.geom_type.eq("MultiPolygon").sum()),
        "crs": "EPSG:31983", "original_crs": str(frame.crs),
    }


def real_inputs(bronze: Path, manifest):
    valid = {row["id"]: row for row in manifest["sources"] if row["state"] == "Validada"}
    source = valid.get("MOVE-01") or valid.get("MOVE-01-ALT")
    if not source:
        raise ValueError("Malha real indisponível. Execute move.cli acquire.")
    def checked_file(source):
        file = bronze / f"{source['id']}.json"
        if sha256(file) != source["sha256"]:
            raise ValueError(f"Checksum divergente: {source['id']}")
        return file

    raw = gpd.read_file(checked_file(source))
    code_column = "codarea" if source["id"] == "MOVE-01" else "id"
    raw = raw.rename(columns={code_column: "id"})
    raw["id"] = raw.id.astype(str)
    selected = raw.loc[raw.id.isin(RMSP)].copy()
    if set(selected.id) != RMSP:
        raise ValueError("A malha não contém os 39 códigos esperados")
    alias = {"3515004": "Embu das Artes", "3506607": "Biritiba Mirim"}
    if "name" not in selected:
        selected["name"] = selected.id
    selected["name"] = [alias.get(key, name) for key, name in zip(selected.id, selected.name, strict=True)]
    observations = []
    if "MOVE-04" in valid:
        rows = json.loads(checked_file(valid["MOVE-04"]).read_text(encoding="utf-8"))
        seen = set()
        for row in rows[1:]:
            code = row.get("D1C")
            if (code not in RMSP or code in seen or row.get("D3C") != "2022"
                    or row.get("D2C") != "93"):
                raise ValueError("Chave, período ou variável SIDRA divergente")
            seen.add(code)
            if str(row.get("V")).isdigit():
                observations.append({"id": code, "year": 2022, "population": int(row["V"]), "kind": "Censo"})
    by_id = {row["id"]: row["population"] for row in observations}
    selected["population"] = pd.array(selected.id.map(by_id), dtype="Int64")
    selected = selected[["id", "name", "population", "geometry"]]
    return {"territories": selected}, observations, [], source["reference"]


def load_profile(profile):
    base = root() / "profiles" / profile.lower()
    active = json.loads((base / "active.json").read_text(encoding="utf-8"))
    return base / active["run_id"]


def build(profile: str):
    data_root = root()
    data_root.mkdir(parents=True, exist_ok=True)
    with FileLock(data_root / ".build.lock", timeout=10):
        return _build(profile)


def _build(profile: str):
    if profile == "REAL":
        raise ValueError("REAL integral requer setores, população e redes validados; use REAL_PARTIAL.")
    demo_mode = profile == "DEMO"
    if demo_mode:
        frames, history, connections = demo.sample()
        reference = "2022 (cenário sintético)"
        sources = [{"id": "DEMO-01", "name": "Fixture cartográfica", "institution": "Move",
                    "state": "Processada", "reference": reference, "license": "MIT",
                    "detail": "Geração determinística local. Territórios e valores artificiais."}]
        origin = {"sources": sources}
    else:
        bronze = root() / "bronze"
        origin = json.loads((bronze / "manifest.json").read_text(encoding="utf-8"))
        frames, history, connections, reference = real_inputs(bronze, origin)
    actual_extent = None if demo_mode else (-48, -25, -45, -22)
    territory, quality = normalize(frames["territories"], actual_extent)
    frames["territories"] = territory
    if "tracts" in frames:
        frames["tracts"], quality["tracts"] = normalize(frames["tracts"])
        tract_totals = frames["tracts"].groupby("territory_id").population.sum().to_dict()
        if tract_totals != territory.set_index("id").population.to_dict():
            raise ValueError("A população dos setores não reconcilia com a malha")
    raw = territory.drop(columns="geometry").copy()
    raw["density"] = raw.population / raw.area_km2
    raw["population"] = raw.population.astype("Int64")
    with duckdb.connect(config={"threads": "2", "memory_limit": "256MB"}) as db:
        db.register("territories", raw)
        totals = db.execute("""
            SELECT count(*) AS territories, sum(area_km2) AS area_km2,
                   count(population) AS populated_territories, sum(population) AS population
            FROM territories
        """).fetchone()
    summary = dict(zip(("territories", "area_km2", "populated_territories", "population"), totals, strict=True))
    summary["stations"] = len(frames["stations"]) if "stations" in frames else None
    summary["lines"] = len(frames["lines"]) if "lines" in frames else None
    code_digest = [sha256(path) for path in sorted(Path(__file__).parent.glob("*.py"))]
    digests = [(row["id"], row.get("sha256"), row["state"]) for row in origin["sources"]]
    run_id = hashlib.sha256(repr((profile, code_digest, digests)).encode()).hexdigest()[:16]
    base = root() / "profiles" / profile.lower()
    base.mkdir(parents=True, exist_ok=True)
    destination = base / run_id
    if not destination.is_dir():
        with tempfile.TemporaryDirectory(dir=base) as temp:
            stage = Path(temp) / run_id
            (stage / "silver").mkdir(parents=True)
            (stage / "gold").mkdir()
            for name, frame in frames.items():
                frame.to_parquet(stage / "silver" / f"{name}.parquet", index=False)
            raw.to_parquet(stage / "gold" / "indicators.parquet", index=False)
            write_json(stage / "gold" / "history.json", history)
            write_json(stage / "gold" / "connections.json", connections)
            write_json(stage / "manifest.json", {
                **origin, "mode": profile.replace("_", " "), "reference": reference,
                "run_id": run_id, "summary": summary, "quality": quality,
                "layers": list(frames), "territory": "Territórios artificiais" if demo_mode else "RMSP",
            })
            if size(root() / "profiles") > limit("PROCESSED_BYTES", 200 * MB):
                raise ValueError("Orçamento de dados processados excedido")
            if size(root()) > limit("DISK_BYTES", 1_000 * MB):
                raise ValueError("Orçamento total de dados excedido")
            stage.rename(destination)
    write_json(base / "active.json", {"run_id": run_id})
    return destination
