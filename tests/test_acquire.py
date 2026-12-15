import json
from dataclasses import replace
from zipfile import ZipFile

import httpx
import pytest

from move.acquire import Acquisition, BudgetExceeded, sha256, validate_zip
from move.sources import SOURCES

VALID = {"type": "FeatureCollection", "features": [{"type": "Feature"}]}


def test_cache_and_checksum(tmp_path):
    requests = []
    def upstream(request):
        requests.append(request.url)
        payload = json.dumps(VALID).encode()
        return httpx.Response(200, stream=httpx.ByteStream(payload), headers={"Content-Length": str(len(payload))})

    with httpx.Client(transport=httpx.MockTransport(upstream)) as client:
        fetch = Acquisition(tmp_path, client)
        result = fetch.fetch(SOURCES[0], {})
        path = tmp_path / "MOVE-01.json"
        assert result["sha256"] == sha256(path)
        assert result["records"] == 1
        assert fetch.fetch(SOURCES[0], result)["cache"]
        assert len(requests) == 1
        path.write_bytes(b"corrupted")
        assert not fetch.fetch(SOURCES[0], result)["cache"]
        assert len(requests) == 2


def test_budget_and_bad_destination(tmp_path, monkeypatch):
    monkeypatch.setenv("MOVE_ITEM_BYTES", "24")
    def upstream(request):
        payload = json.dumps(VALID).encode()
        return httpx.Response(200, stream=httpx.ByteStream(payload), headers={"Content-Length": str(len(payload))})
    with httpx.Client(transport=httpx.MockTransport(upstream)) as client:
        fetch = Acquisition(tmp_path, client)
        with pytest.raises(BudgetExceeded):
            fetch.fetch(SOURCES[0], {})
        assert not (tmp_path / "MOVE-01.part").exists()
        with pytest.raises(ValueError, match="Domínio"):
            fetch.fetch(replace(SOURCES[0], url="https://127.0.0.1/data"), {})


def test_failure_state_and_no_redirect(tmp_path):
    def upstream(request):
        return httpx.Response(302, headers={"location": "https://example.org"})
    with httpx.Client(transport=httpx.MockTransport(upstream), follow_redirects=False) as client:
        with pytest.raises(httpx.HTTPStatusError):
            Acquisition(tmp_path, client).attempt(SOURCES[0], {})
    assert not (tmp_path / "MOVE-01.json").exists()


def test_zip_limits_and_paths(tmp_path):
    path = tmp_path / "source.zip"
    with ZipFile(path, "w") as archive:
        archive.writestr("../escape.txt", "secret")
    with pytest.raises(ValueError, match="Caminho"):
        validate_zip(path, 100)
    with ZipFile(path, "w") as archive:
        archive.writestr("large.txt", "a" * 101)
    with pytest.raises(BudgetExceeded):
        validate_zip(path, 100)
    path.write_bytes(b"not a zip")
    from zipfile import BadZipFile
    with pytest.raises(BadZipFile):
        validate_zip(path, 100)
