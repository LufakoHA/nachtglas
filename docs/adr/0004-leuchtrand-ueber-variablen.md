# ADR 0004: Leuchtrand über Variablen statt card-mod

Status: angenommen (20.12.2026)

## Anlass

Der Leuchtrand der Plus-Varianten war zu kräftig und fehlte an den Pillen der Bubble Card und den Chips von
Mushroom. Er kam aus card-mod, und card-mod erreicht nur `ha-card`. Bubble Card und die Chips zeichnen ihre
Fläche selbst, lesen dafür aber Theme-Variablen.

## Entscheidung

- Rand und Schein kommen aus `ha-card-border-color` und `ha-card-box-shadow`, für Bubble Card zusätzlich aus
  `bubble-box-shadow`. card-mod bleibt optional für Medienkarte und Maus-Effekt.
- Ein Schein ohne inneren Glanz: 10 px, dunkel 22 %, hell 14 %. Rand: dunkel 65 %, hell 72 %. 65 % ergäben
  hell nur 2,7:1, verlangt sind 3:1.
- Alle Werte stehen an einer Stelle im Block `&plus`.

## Folgen

- Alle Kartentypen haben dieselbe Stärke, unabhängig von der Größe, und Plus wirkt auch ohne card-mod.
- Karten mit eigenem Rand oder Schatten behalten ihn.
