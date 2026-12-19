# Nachtglas

Home-Assistant-Theme zur Veröffentlichung über HACS. Ein einziges Produkt: `themes/nachtglas.yaml`.

## Architektur

- `themes/nachtglas.yaml`: alle acht Varianten, Farben zentral über YAML-Anker.
- `tests/`: Aufbau, WCAG-Kontraste, keine Internet-Abrufe, keine privaten Daten.
- `tools/preview/`: lokale HA-Instanz mit Demodaten und Bildschirmfotos für das README.

## Regeln

- Das Grund-Theme nutzt nur HA-Theme-Variablen. card-mod darf nur in den Plus-Varianten vorkommen.
- HACS verwaltet genau eine Theme-Datei. Keine zweite Datei in `themes/` anlegen.
- Ein Schlüssel darf in eingebundenen Ankern nicht doppelt vorkommen, sonst warnt Home Assistant.
- Keine Abrufe aus dem Internet (Schriften, Bilder).
- Keine privaten Namen, Adressen oder Pfade. Bildschirmfotos nur mit Demodaten.
- Theme-Namen nach der ersten Veröffentlichung nicht mehr ändern, sie stehen in den Nutzerprofilen.
- Nicht pushen und nichts veröffentlichen, bevor Name und Lizenz freigegeben sind.

## Stabilitätskriterien

- `pytest`, `ruff check`, `ruff format --check` und Gitleaks sind grün.
- Text mindestens 4,5:1, Symbole und Diagramme mindestens 3:1.
- Die Vorschau-Instanz lädt das Theme ohne Warnung im Log.
