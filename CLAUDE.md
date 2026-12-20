# Nachtglas

Home-Assistant-Theme zur Veröffentlichung über den Marketplace von Home Assistant (früher HACS). Ein einziges Produkt: `themes/nachtglas.yaml`.

## Architektur

- `themes/nachtglas.yaml`: alle acht Varianten, Farben zentral über YAML-Anker.
- `tests/`: Aufbau, WCAG-Kontraste, keine Internet-Abrufe, keine privaten Daten.
- `tools/preview/`: lokale HA-Instanz mit Demodaten und Bildschirmfotos für das README.

## Regeln

- Das Grund-Theme nutzt nur HA-Theme-Variablen. card-mod darf nur in den Plus-Varianten vorkommen.
- Der Marketplace verwaltet genau eine Theme-Datei. Keine zweite Datei in `themes/` anlegen.
- Ein Schlüssel darf in eingebundenen Ankern nicht doppelt vorkommen, sonst warnt Home Assistant.
- Keine Abrufe aus dem Internet (Schriften, Bilder).
- Keine privaten Namen, Adressen oder Pfade. Bildschirmfotos nur mit Demodaten.
- Theme-Namen nach der ersten Veröffentlichung nicht mehr ändern, sie stehen in den Nutzerprofilen.
- Nicht pushen und nichts veröffentlichen, bevor die Veröffentlichung ausdrücklich freigegeben ist.
- Keine `card-mod-…-yaml`-Schlüssel im Theme, siehe `docs/adr/0003-knoepfe-und-card-mod.md`.
- card-mod nur in der lokalen Testinstanz verwenden, nie ins Repo legen.
- Testseiten im echten Home Assistant baut Claude Code zu jeder Testrunde selbst, nur im Dashboard
  „Nachtglas Test“ (`nachtglas-test`). Andere Dashboards nur lesen und Karten daraus kopieren. Nie Entitäten
  schalten, nie Automationen, Helfer, Benutzerprofile, Theme-Dateien oder andere Konfiguration ändern.
  Gelöscht werden nur eigene Testseiten. Das Theme spielt der Nutzer selbst ein.
- Inhalte der Testseiten (Entitäten, Orte, Namen) kommen nie ins Repo.
- Farben sind fest und eigenständig, siehe `docs/adr/0002-feste-eigene-farben.md`.

## Stabilitätskriterien

- `pytest`, `ruff check`, `ruff format --check`, `tools/check_privacy.py` und Gitleaks sind grün.
- Text mindestens 4,5:1, Symbole und Diagramme mindestens 3:1.
- Die Vorschau-Instanz lädt das Theme ohne Warnung im Log.
