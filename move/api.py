import csv
import io
import json
import os
from functools import lru_cache
from html import escape
from pathlib import Path
from typing import Annotated, Literal

import geopandas as gpd
import networkx as nx
import pandas as pd
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import JSONResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from shapely.geometry import Point

from . import analysis, demo
from .config import MB, WEB_CRS, limit, mode
from .pipeline import load_profile

app = FastAPI(title="Move Geospatial Analytics", version="1.0.0")
Prefix = "/api/v1"
Meters = Annotated[int, Query(ge=100, le=3000)]
Method = Literal["area", "centroid"]


@app.middleware("http")
async def defaults(request: Request, call_next):
    origin = request.headers.get("origin")
    if request.method == "POST" and origin and origin != f"{request.url.scheme}://{request.headers.get('host')}":
        # Vite preserves the browser Host by default. The API does not have a CORS policy.
        return JSONResponse({"detail": "Origem não autorizada."}, status_code=403)
    if request.method == "POST" and request.url.path.startswith(Prefix):
        payload = bytearray()
        async for chunk in request.stream():
            if len(payload) + len(chunk) > 4096:
                return JSONResponse({"detail": "Corpo da requisição excede 4 KiB."}, status_code=413)
            payload.extend(chunk)
        request._body = bytes(payload)
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    if request.url.path.startswith(Prefix):
        response.headers["Cache-Control"] = "no-cache"
    return response


@app.exception_handler(ValueError)
async def invalid_analysis(request: Request, error: ValueError):
    return JSONResponse({"detail": str(error)}, status_code=422)


@lru_cache(maxsize=4)
def dataset(path: Path):
    manifest = json.loads((path / "manifest.json").read_text(encoding="utf-8"))
    frames = {key: gpd.read_parquet(path / "silver" / f"{key}.parquet") for key in manifest["layers"]}
    raw = pd.read_parquet(path / "gold" / "indicators.parquet")
    indicators = raw.astype(object).where(raw.notna(), None).to_dict("records")
    history = json.loads((path / "gold" / "history.json").read_text(encoding="utf-8"))
    connections = json.loads((path / "gold" / "connections.json").read_text(encoding="utf-8"))
    return manifest, frames, indicators, history, connections


def active():
    try:
        return dataset(load_profile(mode()))
    except FileNotFoundError as error:
        raise HTTPException(503, "Perfil sem dados processados. Execute move.cli process.") from error


def bounded(value, media_type="application/json"):
    data = json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    if len(data) > limit("RESPONSE_BYTES", 5 * MB):
        raise HTTPException(413, "Camada excede o orçamento de resposta. Filtre o território.")
    return Response(data, media_type=media_type)


def experimental():
    manifest, frames, _, _, connections = active()
    if manifest["mode"] != "DEMO":
        raise HTTPException(409, "Esta análise precisa de setores, população e transporte ainda indisponíveis no perfil real.")
    return frames, connections


@lru_cache(maxsize=24)
def cached_coverage(path: Path, meters: int, method: Method):
    _, frames, _, _, _ = dataset(path)
    return analysis.coverage(frames["tracts"], frames["stations"], meters, method)


def demo_coverage(meters, method):
    experimental()
    return cached_coverage(load_profile(mode()), meters, method)


@app.get(Prefix + "/health")
def health():
    manifest, *_ = active()
    return {"status": "ok", "mode": manifest["mode"], "run_id": manifest["run_id"]}


@app.get(Prefix + "/metadata")
def metadata():
    manifest, *_ = active()
    return {key: value for key, value in manifest.items() if key != "sources"}


@app.get(Prefix + "/sources")
def sources():
    manifest, *_ = active()
    return manifest["sources"]


@app.get(Prefix + "/municipalities")
@app.get(Prefix + "/indicators")
def indicators(offset: int = Query(0, ge=0), count: int = Query(50, ge=1, le=100)):
    _, _, rows, _, _ = active()
    return {"total": len(rows), "rows": rows[offset:offset + count]}


@app.get(Prefix + "/layers/{layer}")
def get_layer(layer: Literal["territories", "tracts", "stations", "lines"],
              territory: Annotated[str | None, Query(max_length=12)] = None):
    _, frames, rows, _, _ = active()
    if layer not in frames:
        raise HTTPException(404, "Camada indisponível neste perfil.")
    frame = frames[layer].copy()
    if territory:
        key = "territory_id" if layer == "tracts" else "id"
        frame = frame[frame[key].eq(territory)]
    if layer == "territories":
        indicators_by_id = {row["id"]: row for row in rows}
        frame["density"] = [indicators_by_id[key]["density"] for key in frame.id]
        frame.geometry = frame.geometry.simplify(45, preserve_topology=True)
    web = frame.to_crs(WEB_CRS)
    return bounded(json.loads(web.to_json(na="null", drop_id=True)), "application/geo+json")


@app.get(Prefix + "/sectors")
def sectors(code: Annotated[str | None, Query(max_length=12)] = None):
    return get_layer("tracts", code)


@app.get(Prefix + "/population")
def population(code: Annotated[str | None, Query(max_length=12)] = None):
    _, _, _, history, _ = active()
    rows = [row for row in history if not code or row["id"] == code]
    by_year = {}
    for row in rows:
        aggregate = by_year.setdefault(row["year"], {"year": row["year"], "population": 0, "territories": 0})
        aggregate["population"] += row["population"]
        aggregate["territories"] += 1
    series = sorted(by_year.values(), key=lambda year: year["year"])
    for previous, current in zip(series, series[1:]):
        if previous["territories"] == current["territories"] and previous["population"] > 0:
            current["growth_pct"] = 100 * (current["population"] / previous["population"] - 1)
            current["annual_pct"] = 100 * ((current["population"] / previous["population"]) **
                                           (1 / (current["year"] - previous["year"])) - 1)
    return {"rows": rows, "series": series}


@app.get(Prefix + "/transport")
def transport():
    manifest, frames, _, _, _ = active()
    rows = frames["stations"].drop(columns="geometry").to_dict("records") if "stations" in frames else []
    return {"stations": rows, "line_count": manifest["summary"]["lines"]}


@app.get(Prefix + "/coverage")
def coverage(meters: Meters = 1000, method: Method = "area"):
    return bounded(demo_coverage(meters, method))


@app.get(Prefix + "/accessibility")
def accessibility(origin: Annotated[str, Query(max_length=16)] = "E1",
                  destination: Annotated[str, Query(max_length=16)] = "E4"):
    frames, _ = experimental()
    return analysis.route(demo.walking_graph(frames["stations"]), origin, destination)


@app.get(Prefix + "/isochrones")
def isochrones(station: Annotated[str, Query(max_length=16)] = "E1",
               minutes: Annotated[int, Query(ge=5, le=30)] = 10,
               speed: Annotated[float, Query(ge=2, le=7)] = 4.5):
    frames, _ = experimental()
    return analysis.isochrone(demo.walking_graph(frames["stations"]), station, minutes, speed)


@lru_cache(maxsize=12)
def hex_data(path: Path, resolution: int):
    return analysis.to_h3(dataset(path)[1]["tracts"], resolution)


@app.get(Prefix + "/h3")
def hexagons(resolution: Annotated[int, Query(ge=7, le=9)] = 8):
    experimental()
    return bounded(hex_data(load_profile(mode()), resolution))


@app.get(Prefix + "/maup")
def maup(resolution: Annotated[int, Query(ge=7, le=9)] = 8):
    frames, _ = experimental()
    scales = {"Municípios": frames["territories"], "Setores": frames["tracts"],
              "H3": pd.DataFrame(hex_data(load_profile(mode()), resolution)["rows"])}
    return {"rows": [{"scale": key, "units": len(table), "population": float(table.population.sum()),
                      **analysis.inequality(table.population / table.area_km2)}
                     for key, table in scales.items()]}


def spatial_inputs():
    frames, _ = experimental()
    covered = {row["id"]: row for row in demo_coverage(1000, "area")["rows"]}
    tracts = frames["tracts"]
    rows = [{"id": row.id, "density": row.population / row.area_km2,
             "estimated_coverage_pct": covered[row.id]["estimated_coverage_pct"]} for row in tracts.itertuples()]
    return tracts, rows


@app.get(Prefix + "/spatial-statistics")
def spatial_statistics(weights: Literal["queen", "knn"] = "queen",
                       metric: Literal["density", "estimated_coverage_pct"] = "density"):
    frame, rows = spatial_inputs()
    return analysis.spatial_statistics(frame, [row[metric] for row in rows], kind=weights)


@app.get(Prefix + "/inequality")
def inequality(meters: Meters = 1000):
    result = demo_coverage(meters, "area")
    return analysis.inequality([row["estimated_coverage_pct"] for row in result["rows"]])


@app.get(Prefix + "/clustering")
def clustering(k: Annotated[int, Query(ge=2, le=6)] = 3,
               algorithm: Literal["kmeans", "hierarchical"] = "kmeans"):
    _, rows = spatial_inputs()
    return analysis.clustering(rows, k, algorithm)


@app.get(Prefix + "/association")
def association():
    _, rows = spatial_inputs()
    return analysis.association(rows)


@app.get(Prefix + "/networks")
def networks():
    frames, connections = experimental()
    graph = analysis.rail_graph(frames["stations"], connections)
    info = analysis.graph_stats(graph)
    synthetic = graph.copy()
    if info["articulations"]:
        synthetic.remove_node(info["articulations"][0])
    return {**info, "baseline_largest_component": max(info["components"], default=0),
            "experimental_largest_component": max(map(len, nx.connected_components(synthetic)),
                                                  default=0)}


class Candidate(BaseModel):
    lon: float = Field(ge=-180, le=180)
    lat: float = Field(ge=-85, le=85)


class Scenario(BaseModel):
    meters: int = Field(default=1000, ge=100, le=3000)
    points: list[Candidate] = Field(min_length=1, max_length=5)
    select_count: int | None = Field(default=None, ge=1, le=5)


@app.post(Prefix + "/scenarios")
def scenarios(scenario: Scenario):
    frames, _ = experimental()
    region = frames["territories"].geometry.union_all()
    points = [Point(analysis.TO_METRIC.transform(point.lon, point.lat)) for point in scenario.points]
    if any(not region.covers(point) for point in points):
        raise HTTPException(422, "Escolha pontos dentro dos territórios artificiais.")
    baseline = demo_coverage(scenario.meters, "area")
    if scenario.select_count is not None and scenario.select_count > len(points):
        raise HTTPException(422, "A quantidade de instalações excede os candidatos disponíveis.")
    if scenario.select_count is None:
        expanded = analysis.coverage(frames["tracts"], frames["stations"], scenario.meters, extra=points)
        gains = []
    else:
        expanded, gains = analysis.locate(
            frames["tracts"], frames["stations"], scenario.meters, points, scenario.select_count, baseline,
        )
    return bounded({"baseline": baseline["covered"], "expanded": expanded["covered"],
                    "gain": expanded["covered"] - baseline["covered"], "chosen": gains,
                    "result": expanded})


@app.get(Prefix + "/exports/{format_name}")
def exports(format_name: Literal["csv", "geojson", "geoparquet", "html"]):
    manifest, _, rows, _, _ = active()
    if manifest["mode"] != "DEMO" and not any(
        row["id"] == "MOVE-01-ALT" and row["state"] == "Validada" for row in manifest["sources"]
    ):
        raise HTTPException(409, "Redistribuição desta fonte ainda não confirmada.")
    if format_name == "geojson":
        data = get_layer("territories")
        data.headers["Content-Disposition"] = 'attachment; filename="move-territorios.geojson"'
        return data
    if format_name == "geoparquet":
        path = load_profile(mode()) / "silver" / "territories.parquet"
        if path.stat().st_size > limit("RESPONSE_BYTES", 5 * MB):
            raise HTTPException(413, "Exportação excede o orçamento de resposta.")
        return Response(path.read_bytes(), media_type="application/vnd.apache.parquet",
                        headers={"Content-Disposition": 'attachment; filename="move-territorios.parquet"'})
    if format_name == "html":
        body = "".join(f'<tr><td>{escape(row["name"])}</td><td>{row["area_km2"]:.2f}</td></tr>' for row in rows)
        provenance = "".join(f'<li>{escape(row["name"])} · {escape(row["state"])}</li>'
                             for row in manifest["sources"])
        page = (f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Relatório Move</title>'
                f'<h1>Move · {escape(manifest["mode"])}</h1><p>{escape(manifest["territory"])} · '
                f'{escape(manifest["reference"])} · {manifest["run_id"]}</p>'
                f'<p>Áreas poligonais em SIRGAS 2000 / UTM 23S. Verifique cobertura e data antes de comparar.</p>'
                f'<table><thead><tr><th>Território</th><th>Área (km²)</th></tr></thead>{body}</table>'
                f'<h2>Fontes</h2><ul>{provenance}</ul></html>')
        return Response(page, media_type="text/html",
                        headers={"Content-Disposition": 'attachment; filename="move-relatorio.html"'})
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=["mode", "reference", *rows[0]])
    writer.writeheader()
    writer.writerows({"mode": manifest["mode"], "reference": manifest["reference"], **row} for row in rows)
    return Response(stream.getvalue(), media_type="text/csv",
                    headers={"Content-Disposition": 'attachment; filename="move-indicadores.csv"'})


frontend = Path(os.getenv("MOVE_FRONTEND_DIR", "web/dist"))
if frontend.is_dir():
    app.mount("/", StaticFiles(directory=frontend, html=True), name="web")
