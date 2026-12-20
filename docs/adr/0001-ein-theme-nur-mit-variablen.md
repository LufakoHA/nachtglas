# ADR 0001: Eine Theme-Datei, nur HA-Variablen, card-mod optional

Status: angenommen (19.12.2026)

## Entscheidung

- Alle Varianten stehen in einer YAML-Datei. HACS verwaltet nur eine Theme-Datei je Repository, und
  YAML-Anker gelten nur innerhalb einer Datei.
- Jede Variante enthält `modes` für dunkel und hell. Home Assistant bietet dann im Profil die Wahl
  zwischen Automatik, dunkel und hell, statt die Themenliste zu verdoppeln.
- Akzentabhängige Werte verweisen auf `var(--primary-color)`. Ein neuer Akzent braucht nur zwei Blöcke.
- Leuchtränder liegen in eigenen Plus-Varianten (seit [ADR 0004](0004-leuchtrand-ueber-variablen.md) ohne card-mod).
- Die Vorschau nutzt das echte HA-Frontend mit Demodaten, keine nachgebaute Seite.

## Folgen

- Überschreibt ein Schlüssel einen eingebundenen Anker, warnt Home Assistant. Unterschiede stehen
  deshalb in eigenen kleinen Blöcken (`&solid-dark`, `&glass-dark`).
- Neue HA-Versionen können Variablen umbenennen. Nach großen Updates die Vorschau neu erstellen.
