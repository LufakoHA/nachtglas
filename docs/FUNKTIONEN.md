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
- **Grenzen:** Weiße Symbole auf gewählten Kachel-Knöpfen, Lampenfarben und Medien-Cover gibt Home
  Assistant vor.
- **Fehlerbilder:** Das Theme fehlt in der Liste: `frontend: themes:` in der `configuration.yaml`
  prüfen, danach neu starten. Alte Farben bleiben stehen: Seite neu laden, in der App den
  Frontend-Cache leeren.

## Plus-Varianten

- **Wozu:** Leuchtränder um Karten, etwas durchscheinende Flächen.
- **Aufruf:** Design „Nachtglas Plus …“ wählen, card-mod über HACS installieren.
- **Einstellungen:** Block `&plus` in der Theme-Datei, Stärke über die Werte hinter `rgba(…)`.
- **Grenzen:** Ohne card-mod fehlt nur der Schein. Karten ohne `ha-card` bleiben unverändert.
- **Fehlerbilder:** Kein Schein: prüfen, ob card-mod geladen ist, dann die Seite neu laden.

## Prüfungen

- **Aufruf:** `pip install -r requirements-dev.txt`, dann `pytest` und `ruff check .`
- **Ergebnis:** Alle Tests grün. Ein zu schwacher Kontrast nennt Farbe, Fläche und Wert.
- **Automatisch:** GitHub Actions prüft bei jedem Push, dazu läuft die HACS-Prüfung.

## Vorschau und Bildschirmfotos

- **Wozu:** Das Theme in einem echten Home Assistant mit Demodaten ansehen.
- **Aufruf:** In einer Umgebung mit `homeassistant` und `tools/preview/requirements.txt`:
  1. `python tools/preview/run_ha.py .preview`
  2. `python tools/preview/shoot.py .preview` (legt Demodaten an, speichert nach `docs/images/`)
  3. Für einen gefüllten Verlauf: Home Assistant stoppen, `python tools/preview/seed_history.py .preview`,
     wieder starten und Schritt 2 wiederholen
- **Grenzen:** Nur unter `127.0.0.1:8199` erreichbar, keine Geräteerkennung. Braucht Google Chrome.
  Das Leuchten der Plus-Varianten wird nachgestellt, card-mod selbst läuft nicht mit.

## Schnellreferenz

| Aufruf | Wirkung |
|---|---|
| Profil > Design, Design-Modus | Theme und Modus für den eigenen Benutzer |
| Einstellungen > Werkzeuge > YAML > Designs | Geänderte Theme-Datei übernehmen |
| `frontend.set_theme` | Standard für alle Benutzer |
| `frontend.reload_themes` | Geänderte Theme-Datei übernehmen |
| `pytest` | Aufbau und Kontraste prüfen |
| `tools/preview/shoot.py` | Bildschirmfotos erneuern |
