# ADR 0003: Dunklere Umschalter, card-mod nur mit einfachem CSS

Status: angenommen (20.12.2026)

## Ausgangslage

Home Assistant zeichnet auf gewählten Kachel-Knöpfen ein fest weißes Symbol. Gewünscht war eine getönte
Fläche mit Rand und Symbol im Akzent. Der Knopf liegt in einem abgeschotteten Teil der Karte, den weder
Theme-Variablen noch einfaches card-mod-CSS erreichen.

card-mod kann solche Teile über `card-mod-card-yaml` erreichen. Mit card-mod 4.2.1 und Home Assistant
2026.12 hat ein solcher Schlüssel in der Testinstanz aber alle card-mod-Stile der Seite stillgelegt, auch
fremde (card-mod-Issue 617).

## Entscheidung

Am 20.12.2026 bestätigt: Variante B (dunklerer Ton) überall, Variante C (getönte Fläche) nur als Vorlage je
Karte.

- Alle Varianten, auch Plus: Umschalter nutzen `nachtglas-button`, einen dunkleren Akzentton. Das weiße
  Symbol hat darauf mindestens 4,5:1, der Ton selbst mindestens 3:1 auf der Karte.
- Plus nutzt nur `card-mod-card` mit einfachem CSS. Ein Test verbietet `…-yaml`-Schlüssel.
- Die getönte Fläche gibt es als Vorlage je Karte in `docs/card-mod/`. Dort funktioniert der Zugriff.
- Die Vorlage für die Alarmanlage setzt nur Variablen eine Ebene über den Knöpfen. Home Assistant erzeugt
  die Knöpfe nach dem Scharfschalten neu, ein Stil direkt darin ginge verloren.

## Folgen

- Symbole eingeschalteter Schalter und Lampen sind im dunklen Modus etwas gedeckter als der Akzent.
- Behebt card-mod den Fehler, kann die getönte Fläche in Plus einziehen.
