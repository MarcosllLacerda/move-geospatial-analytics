import pytest

from move.pipeline import build


@pytest.fixture(scope="session")
def fixture_root(tmp_path_factory):
    return tmp_path_factory.mktemp("move-data")


@pytest.fixture()
def local_data(monkeypatch, fixture_root):
    monkeypatch.setenv("MOVE_DATA_DIR", str(fixture_root))
    monkeypatch.setenv("MOVE_MODE", "DEMO")
    return fixture_root


@pytest.fixture()
def demo_profile(local_data):
    return build("DEMO")
