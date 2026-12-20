"""Richtet die Vorschau-Instanz ein und erstellt die Bildschirmfotos für das README.

Aufruf: python shoot.py <Arbeitsordner> [--only TEXT] [--out ORDNER]
Voraussetzung: run_ha.py läuft mit demselben Arbeitsordner; Google Chrome ist installiert.
Alle Werte stammen aus der Demo-Integration oder werden hier erzeugt.
"""

import argparse
import json
import math
import secrets
import time
import urllib.parse
import urllib.request
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import yaml
from playwright.sync_api import Browser, Page, sync_playwright
from websockets.sync.client import connect

BASE = "http://127.0.0.1:8199"
ROOT = Path(__file__).resolve().parents[2]
PC = {"width": 1360, "height": 900}
PHONE = {"width": 390, "height": 844}


def post(path: str, data: dict[str, Any], token: str = "", form: bool = False) -> Any:
    body = urllib.parse.urlencode(data) if form else json.dumps(data)
    headers = {"Content-Type": "application/x-www-form-urlencoded" if form else "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(BASE + path, body.encode(), headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def login(work: Path) -> dict[str, Any]:
    """Beim ersten Lauf Demo-Benutzer anlegen, danach das gespeicherte Token auffrischen."""
    store = work / "tokens.json"
    client = {"client_id": BASE + "/"}
    if store.exists():
        old = json.loads(store.read_text(encoding="utf-8"))
        refresh = {"grant_type": "refresh_token", "refresh_token": old["refresh_token"]}
        return old | post("/auth/token", client | refresh, form=True)
    user = {"name": "Demo", "username": "demo", "password": secrets.token_urlsafe(16), "language": "en"}
    code = post("/api/onboarding/users", client | user)["auth_code"]
    tokens = post("/auth/token", client | {"grant_type": "authorization_code", "code": code}, form=True)
    store.write_text(json.dumps(tokens), encoding="utf-8")
    for step in ("core_config", "analytics"):
        post(f"/api/onboarding/{step}", {}, tokens["access_token"])
    data = client | {"redirect_uri": BASE + "/"}
    post("/api/onboarding/integration", data, tokens["access_token"])
    return tokens


class Socket:
    def __init__(self, token: str) -> None:
        self.ws = connect(BASE.replace("http", "ws") + "/api/websocket", max_size=None, legacy=True)
        self.ws.recv()
        self.ws.send(json.dumps({"type": "auth", "access_token": token}))
        assert json.loads(self.ws.recv())["type"] == "auth_ok"
        self.id = 0

    def call(self, kind: str, **data: Any) -> Any:
        self.id += 1
        self.ws.send(json.dumps({"id": self.id, "type": kind, **data}))
        while True:
            answer = json.loads(self.ws.recv())
            if answer.get("id") == self.id and answer["type"] == "result":
                if not answer["success"]:
                    raise RuntimeError(f"{kind}: {answer['error']}")
                return answer["result"]


def sun(hour: int) -> float:
    return max(0.0, math.sin((hour - 6) / 12 * math.pi)) if 6 <= hour <= 18 else 0.0


def seed_statistics(ws: Socket) -> None:
    """Erfundene Stundenwerte für Energie und Temperaturen (letzte 9 Tage)."""
    now = datetime.now(UTC).replace(minute=0, second=0, microsecond=0)
    hours = [now - timedelta(hours=h) for h in range(24 * 9, 0, -1)]
    series = {
        "grid_in": lambda h: 0.22 + (0.55 if 17 <= h <= 22 else 0.1) * (1 - sun(h)),
        "grid_out": lambda h: 1.1 * sun(h) ** 2,
        "solar": lambda h: 2.3 * sun(h),
        "battery_in": lambda h: 0.6 * sun(h),
        "battery_out": lambda h: 0.45 if 18 <= h <= 23 else 0.02,
        "gas": lambda h: 0.25 if h in (6, 7, 18, 19, 20) else 0.05,
        "water": lambda h: 22 if h in (7, 8, 19) else 3,
    }
    units = {"gas": "m³", "water": "L"}
    for name, value in series.items():
        total, rows = 0.0, []
        for i, start in enumerate(hours):
            total += value(start.hour) * (1 + 0.15 * math.sin(i / 5))
            rows.append({"start": start.isoformat(), "sum": round(total, 3), "state": round(total, 3)})
        meta = {"has_mean": False, "mean_type": 0, "has_sum": True, "source": "preview"}
        unit = units.get(name, "kWh")
        kind = {"m³": "volume", "L": "volume"}.get(unit, "energy")
        meta |= {"name": name.replace("_", " ").title(), "statistic_id": f"preview:{name}"}
        meta |= {"unit_of_measurement": unit, "unit_class": kind}
        ws.call("recorder/import_statistics", metadata=meta, stats=rows)
    for name, base, swing in (("Living room", 21.0, 1.2), ("Bedroom", 18.6, 0.9), ("Outside", 7.0, 4.5)):
        rows = []
        for i, start in enumerate(hours):
            mean = base + swing * math.sin((start.hour - 9) / 24 * 2 * math.pi) + 0.3 * math.sin(i / 7)
            rows.append({"start": start.isoformat(), "mean": mean, "min": mean - 0.4, "max": mean + 0.4})
        meta = {"has_mean": True, "mean_type": 1, "has_sum": False, "source": "preview", "name": name}
        meta |= {"statistic_id": f"preview:{name.lower().replace(' ', '_')}"}
        meta |= {"unit_of_measurement": "°C", "unit_class": "temperature"}
        ws.call("recorder/import_statistics", metadata=meta, stats=rows)


def seed_energy(ws: Socket) -> None:
    none: dict[str, None] = dict.fromkeys(("entity_energy_price", "number_energy_price"))
    flow_from = {"stat_energy_from": "preview:grid_in", "stat_cost": None} | none
    flow_to = {"stat_energy_to": "preview:grid_out", "stat_compensation": None}
    flow_to |= dict.fromkeys(("entity_energy_price_export", "number_energy_price_export"))
    grid = {"type": "grid", "cost_adjustment_day": 0.0} | flow_from | flow_to
    grid_old = {"type": "grid", "cost_adjustment_day": 0.0, "flow_from": [flow_from]}
    grid_old["flow_to"] = [{"stat_energy_to": "preview:grid_out", "stat_compensation": None} | none]
    solar = {"type": "solar", "stat_energy_from": "preview:solar", "config_entry_solar_forecast": None}
    battery = {"type": "battery", "stat_energy_from": "preview:battery_out"}
    battery["stat_energy_to"] = "preview:battery_in"
    gas = {"type": "gas", "stat_energy_from": "preview:gas", "stat_cost": None} | none
    water = {"type": "water", "stat_energy_from": "preview:water", "stat_cost": None} | none
    try:
        ws.call("energy/save_prefs", energy_sources=[grid, solar, battery, gas, water])
    except RuntimeError:
        ws.call("energy/save_prefs", energy_sources=[grid_old, solar, battery, gas, water])


def snippet(name: str) -> dict[str, Any]:
    """Die Vorlagen aus der Anleitung, damit genau das geprüft wird, was Nutzer kopieren."""
    text = (ROOT / "docs" / "card-mod" / f"{name}.yaml").read_text(encoding="utf-8")
    return yaml.safe_load(text)["card_mod"]


def dashboard() -> dict[str, Any]:
    def tile(entity: str, *features: dict[str, Any], **extra: Any) -> dict[str, Any]:
        return {"type": "tile", "entity": entity, "features": list(features), **extra}

    def heading(text: str, icon: str) -> dict[str, Any]:
        return {"type": "heading", "heading": text, "icon": icon}

    def grid(*cards: dict[str, Any]) -> dict[str, Any]:
        return {"type": "grid", "cards": list(cards)}

    def forecast_tile(**extra: Any) -> dict[str, Any]:
        kinds = ("temperature-forecast", "precipitation-forecast")
        features = [{"type": kind, "forecast_type": "hourly"} for kind in kinds]
        return tile("weather.demo_weather_north", *features, name="Next hours", **extra)

    badges = ["sensor.outside_temperature", "sensor.outside_humidity", "alarm_control_panel.security"]
    stats = [f"preview:{x}" for x in ("living_room", "bedroom", "outside")]
    home = [
        grid(
            heading("Lights", "mdi:lightbulb-group"),
            tile("light.ceiling_lights", {"type": "light-brightness"}, name="Ceiling"),
            tile("light.kitchen_lights", {"type": "light-brightness"}, name="Kitchen"),
            tile("light.bed_light", name="Bed light"),
            tile("switch.decorative_lights", {"type": "toggle"}, name="Decoration"),
            heading("Security", "mdi:shield-home"),
            tile("lock.front_door", name="Front door"),
            tile("lock.kitchen_door", name="Kitchen door"),
            tile("switch.ac", {"type": "toggle"}, name="AC"),
            tile("cover.living_room_window", {"type": "cover-open-close"}, name="Blinds"),
            tile("binary_sensor.basement_floor_wet", name="Basement"),
        ),
        grid(
            heading("Climate", "mdi:thermostat"),
            {"type": "thermostat", "entity": "climate.hvac", "name": "Living room"},
            {
                "type": "gauge",
                "entity": "sensor.outside_humidity",
                "name": "Humidity",
                "severity": {"green": 40, "yellow": 60, "red": 75},
                "grid_options": {"columns": 6},
            },
            {
                "type": "sensor",
                "entity": "sensor.outside_temperature",
                "name": "Outside",
                "graph": "line",
                "grid_options": {"columns": 6},
            },
        ),
        grid(
            heading("Media", "mdi:music"),
            {"type": "media-control", "entity": "media_player.walkman"},
            heading("Temperatures", "mdi:chart-line"),
            {
                "type": "statistics-graph",
                "title": "Last 3 days",
                "entities": stats,
                "days_to_show": 3,
                "period": "hour",
                "stat_types": ["mean"],
                "chart_type": "line",
            },
        ),
    ]
    entities = ["light.bed_light", "switch.ac", "number.volume", "select.speed", "text.text"]
    more = [
        grid(
            heading("Controls", "mdi:tune"),
            {"type": "entities", "title": "Devices", "entities": entities},
            {"type": "button", "entity": "switch.ac", "name": "AC"},
        ),
        grid(
            heading("Weather", "mdi:weather-partly-cloudy"),
            forecast_tile(),
            heading("History", "mdi:history"),
            {
                "type": "history-graph",
                "title": "Today",
                "hours_to_show": 24,
                "entities": ["lock.front_door", "switch.ac", *badges[:2]],
            },
            {"type": "weather-forecast", "entity": "weather.demo_weather_south", "forecast_type": "daily"},
        ),
        grid(
            heading("Notes", "mdi:information"),
            {
                "type": "markdown",
                "content": "### Status\n"
                '<ha-alert alert-type="success">All services are running.</ha-alert>\n'
                '<ha-alert alert-type="info">Update available.</ha-alert>\n'
                '<ha-alert alert-type="warning">Battery below 20 %.</ha-alert>\n'
                '<ha-alert alert-type="error">Sensor not reachable.</ha-alert>\n\n'
                "Plain text with a [link](#) and `code`.",
            },
            {"type": "todo-list", "entity": "todo.shopping_list"},
        ),
    ]
    toggle, modes = {"type": "toggle"}, {"type": "climate-hvac-modes"}
    wide = {"grid_options": {"columns": 12}}
    alarm = ("alarm_control_panel.security", {"type": "alarm-modes"})
    templates = [
        grid(
            heading("Theme only", "mdi:palette"),
            tile("switch.decorative_lights", toggle, name="Decoration"),
            tile("switch.ac", toggle, name="AC"),
            tile("climate.hvac", modes, name="Climate", **wide),
            tile(*alarm, name="Alarm", **wide),
            forecast_tile(),
        ),
        grid(
            heading("With card-mod snippet", "mdi:code-braces"),
            tile("switch.decorative_lights", toggle, name="Decoration", card_mod=snippet("toggle")),
            tile("switch.ac", toggle, name="AC", card_mod=snippet("toggle")),
            tile("climate.hvac", modes, name="Climate", card_mod=snippet("modes"), **wide),
            tile(*alarm, name="Alarm", card_mod=snippet("alarm"), **wide),
            forecast_tile(card_mod=snippet("weather")),
        ),
    ]
    view = {"type": "sections", "max_columns": 3}
    return {
        "views": [
            view | {"title": "Home", "path": "home", "badges": badges, "sections": home},
            view | {"title": "More", "path": "more", "sections": more},
            view | {"title": "Snippets", "path": "snippets", "sections": templates, "subview": True},
        ]
    }


READY_JS = """() => {
  let cards = 0, size = 0, busy = 0;
  const walk = (root) => root.querySelectorAll('*').forEach((el) => {
    if (el.localName === 'ha-card') { cards += 1; size += el.offsetHeight; }
    if (el.localName === 'ha-spinner' && el.offsetHeight) busy += 1;
    if (el.localName === 'canvas') size += el.width;
    if (el.shadowRoot) walk(el.shadowRoot);
  });
  walk(document);
  const key = `${cards}:${size}:${busy}`;
  window.__same = cards > 3 && !busy && key === window.__key ? (window.__same || 0) + 1 : 0;
  window.__key = key;
  return window.__same >= 4;
}"""


class Camera:
    def __init__(self, browser: Browser, tokens: dict[str, Any], out: Path, only: str) -> None:
        self.browser, self.tokens, self.out, self.only = browser, tokens, out, only

    def wanted(self, name: str) -> bool:
        return self.only in name

    def open(self, theme: str, dark: bool, path: str, phone: bool) -> Page:
        context = self.browser.new_context(
            viewport=PHONE if phone else PC,
            device_scale_factor=2 if phone else 1,
            has_touch=phone,
            color_scheme="dark" if dark else "light",
            locale="en-GB",
        )
        # Nur die lokale Instanz: keine Anfragen ins Internet
        context.route("**/*", lambda r: r.continue_() if r.request.url.startswith(BASE) else r.abort())
        expires = int(datetime.now(UTC).timestamp() * 1000) + self.tokens["expires_in"] * 1000
        auth = self.tokens | {"hassUrl": BASE, "clientId": BASE + "/", "expires": expires}
        storage = {"hassTokens": auth, "selectedTheme": {"theme": theme, "dark": dark}}
        storage |= {"dockedSidebar": "docked"}
        script = "".join(
            f"localStorage.setItem({json.dumps(k)},{json.dumps(json.dumps(v))});" for k, v in storage.items()
        )
        context.add_init_script(script)
        page = context.new_page()
        page.goto(BASE + path)
        page.wait_for_function("() => !document.querySelector('#ha-launch-screen')", timeout=60_000)
        # Fertig, wenn sich Karten und Diagramme bei vier Messungen in Folge nicht mehr ändern
        page.wait_for_function(READY_JS, polling=250, timeout=60_000)
        return page

    def save(self, page: Page, name: str) -> None:
        if name.startswith(("plus", "snippets")):
            page.wait_for_timeout(4000)  # card-mod setzt seine Stile verzögert und mit Übergang
        page.screenshot(path=self.out / f"{name}.png")
        page.context.close()
        print(name)

    def view(self, name: str, theme: str, dark: bool, path: str, phone: bool = False) -> None:
        if self.wanted(name):
            self.save(self.open(theme, dark, path, phone), name)

    def dialog(self, name: str, dark: bool, entity: str, phone: bool = False) -> None:
        if not self.wanted(name):
            return
        page = self.open("Nachtglas", dark, "/demo-home/home", phone)
        page.evaluate(
            """(entityId) => document.querySelector('home-assistant').dispatchEvent(
              new CustomEvent('hass-more-info', {detail: {entityId}, bubbles: true, composed: true}))""",
            entity,
        )
        page.wait_for_timeout(2000)
        self.save(page, name)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=Path)
    parser.add_argument("--only", default="")
    parser.add_argument("--out", type=Path, default=ROOT / "docs" / "images")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    tokens = login(args.work)
    ws = Socket(tokens["access_token"])
    while ws.call("get_config")["state"] != "RUNNING":
        time.sleep(1)
    seeded = args.work / "seeded"
    if not seeded.exists():
        seed_statistics(ws)
        seed_energy(ws)
        for item in ("Coffee", "Tomatoes", "Bread"):
            data = {"entity_id": "todo.shopping_list", "item": item}
            ws.call("call_service", domain="todo", service="add_item", service_data=data)
        seeded.touch()
    data = {"entity_id": "switch.ac"}
    ws.call("call_service", domain="switch", service="turn_on", service_data=data)
    # Code der Demo-Integration von Home Assistant
    data = {"entity_id": "alarm_control_panel.security", "code": "1234"}
    ws.call("call_service", domain="alarm_control_panel", service="alarm_arm_home", service_data=data)
    ws.call("call_service", domain="frontend", service="reload_themes", service_data={})
    if not any(d["url_path"] == "demo-home" for d in ws.call("lovelace/dashboards/list")):
        ws.call("lovelace/dashboards/create", url_path="demo-home", title="Home", icon="mdi:home-heart")
    ws.call("lovelace/config/save", url_path="demo-home", config=dashboard())
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        cam = Camera(browser, tokens, args.out, args.only)
        for dark in (True, False):
            mode = "dark" if dark else "light"
            cam.view(f"home-{mode}", "Nachtglas", dark, "/demo-home/home")
            cam.view(f"more-{mode}", "Nachtglas", dark, "/demo-home/more")
            cam.view(f"energy-{mode}", "Nachtglas", dark, "/energy")
            cam.view(f"phone-{mode}", "Nachtglas", dark, "/demo-home/home", phone=True)
            cam.dialog(f"dialog-{mode}", dark, "light.ceiling_lights")
            cam.view(f"plus-{mode}", "Nachtglas Plus", dark, "/demo-home/home")
            cam.view(f"snippets-{mode}", "Nachtglas Plus", dark, "/demo-home/snippets")
        cam.dialog("phone-dialog-dark", True, "climate.hvac", phone=True)
        for accent in ("Mint", "Orange", "Violet"):
            cam.view(f"accent-{accent.lower()}", f"Nachtglas {accent}", True, "/demo-home/home")
            cam.view(f"accent-{accent.lower()}-light", f"Nachtglas {accent}", False, "/demo-home/home")
        browser.close()


if __name__ == "__main__":
    main()
