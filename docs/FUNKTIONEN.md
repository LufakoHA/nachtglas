# Funktionen

## Überblick

Nachtglas ändert nur das Aussehen von Home Assistant. Es steuert keine Geräte und liest keine Daten.

- Vier Akzentfarben, jeweils dunkel und hell
- Plus-Varianten mit Leuchträndern
- Prüfungen und Vorschau für die Weiterentwicklung

## Theme und Varianten

- **Wozu:** Einheitliches dunkles oder helles Aussehen mit einer Akzentfarbe.
- **Aufruf:** Im Benutzerprofil das Design wählen, oder für alle die Aktion `frontend.set_theme`.
- **Beispiel:** „Nachtglas Orange“ und Modus dunkel: aktive Schalter und Menüpunkte leuchten orange.
- **Einstellungen:** Farben in `themes/nachtglas.yaml`, je Akzent die Blöcke `&…-dark` und `&…-light`.
- **Aufbau:** Gemeinsame Werte in `&base`, Flächen und Zustandsfarben in `&dark` und `&light`.
  Siehe [ADR 0001](adr/0001-ein-theme-nur-mit-variablen.md).
- **Zustandsfarben:** OK, Warnung und Fehler stehen je Akzent in denselben Blöcken, damit sie sich vom
  Akzent unterscheiden. Orange hat deshalb eine gelbere Warnfarbe, Mint ein kräftigeres Grün.
- **Umschalter:** `nachtglas-button` ist der dunklere Akzentton, auf dem das weiße Symbol lesbar bleibt.
- **Grenzen:** siehe „Bekannte Grenzen“ im [README](../README.de.md).
- **Fehlerbilder:** Das Theme fehlt in der Liste: `frontend: themes:` in der `configuration.yaml`
  prüfen, danach neu starten. Alte Farben bleiben stehen: Seite neu laden, in der App den
  Frontend-Cache leeren.

## Plus-Varianten

- **Wozu:** Leuchtränder um Karten, ruhige Medienkarte, im dunklen Modus durchscheinende Flächen.
- **Aufruf:** Design „Nachtglas Plus …“ wählen, card-mod über HACS installieren.
- **Einstellungen:** `nachtglas-edge` (Rand) und `nachtglas-glow` (Schein) in den Blöcken `&glass-…`,
  jeweils 0 bis 1.
- **Grenzen:** Ohne card-mod fehlen nur diese Effekte. Karten ohne `ha-card` bleiben unverändert.
  `card-mod-…-yaml`-Schlüssel sind tabu, siehe [ADR 0003](adr/0003-knoepfe-und-card-mod.md).
- **Fehlerbilder:** Kein Schein: prüfen, ob card-mod geladen ist, dann die Seite neu laden.

## Vorlagen für einzelne Karten

- **Wozu:** Teile einer Kachel ändern, die kein Theme erreicht: Knopf, Modus von
  Thermostat und Alarmanlage, Wetterlinien.
- **Aufruf:** Karte bearbeiten, Code-Editor anzeigen, Inhalt aus `docs/card-mod/` unten anfügen.
- **Beispiel:** `toggle.yaml` an einer Schalter-Kachel: getönter Knopf, Rand und Symbol im Akzent.
- **Grenzen:** Braucht card-mod, gilt nur für die jeweilige Karte. Bei der Alarmanlage ist nur die Fläche
  getönt, ohne Rand, weil Home Assistant die Knöpfe nach dem Scharfschalten neu erzeugt.
- **Fehlerbilder:** Keine Wirkung: Einrückung prüfen, `card_mod:` muss ganz links stehen.

## Prüfungen

- **Aufruf:** `pip install -r requirements-dev.txt`, dann `pytest` und `ruff check .`
- **Ergebnis:** Alle Tests grün. Ein zu schwacher Kontrast nennt Farbe, Fläche und Wert.
- **Datenschutz:** `python tools/check_privacy.py` sucht in Dateien, Bild-Metadaten und Commit-Texten nach
  privaten Angaben. Eigene Namen stehen lokal in `.private-words`. Läuft auch vor jedem Commit.
- **Automatisch:** GitHub Actions prüft bei jedem Push, dazu läuft die HACS-Prüfung.

## Vorschau und Bildschirmfotos

- **Wozu:** Das Theme in einem echten Home Assistant mit Demodaten ansehen.
- **Aufruf:** In einer Umgebung mit `homeassistant` und `tools/preview/requirements.txt`:
  1. `python tools/preview/run_ha.py .preview --card-mod PFAD/card-mod.js`
  2. `python tools/preview/shoot.py .preview` (legt Demodaten an, speichert nach `docs/images/`)
  3. Für einen gefüllten Verlauf: Home Assistant stoppen, `python tools/preview/seed_history.py .preview`,
     wieder starten und Schritt 2 wiederholen
- **Grenzen:** Nur unter `127.0.0.1:8199` erreichbar. Das Startskript verweigert jede andere Adresse.
  Ein Neustart aus Home Assistant heraus beendet die Instanz. Braucht Google Chrome. Ohne `--card-mod`
  sehen Plus und Vorlagen wie das Grund-Theme aus. card-mod kommt nicht ins Repo.

## Schnellreferenz

| Aufruf | Wirkung |
|---|---|
| Profil > Design, Design-Modus | Theme und Modus für den eigenen Benutzer |
| Einstellungen > Werkzeuge > YAML > Designs | Geänderte Theme-Datei übernehmen |
| `frontend.set_theme` | Standard für alle Benutzer |
| `frontend.reload_themes` | Geänderte Theme-Datei übernehmen |
| `pytest` | Aufbau und Kontraste prüfen |
| `tools/check_privacy.py` | Private Angaben suchen |
| `tools/preview/shoot.py` | Bildschirmfotos erneuern |
