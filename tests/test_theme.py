"""Prüft die Theme-Datei: Aufbau, Vollständigkeit und Kontraste (WCAG AA)."""

import json
import math
import re
from itertools import combinations
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
THEME_FILE = ROOT / "themes" / "nachtglas.yaml"
TEXT = THEME_FILE.read_text(encoding="utf-8")
THEMES: dict[str, dict] = yaml.safe_load(TEXT)
ACCENTS = ["", " Mint", " Orange", " Violet"]
NAMES = [f"Nachtglas{plus}{accent}" for plus in ("", " Plus") for accent in ACCENTS]
CASES = [(name, mode) for name in NAMES for mode in ("dark", "light")]
TEXT_MIN = 4.5  # WCAG AA, normaler Text
GRAPHIC_MIN = 3.0  # WCAG AA, Symbole, Bedienelemente, Diagramme
HUE_MIN = 25  # Grad im OKLCH-Farbkreis zwischen Akzent, OK, Warnung und Fehler
WHITE: tuple[float, float, float] = (255, 255, 255)
# Bereiche mit Umschaltknopf, auf dem Home Assistant ein weißes Symbol zeichnet
TOGGLES = ["light-active", "switch-active", "input_boolean-active", "automation-active", "group-active"]
TOGGLES += ["fan-active", "humidifier-on", "valve-active", "siren-active"]

NAMED_COLORS = ["red", "pink", "purple", "deep-purple", "indigo", "blue", "light-blue", "cyan", "teal"]
NAMED_COLORS += ["green", "light-green", "lime", "yellow", "amber", "orange", "deep-orange", "brown"]

Rgb = tuple[float, float, float]


def merged(name: str, mode: str) -> dict[str, str]:
    theme = THEMES[name]
    return {k: v for k, v in theme.items() if k != "modes"} | theme["modes"][mode]


def rgb(value: str) -> Rgb:
    return tuple(int(value[i : i + 2], 16) for i in (1, 3, 5))  # type: ignore[return-value]


def over(value: str, below: Rgb) -> Rgb:
    """Farbe (#RRGGBB oder rgba(...)) deckend auf den Untergrund rechnen."""
    if value.startswith("#"):
        return rgb(value)
    r, g, b, a = (float(x) for x in re.findall(r"[\d.]+", value))
    return tuple(a * c + (1 - a) * d for c, d in zip((r, g, b), below, strict=True))  # type: ignore[return-value]


def luminance(color: Rgb) -> float:
    parts = [c / 255 for c in color]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: Rgb, b: Rgb) -> float:
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def hue(color: Rgb) -> float:
    """Farbton im OKLCH-Farbraum; er entspricht dem gesehenen Unterschied besser als HSL."""
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (x / 255 for x in color))
    long = math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b)
    medium = math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b)
    short = math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b)
    a = 1.9779984951 * long - 2.4285922050 * medium + 0.4505937099 * short
    b2 = 0.0259040371 * long + 0.7827717662 * medium - 0.8086757660 * short
    return math.degrees(math.atan2(b2, a)) % 360


def resolve(values: dict[str, str], key: str) -> str:
    value = values[key]
    while match := re.fullmatch(r"var\(--([a-z0-9-]+)\)", value):
        value = values[match[1]]
    return value


def surfaces(v: dict[str, str]) -> dict[str, Rgb]:
    page = rgb(v["primary-background-color"])
    # Hellster Punkt des Verlaufs: ungünstigster Untergrund für durchscheinende Karten
    glow = rgb(re.findall(r"#[0-9A-F]{6}", v["lovelace-background"])[0])
    return {
        "Seite": page,
        "Verlauf": glow,
        "Karte": over(v["ha-card-background"], page),
        "Karte auf Verlauf": over(v["ha-card-background"], glow),
        "Dialog": rgb(v["card-background-color"]),
        "Chip und Nebenfläche": rgb(v["secondary-background-color"]),
        "Seitenleiste": rgb(v["sidebar-background-color"]),
        "Kopfzeile": rgb(v["app-header-background-color"]),
        "Eingabefeld": rgb(v["input-fill-color"]),
    }


def test_all_variants_exist() -> None:
    assert list(THEMES) == NAMES


@pytest.mark.parametrize("name", NAMES)
def test_only_strings_like_home_assistant_expects(name: str) -> None:
    theme = THEMES[name]
    assert set(theme["modes"]) == {"dark", "light"}
    flat = [theme["modes"]["dark"], theme["modes"]["light"]]
    flat.append({k: v for k, v in theme.items() if k != "modes"})
    assert all(isinstance(k, str) and isinstance(v, str) for part in flat for k, v in part.items())


def test_merged_blocks_do_not_overlap() -> None:
    """Home Assistant warnt bei jedem Schlüssel, der durch „<<“ doppelt vorkommt."""
    doubles: list[str] = []

    def keys(node: yaml.MappingNode) -> list[str]:
        found: list[str] = []
        for key, value in node.value:
            if key.tag == "tag:yaml.org,2002:merge":
                parts = value.value if isinstance(value, yaml.SequenceNode) else [value]
                for part in parts:
                    found += keys(part)
            else:
                found.append(key.value)
                if isinstance(value, yaml.MappingNode):
                    keys(value)
        doubles.extend({k for k in found if found.count(k) > 1})
        return found

    root = yaml.compose(TEXT)
    assert isinstance(root, yaml.MappingNode)
    keys(root)
    assert not doubles, doubles


@pytest.mark.parametrize("name", NAMES)
def test_modes_define_the_same_keys(name: str) -> None:
    assert set(THEMES[name]["modes"]["dark"]) == set(THEMES[name]["modes"]["light"])


@pytest.mark.parametrize(("name", "mode"), CASES)
def test_text_contrast(name: str, mode: str) -> None:
    v = merged(name, mode)
    keys = ["primary-text-color", "secondary-text-color", "primary-color"]
    keys += ["success-color", "warning-color", "error-color", "info-color"]
    bad = [
        f"{key} auf {where}: {value:.2f}"
        for key in keys
        for where, below in surfaces(v).items()
        if (value := contrast(rgb(resolve(v, key)), below)) < TEXT_MIN
    ]
    assert not bad, bad


@pytest.mark.parametrize(("name", "mode"), CASES)
def test_text_on_filled_areas(name: str, mode: str) -> None:
    v = merged(name, mode)
    pairs = [("text-primary-color", "primary-color")]
    pairs += [("text-primary-color", "nachtglas-accent-hover")]
    pairs += [("text-light-primary-color", "light-primary-color")]
    pairs += [("ha-tooltip-text-color", "ha-tooltip-background-color")]
    pairs += [("nachtglas-on-status", f"{s}-color") for s in ("success", "warning", "error")]
    bad = [
        f"{a} auf {b}: {value:.2f}"
        for a, b in pairs
        if (value := contrast(rgb(resolve(v, a)), rgb(resolve(v, b)))) < TEXT_MIN
    ]
    assert not bad, bad


@pytest.mark.parametrize(("name", "mode"), CASES)
def test_graphics_contrast(name: str, mode: str) -> None:
    v = merged(name, mode)
    prefixes = ("graph-color-", "energy-", "state-climate-")
    keys = [k for k in v if k.startswith(prefixes)]
    keys += [f"{name}-color" for name in NAMED_COLORS]
    keys += ["disabled-text-color", "state-inactive-color", "input-idle-line-color"]
    bad = [
        f"{key} auf {where}: {value:.2f}"
        for key in keys
        for where in ("Karte", "Karte auf Verlauf", "Dialog")
        if (value := contrast(rgb(resolve(v, key)), surfaces(v)[where])) < GRAPHIC_MIN
    ]
    assert not bad, bad


@pytest.mark.parametrize("name", NAMES)
def test_light_mode_edges_are_visible(name: str) -> None:
    """Kartenrand (auch für Chips) gegen Hintergrund und Karte; Karten sind reinweiß."""
    v = merged(name, "light")
    where = surfaces(v)
    assert rgb(v["card-background-color"]) == WHITE
    bad = [
        f"{key} auf {area}: {value:.2f}"
        for key in ("ha-card-border-color", "outline-color")
        for area in ("Seite", "Verlauf", "Karte")
        if not ("Plus" in name and key == "ha-card-border-color")  # siehe test_plus_edge_is_visible
        if (value := contrast(rgb(resolve(v, key)), where[area])) < GRAPHIC_MIN
    ]
    assert not bad, bad


@pytest.mark.parametrize(("name", "mode"), CASES)
def test_first_chart_line_has_the_accent_colour(name: str, mode: str) -> None:
    v = merged(name, mode)
    colors = [resolve(v, f"graph-color-{i}") for i in range(1, 9)]
    assert colors[0] == v["primary-color"]
    assert len(set(colors)) == len(colors)


@pytest.mark.parametrize(("name", "mode"), CASES)
def test_toggle_button_icon(name: str, mode: str) -> None:
    """Weißes Symbol auf dem Knopf; dieselbe Farbe dient als Symbol auf der Karte und im Farbkreis."""
    v = merged(name, mode)
    card = surfaces(v)["Karte"]
    for domain in TOGGLES:
        button = rgb(resolve(v, f"state-{domain}-color"))
        circle = tuple(0.2 * c + 0.8 * d for c, d in zip(button, card, strict=True))
        assert contrast(WHITE, button) >= TEXT_MIN, domain
        assert contrast(button, card) >= GRAPHIC_MIN, domain
        assert contrast(button, circle) >= GRAPHIC_MIN, domain  # type: ignore[arg-type]


@pytest.mark.parametrize(("name", "mode"), CASES)
def test_accent_and_status_colours_differ(name: str, mode: str) -> None:
    v = merged(name, mode)
    hues = {k: hue(rgb(resolve(v, f"{k}-color"))) for k in ("primary", "success", "warning", "error")}
    bad = [
        f"{a}/{b}: {distance:.0f} Grad"
        for a, b in combinations(hues, 2)
        if (distance := min((hues[a] - hues[b]) % 360, (hues[b] - hues[a]) % 360)) < HUE_MIN
    ]
    assert not bad, bad


@pytest.mark.parametrize("name", NAMES)
def test_card_mod_only_in_plus(name: str) -> None:
    keys = [k for k in THEMES[name] if k.startswith("card-mod-")]
    assert bool(keys) == ("Plus" in name)
    if keys:
        assert THEMES[name]["card-mod-theme"] == name
        # „…-yaml“-Schlüssel legen card-mod 4.2.1 ab HA 2026.9 komplett still (card-mod-Issue 617)
        assert not [k for k in keys if k.endswith("-yaml")]


@pytest.mark.parametrize("mode", ["dark", "light"])
@pytest.mark.parametrize("name", [n for n in NAMES if "Plus" in n])
def test_plus_edge_is_visible(name: str, mode: str) -> None:
    """Leuchtrand gegen die Seite, er ersetzt den normalen Kartenrand."""
    v = merged(name, mode)
    page = surfaces(v)["Seite"]
    r, g, b = rgb(v["primary-color"])
    edge = over(f"rgba({r}, {g}, {b}, {resolve(v, 'nachtglas-edge')})", page)
    assert contrast(edge, page) >= GRAPHIC_MIN


@pytest.mark.parametrize("name", [n for n in NAMES if "Plus" in n])
def test_plus_glow_is_made_of_variables(name: str) -> None:
    """Mushroom-Chips und Bubble Card bekommen den Leuchtrand nur über Variablen, nicht über card-mod."""
    dark, light = merged(name, "dark"), merged(name, "light")
    for v in (dark, light):
        assert resolve(v, "ha-card-border-color") == v["nachtglas-glow-edge"]
        assert (
            resolve(v, "ha-card-box-shadow") == resolve(v, "bubble-box-shadow") == v["nachtglas-glow-shadow"]
        )
        assert "var(--ha-card-border-color)" in v["bubble-border"]
        assert "inset" not in v["nachtglas-glow-shadow"]  # kein zweiter innerer Schein
        assert "box-shadow" not in v["card-mod-card"]
    assert float(resolve(light, "nachtglas-glow")) < float(resolve(dark, "nachtglas-glow"))


def test_no_external_requests() -> None:
    assert not re.search(r"https?://|url\(|@import", TEXT)


def test_phone_sheet_edge_ends_at_the_round_corners() -> None:
    """Der Rahmen am Handy ist eckig: Die Linie muss vor den runden Ecken enden."""
    theme = THEMES["Nachtglas"]
    radius = int(theme["ha-border-radius-2xl"].removesuffix("px"))
    assert theme["ha-border-radius-2xl"] == theme["ha-dialog-border-radius"]
    assert theme["wa-shadow-l"].startswith(f"0 -{radius + 1}px 0 -{radius}px var(--outline-color)")


def styles(node: dict | str) -> list[str]:
    return [node] if isinstance(node, str) else [css for part in node.values() for css in styles(part)]


SNIPPETS = sorted((Path(__file__).parent.parent / "docs" / "card-mod").glob("*.yaml"))


@pytest.mark.parametrize("path", SNIPPETS, ids=lambda p: p.stem)
def test_snippet_is_complete_and_documented(path: Path) -> None:
    snippet = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert set(snippet) == {"card_mod"}
    assert styles(snippet["card_mod"]["style"])
    assert all(css.count("{") == css.count("}") > 0 for css in styles(snippet["card_mod"]["style"]))
    for readme in ("README.md", "README.de.md"):
        assert f"docs/card-mod/{path.name})" in (path.parents[2] / readme).read_text(encoding="utf-8")


def test_alarm_snippet_survives_rebuilt_buttons() -> None:
    """HA erzeugt die Knöpfe nach dem Scharfschalten neu, Stile in ihnen gingen verloren."""
    path = next(p for p in SNIPPETS if p.stem == "alarm")
    selectors = yaml.safe_load(path.read_text(encoding="utf-8"))["card_mod"]["style"]
    assert all("ha-control-select $" not in selector for selector in selectors)


def test_minimum_version_is_documented() -> None:
    version = json.loads((ROOT / "hacs.json").read_text(encoding="utf-8"))["homeassistant"]
    for readme in ("README.md", "README.de.md"):
        assert f"Home Assistant **{version.removesuffix('.0')}**" in (ROOT / readme).read_text(
            encoding="utf-8"
        )


def test_workflow_is_pinned_and_read_only() -> None:
    text = (ROOT / ".github" / "workflows" / "validate.yml").read_text(encoding="utf-8")
    used = re.findall(r"uses: (\S+)", text)
    assert used and all(re.search(r"@(sha256:[0-9a-f]{64}|[0-9a-f]{40})$", action) for action in used)
    assert yaml.safe_load(text)["permissions"] == {"contents": "read"}
    assert "pull_request_target" not in text and "secrets." not in text


@pytest.mark.parametrize("path", [THEME_FILE, *SNIPPETS], ids=lambda p: p.stem)
def test_no_external_resources_or_scripts(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    assert not re.search(r"https?:|//[a-z]|url\(|@import|<script|javascript:|\{[{%]", text, re.I)
