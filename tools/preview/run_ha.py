"""Startet Home Assistant als reine Theme-Vorschau, nur unter 127.0.0.1 erreichbar.

Aufruf: python run_ha.py <Arbeitsordner>
Es laufen nur die eingebauten Demo-Daten, keine Geräteerkennung. Unter Windows werden die fehlenden
Linux-Module ersetzt; das genügt für die Vorschau, nicht für einen echten Betrieb.
"""

import asyncio
import json
import signal
import sys
import types
from pathlib import Path

PORT = 8199
ROOT = Path(__file__).resolve().parents[2]
CONFIG = f"""homeassistant:
  name: Demo
  latitude: 52.0
  longitude: 5.0
  elevation: 0
  unit_system: metric
  time_zone: Europe/Berlin
  currency: EUR
  country: DE
frontend:
  themes: !include_dir_merge_named {(ROOT / "themes").as_posix()}
config:
history:
recorder:
energy:
demo:
"""


def restrict_to_localhost(config_dir: Path) -> None:
    """HTTP-Einstellungen vor dem ersten Start als bestätigt ablegen.

    Über configuration.yaml wären sie nur vorgemerkt: HA fiele nach fünf Minuten auf seinen Standard
    zurück (Port 8123 im ganzen Netz).
    """
    http = {
        "server_host": ["127.0.0.1"],
        "server_port": PORT,
        "cors_allowed_origins": [],
        "login_attempts_threshold": -1,
        "ip_ban_enabled": True,
        "ssl_profile": "intermediate_v6",
        "ssl_peer_certificate_remote": False,
        "use_x_frame_options": True,
        "created_at": "2026-01-01T00:00:00+00:00",
        "error": None,
        "error_message": None,
    }
    data = {"stable": http, "pending": None, "yaml_migration_done": True}
    store = {"version": 3, "minor_version": 2, "key": "http", "data": data}
    path = config_dir / ".storage" / "http"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(store), encoding="utf-8")


def stub_audio() -> None:
    """Sprachmodule ohne fertiges Windows-Paket; die Vorschau nutzt keine Sprachsteuerung."""
    for module, name in (("pymicro_vad", "MicroVad"), ("pyspeex_noise", "AudioProcessor")):
        stub = types.ModuleType(module)
        setattr(stub, name, type(name, (), {}))
        sys.modules[module] = stub


def patch_windows() -> None:
    fcntl = types.ModuleType("fcntl")
    fcntl.LOCK_EX, fcntl.LOCK_NB = 2, 4  # type: ignore[attr-defined]
    fcntl.flock = lambda *_: None  # type: ignore[attr-defined]
    resource = types.ModuleType("resource")
    resource.RLIMIT_NOFILE = 7  # type: ignore[attr-defined]
    resource.getrlimit = lambda *_: (65536, 65536)  # type: ignore[attr-defined]
    sys.modules.update(fcntl=fcntl, resource=resource)
    signal.SIGHUP = signal.SIGTERM  # type: ignore[attr-defined]
    asyncio.BaseEventLoop.add_signal_handler = lambda *_: None  # type: ignore[method-assign]
    asyncio.BaseEventLoop.remove_signal_handler = lambda *_: False  # type: ignore[method-assign]


def main() -> int:
    config_dir = Path(sys.argv[1]).resolve() / "config"
    config_dir.mkdir(parents=True, exist_ok=True)
    (config_dir / "configuration.yaml").write_text(CONFIG, encoding="utf-8")
    restrict_to_localhost(config_dir)
    arguments = ["hass", "-c", str(config_dir)]
    if sys.platform == "win32":
        patch_windows()
        stub_audio()
        arguments += ["--skip-pip-packages", "pymicro-vad,pyspeex-noise"]
    from homeassistant import __main__ as hass_main

    hass_main.validate_os = lambda: None
    sys.argv = arguments
    return hass_main.main()


if __name__ == "__main__":
    sys.exit(main())
