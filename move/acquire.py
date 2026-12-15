"""Bounded acquisition from a fixed source catalog."""
import csv
import hashlib
import json
import time
import zipfile
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

import httpx
from filelock import FileLock

from .config import MB, limit, root
from .sources import SOURCES, UNAVAILABLE, Source

HOSTS = frozenset(urlsplit(source.url).hostname for source in SOURCES)


class BudgetExceeded(ValueError):
    pass


def size(directory: Path) -> int:
    return sum(path.stat().st_size for path in directory.rglob("*") if path.is_file())


def sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write_json(path: Path, value) -> None:
    data = json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)
    temp = path.with_suffix(".tmp")
    temp.write_text(data, encoding="utf-8")
    temp.replace(path)


def validate_zip(path: Path, max_expanded: int, max_members: int = 300) -> None:
    """Inspect members without extracting them."""
    with zipfile.ZipFile(path) as archive:
        members = archive.infolist()
        if len(members) > max_members or sum(item.file_size for item in members) > max_expanded:
            raise BudgetExceeded("Limite de ZIP descomprimido excedido")
        for item in members:
            name = PurePosixPath(item.filename.replace("\\", "/"))
            if name.is_absolute() or ".." in name.parts or ":" in item.filename:
                raise ValueError("Caminho inválido no ZIP")
            if (item.external_attr >> 16) & 0o170000 == 0o120000:
                raise ValueError("Link simbólico no ZIP")
        if archive.testzip() is not None:
            raise ValueError("CRC inválido no ZIP")


def validate_json(path: Path, format_name: str) -> int:
    with path.open(encoding="utf-8") as stream:
        data = json.load(stream)
    if format_name == "GeoJSON":
        if not isinstance(data, dict) or data.get("type") != "FeatureCollection":
            raise ValueError("Resposta não é uma FeatureCollection")
        data = data.get("features")
    if not isinstance(data, list) or not data or not all(isinstance(row, dict) for row in data):
        raise ValueError("Fonte sem registros válidos")
    return len(data)


class Acquisition:
    def __init__(self, directory: Path, client: httpx.Client):
        self.directory = directory
        self.client = client
        self.transferred = 0
        self.item_limit = limit("ITEM_BYTES", 50 * MB)
        self.execution_limit = limit("DOWNLOAD_BYTES", 300 * MB)
        self.disk_limit = limit("DISK_BYTES", 1_000 * MB)

    def fetch(self, source: Source, previous: dict) -> dict:
        url = urlsplit(source.url)
        if (url.scheme != "https" or url.hostname not in HOSTS or url.username
                or url.password or url.port not in (None, 443)):
            raise ValueError("Domínio ou protocolo de aquisição inválido")
        path = self.directory / f"{source.id}.{'csv' if source.format == 'CSV' else 'json'}"
        meta = asdict(source)
        if (path.is_file() and previous.get("url") == source.url
                and previous.get("sha256") == sha256(path) and path.stat().st_size <= self.item_limit):
            return {**previous, **meta, "cache": True}
        temp = path.with_suffix(".part")
        free = min(self.item_limit, self.execution_limit - self.transferred,
                   self.disk_limit - size(root()))
        if free <= 0:
            raise BudgetExceeded("Orçamento de dados esgotado")
        deadline = time.monotonic() + 45
        try:
            with self.client.stream("GET", source.url, headers={"Accept-Encoding": "identity"}) as response:
                response.raise_for_status()
                if response.headers.get("content-encoding", "identity") != "identity":
                    raise ValueError("Codificação de resposta inesperada")
                declared = response.headers.get("content-length")
                if declared and int(declared) > free:
                    raise BudgetExceeded("Content-Length excede o orçamento")
                written = 0
                with temp.open("wb") as stream:
                    for chunk in response.iter_raw(chunk_size=32 * 1024):
                        self.transferred += len(chunk)
                        written += len(chunk)
                        if written > free:
                            raise BudgetExceeded("Download excede o orçamento")
                        if time.monotonic() > deadline:
                            raise TimeoutError("Tempo máximo de streaming excedido")
                        stream.write(chunk)
                if declared and int(declared) != written:
                    raise ValueError("Tamanho recebido difere do anunciado")
            if source.format == "CSV":
                with temp.open(encoding="utf-8-sig", newline="") as stream:
                    rows = csv.DictReader(stream, delimiter=";", strict=True)
                    records = sum(1 for _ in rows)
                    if not rows.fieldnames or rows.fieldnames[0] != "code_muni" or not records:
                        raise ValueError("CSV populacional sem chave ou registros")
            else:
                records = validate_json(temp, source.format)
            digest = sha256(temp)
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)
        return {**meta, "state": "Validada", "acquired_at": datetime.now(UTC).isoformat(),
                "sha256": digest, "bytes": written, "records": records, "cache": False}

    def attempt(self, source: Source, previous: dict) -> dict:
        for attempt in range(2):
            try:
                return self.fetch(source, previous)
            except BudgetExceeded as error:
                return {**asdict(source), "state": "Excedeu limite", "detail": str(error)}
            except (httpx.ConnectTimeout, httpx.ReadTimeout, httpx.RemoteProtocolError):
                if attempt == 0:
                    time.sleep(0.5)
        return {**asdict(source), "state": "Indisponível", "detail": "Transferência interrompida"}


def acquire() -> dict:
    data = root()
    data.mkdir(parents=True, exist_ok=True)
    with FileLock(data / ".build.lock", timeout=10):
        return _acquire()


def _acquire() -> dict:
    bronze = root() / "bronze"
    bronze.mkdir(parents=True, exist_ok=True)
    path = bronze / "manifest.json"
    previous = {row["id"]: row for row in json.loads(path.read_text())["sources"]} if path.is_file() else {}
    results = []
    with httpx.Client(timeout=12, follow_redirects=False) as client:
        manager = Acquisition(bronze, client)
        for source in SOURCES:
            if source.id.endswith("-ALT") and results[0]["state"] == "Validada":
                results.append({**asdict(source), "state": "Disponível",
                                "detail": "Fonte primária validada; alternativa não usada."})
                continue
            try:
                record = manager.attempt(source, previous.get(source.id, {}))
            except (httpx.HTTPError, csv.Error, ValueError, TimeoutError) as error:
                record = {**asdict(source), "state": "Indisponível", "detail": str(error)}
            results.append(record)
    manifest = {"sources": results + UNAVAILABLE, "download_bytes": manager.transferred}
    write_json(path, manifest)
    return manifest
