"""Validation and harmonization of census and Citylines snapshots."""
import csv
import json
import unicodedata
from pathlib import Path

import geopandas as gpd
import pandas as pd
from shapely.geometry import box, shape

from .acquire import sha256
from .config import METRIC_CRS, WEB_CRS
from .sources import RAIL_YEAR, RMSP

# Source IDs of interchange complexes. Keep the first coordinate as the reference point.
# Lapa Rubi and Lapa Diamante are distinct physical sites.
COMPLEXES = ((6642, 3430), (3419, 3228), (3252, 3240))


def checked_file(bronze: Path, source: dict):
    extension = "csv" if source["format"] == "CSV" else "json"
    file = bronze / f"{source['id']}.{extension}"
    if sha256(file) != source["sha256"]:
        raise ValueError(f"Checksum divergente: {source['id']}")
    return file


def census_observations(path: Path, source: str, years: tuple[int, ...], codes=RMSP):
    observations = []
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        table = csv.DictReader(stream, delimiter=";", strict=True)
        if not {"code_muni", *map(str, years)}.issubset(table.fieldnames or ()):
            raise ValueError(f"Colunas censitárias ausentes: {source}")
        for row in table:
            code = row["code_muni"]
            if code not in codes:
                continue
            if code in seen:
                raise ValueError(f"Código censitário duplicado: {code}")
            seen.add(code)
            for year in years:
                value = row[str(year)]
                if value is None or not value.isascii() or not value.isdecimal():
                    raise ValueError(f"População censitária inválida: {code}/{year}")
                observations.append({"id": code, "year": year, "population": int(value),
                                     "kind": "Censo", "source": source})
    if seen != codes:
        raise ValueError(f"Cobertura censitária incompleta: {len(seen)}/{len(codes)} em {source}")
    return observations


def read_population(bronze, valid):
    history = []
    current = valid.get("MOVE-04-9514")
    if current:
        history.extend(census_observations(checked_file(bronze, current), current["id"], (2022,)))
    elif "MOVE-04" in valid:
        source = valid["MOVE-04"]
        rows = json.loads(checked_file(bronze, source).read_text(encoding="utf-8"))
        seen = set()
        for row in rows[1:]:
            code, value = row.get("D1C"), str(row.get("V"))
            if (code not in RMSP or code in seen or row.get("D3C") != "2022"
                    or row.get("D2C") != "93" or not value.isascii() or not value.isdecimal()):
                raise ValueError("Chave, período, variável ou contagem SIDRA divergente")
            seen.add(code)
            history.append({"id": code, "year": 2022, "population": int(value),
                            "kind": "Censo", "source": source["id"]})
        if seen != RMSP:
            raise ValueError("O SIDRA não trouxe contagem válida para os 39 códigos")
    past = valid.get("MOVE-04-HIST")
    if past:
        history.extend(census_observations(checked_file(bronze, past), past["id"], (2000, 2010)))
    return sorted(history, key=lambda row: (row["year"], row["id"]))


def read_tracts(bronze, source):
    sample = gpd.read_file(checked_file(bronze, source))
    required = {"CD_SETOR", "CD_MUN", "NM_DIST", "v0001"}
    if not required.issubset(sample.columns) or sample.crs is None or sample.crs.to_epsg() != 4674:
        raise ValueError("Esquema/CRS divergente para a amostra de setores IBGE")
    if (not sample.CD_SETOR.str.fullmatch(r"[0-9]{15}", na=False).all()
            or not sample.CD_MUN.eq("3550308").all()
            or not sample.CD_SETOR.str.startswith("3550308").all()):
        raise ValueError("Códigos de setor ou município incompatíveis com a amostra de São Paulo")
    counts = sample.v0001.astype("string")
    numeric = counts.str.fullmatch(r"[0-9]+", na=False)
    state = pd.Series("Ausente", index=sample.index)
    state.loc[numeric] = "Observada"
    state.loc[counts.isin(["X", "x", "...", "…"])] = "Suprimida"
    if (counts.notna() & state.eq("Ausente")).any():
        raise ValueError("Valor populacional incompatível com o esquema setorial")
    return sample.assign(
        id=sample.CD_SETOR, territory_id=sample.CD_MUN, district=sample.NM_DIST,
        population=counts.where(numeric).astype("Int64"), population_state=state,
        population_year=2022, source=source["id"],
    )[["id", "territory_id", "district", "population", "population_state", "population_year", "source", "geometry"]]


def rail_items(path, geometry_type):
    data = json.loads(path.read_text(encoding="utf-8"))
    for feature in data["features"]:
        props = feature["properties"]
        lines = {line["line_url_name"]: line["line"] for line in props["lines"]
                 if line["system"] == "Metroferroviário"}
        if not lines:
            continue
        geometry = shape(feature["geometry"])
        if (geometry.geom_type != geometry_type or not geometry.is_valid or geometry.is_empty
                or not box(-48, -25, -45, -22).covers(geometry)):
            raise ValueError(f"Geometria ferroviária incompatível com EPSG:4326: {props['id']}")
        yield props, lines, geometry


def year(value):
    return value if isinstance(value, int) and 1800 <= value <= 2100 else None


def rail_status(props):
    opening, closure = year(props.get("opening")), year(props.get("closure"))
    started = year(props.get("buildstart"))
    if closure and closure <= RAIL_YEAR:
        return "Encerrada no recorte"
    if opening and opening <= RAIL_YEAR:
        return "Aberta no recorte histórico"
    if started and started <= RAIL_YEAR:
        return "Em construção segundo a fonte"
    return "Planejada" if opening else "Desconhecida"


def modality(line_id):
    number = int(line_id.split("-")[2])
    if number in {15, 17, 18}:
        return "Monotrilho"
    return "Trem" if 7 <= number <= 13 else "Metrô"


def station_records(path, ready_lines):
    records = {}
    for props, lines, geometry in rail_items(path, "Point"):
        identifier = props["id"]
        name = unicodedata.normalize("NFC", props["name"]).strip()
        if identifier in records or not name:
            raise ValueError(f"Identificador repetido ou estação sem nome: {identifier}")
        status = rail_status(props)
        eligible_lines = {key: value for key, value in lines.items() if key in ready_lines}
        eligible = status == "Aberta no recorte histórico" and bool(eligible_lines)
        if not eligible and status == "Aberta no recorte histórico":
            status = "Linha sem confirmação no recorte"
        records[identifier] = {
            "id": str(identifier), "source_ids": str(identifier), "name": name, "lines": lines,
            "status": status, "eligible": eligible, "reference": RAIL_YEAR, "geometry": geometry,
        }
    return records


def deduplicate_stations(records):
    count = len(records)
    for first, second in COMPLEXES:
        primary, duplicate = records.get(first), records.get(second)
        if primary and duplicate and primary["eligible"] and duplicate["eligible"]:
            if primary["name"].casefold() != duplicate["name"].casefold():
                raise ValueError("Nome divergente para um complexo documentado")
            primary["source_ids"] += f",{second}"
            primary["lines"] |= duplicate["lines"]
            del records[second]
    for record in records.values():
        lines = record["lines"]
        record["line"] = " / ".join(sorted(lines.values()))
        record["modality"] = " / ".join(sorted({modality(key) for key in lines}))
        del record["lines"]
    return count - len(records)


def associate_stations(stations, territories):
    match = stations[["geometry"]].sjoin(
        territories[["id", "geometry"]].rename(columns={"id": "territory_id"}),
        how="left", predicate="intersects",
    )
    candidates = match.groupby(level=0).territory_id.agg(
        lambda ids: tuple(sorted(set(ids.dropna())))
    ).reindex(stations.index)
    stations = stations.copy()
    stations["territory_id"] = [ids[0] if len(ids) == 1 else None for ids in candidates]
    stations["territorial_match"] = [
        "Sem correspondência" if not ids else "Ambígua" if len(ids) > 1 else "Única" for ids in candidates
    ]
    return stations


def read_rail(bronze, valid, territories):
    frames = {}
    ready_lines = {}
    if source := valid.get("MOVE-05-LINES"):
        segments = []
        seen = set()
        for props, lines, geometry in rail_items(checked_file(bronze, source), "LineString"):
            identifier = str(props["id"])
            if identifier in seen:
                raise ValueError(f"Segmento repetido: {identifier}")
            seen.add(identifier)
            status = rail_status(props)
            if status == "Aberta no recorte histórico":
                ready_lines.update(lines)
                segments.append({"id": identifier, "name": " / ".join(sorted(lines.values())),
                                 "status": status, "reference": RAIL_YEAR, "geometry": geometry})
        if segments:
            lines = gpd.GeoDataFrame(segments, crs=WEB_CRS).to_crs(METRIC_CRS)
            frames["lines"] = lines.clip(territories.geometry.union_all(), keep_geom_type=True).reset_index(drop=True)
    quality = {"documented_lines": len(ready_lines), "reference_year": RAIL_YEAR}
    if source := valid.get("MOVE-05-STATIONS"):
        file = checked_file(bronze, source)
        records = station_records(file, ready_lines)
        original = len(records)
        merged = deduplicate_stations(records)
        if records:
            stations = gpd.GeoDataFrame(list(records.values()), crs=WEB_CRS).to_crs(METRIC_CRS)
            stations = associate_stations(stations, territories)
            stations["eligible"] &= stations.territory_id.notna()
            quality.update({"raw_features": source.get("records"), "rail_features": original,
                            "complex_duplicates": merged, "mapped": len(stations),
                            "matched": int(stations.territory_id.notna().sum()),
                            "unmatched": int(stations.territorial_match.eq("Sem correspondência").sum()),
                            "ambiguous": int(stations.territorial_match.eq("Ambígua").sum()),
                            "eligible": int(stations.eligible.sum())})
            frames["stations"] = stations
    return frames, quality


def demographics(raw, history):
    if not history:
        return raw
    lookup = pd.DataFrame(history).pivot(index="id", columns="year", values="population")
    latest = 2022 if 2022 in lookup else None
    if latest is None:
        return raw
    latest_counts = raw.id.map(lookup[latest])
    current_sources = {row["source"] for row in history if row["year"] == latest}
    raw["population_year"] = latest
    raw["population_source"] = ", ".join(sorted(current_sources))
    raw["population_share_pct"] = 100 * latest_counts / lookup[latest].sum()
    for start, end in [(2000, 2010), (2010, 2022)]:
        if start not in lookup or end not in lookup:
            continue
        initial = raw.id.map(lookup[start])
        final = raw.id.map(lookup[end])
        ratio = final / initial.where(initial > 0)
        suffix = f"{start}_{end}"
        raw[f"growth_abs_{suffix}"] = final - initial
        raw[f"growth_pct_{suffix}"] = 100 * (ratio - 1)
        raw[f"growth_annual_pct_{suffix}"] = 100 * (ratio ** (1 / (end - start)) - 1)
        raw[f"share_change_pp_{suffix}"] = 100 * (final / lookup[end].sum() - initial / lookup[start].sum())
        raw[f"growth_rank_{suffix}"] = raw[f"growth_pct_{suffix}"].rank(method="min", ascending=False)
    return raw
