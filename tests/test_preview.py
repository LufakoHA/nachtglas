"""Prüft, dass die Vorschau-Instanz nur auf dem eigenen Rechner erreichbar sein kann."""

import importlib.util
import json
import socket
from collections.abc import Iterator
from pathlib import Path
from types import ModuleType

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "tools" / "preview" / "run_ha.py"


@pytest.fixture
def run_ha(monkeypatch: pytest.MonkeyPatch) -> Iterator[ModuleType]:
    monkeypatch.setattr(socket.socket, "listen", socket.socket.listen)  # danach wiederherstellen
    spec = importlib.util.spec_from_file_location("run_ha", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    yield module


def test_only_localhost_may_listen(run_ha: ModuleType) -> None:
    run_ha.refuse_network()
    with socket.socket() as allowed:
        allowed.bind(("127.0.0.1", 0))
        allowed.listen()
    with socket.socket() as refused:
        refused.bind(("0.0.0.0", 0))
        with pytest.raises(PermissionError):
            refused.listen()


def test_http_settings_are_confirmed(run_ha: ModuleType, tmp_path: Path) -> None:
    """Nur vorgemerkte Einstellungen würde HA nach fünf Minuten durch Port 8123 im Netz ersetzen."""
    run_ha.restrict_to_localhost(tmp_path)
    data = json.loads((tmp_path / ".storage" / "http").read_text(encoding="utf-8"))["data"]
    assert data["stable"]["server_host"] == ["127.0.0.1"]
    assert data["pending"] is None
