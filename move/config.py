import os
from pathlib import Path

METRIC_CRS = 31983
WEB_CRS = 4326
MB = 1_000_000


def limit(name: str, default: int) -> int:
    value = int(os.getenv(f"MOVE_{name}", str(default)))
    if value <= 0:
        raise ValueError(f"MOVE_{name} deve ser positivo")
    return value


def root() -> Path:
    return Path(os.getenv("MOVE_DATA_DIR", "data")).resolve()


def mode() -> str:
    value = os.getenv("MOVE_MODE", "DEMO").upper().replace(" ", "_")
    if value not in {"DEMO", "REAL", "REAL_PARTIAL"}:
        raise ValueError("MOVE_MODE inválido")
    return value
