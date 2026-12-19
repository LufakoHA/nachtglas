# Nachtglas

Ein dunkles, ruhiges Theme für [Home Assistant](https://www.home-assistant.io/): tiefe blauschwarze
Flächen, eine Akzentfarbe, feine Leuchtkanten und klare Zustandsfarben. Ein heller Modus ist dabei.

[English version](README.md)

![Dashboard im dunklen Modus](docs/images/home-dark.png)

## Das bekommst du

- Läuft mit reinem Home Assistant, ohne Zusatzpakete
- Dunkler und heller Modus in jeder Variante
- Vier Akzentfarben: Blau (Standard), Mint, Orange, Violett
- Gestaltet Karten, Kopfzeile, Seitenleiste, Schalter, Regler, Dialoge, Verlauf, Diagramme und das
  Energie-Dashboard
- Textfarben nach WCAG AA geprüft (4,5:1), Symbole und Diagrammfarben mit 3:1
- Keine Abrufe aus dem Internet: keine Web-Schriften, keine fremden Bilder
- Auf Wunsch **Plus**-Varianten mit Leuchträndern und Glas-Effekt über card-mod

## Installation

### Über HACS

1. HACS öffnen, dann im Drei-Punkte-Menü **Benutzerdefinierte Repositories** wählen.
2. `https://github.com/LufakoHA/nachtglas` mit dem Typ **Theme** hinzufügen.
3. Nach **Nachtglas** suchen und herunterladen.
4. Prüfen, ob die `configuration.yaml` Themes lädt (siehe unten).

### Von Hand

1. [`themes/nachtglas.yaml`](themes/nachtglas.yaml) nach `config/themes/nachtglas.yaml` kopieren.
2. In der `configuration.yaml` muss stehen:

   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```

3. Wenn du diese Zeilen ergänzen musstest: unter **Einstellungen > Werkzeuge > YAML** auf
   **Konfiguration prüfen** klicken, dann neu starten. Sonst genügt dort **Designs** unter
   „YAML-Konfiguration neu laden“.

## Aktivieren

Öffne dein Benutzerprofil (dein Name unten in der Seitenleiste) und wähle unter **Design** den Eintrag
**Nachtglas**. Darunter stellst du den **Design-Modus** ein: **Auto** folgt deinem Gerät, für **Dunkel**
ist das Theme entworfen.

Als Standard für alle Benutzer führst du einmal diese Aktion aus:

```yaml
action: frontend.set_theme
data:
  name: Nachtglas
  name_dark: Nachtglas
```

## Varianten

| Theme | Akzent | card-mod |
|---|---|---|
| `Nachtglas` | Blau | nicht nötig |
| `Nachtglas Mint` | Mint | nicht nötig |
| `Nachtglas Orange` | Orange | nicht nötig |
| `Nachtglas Violet` | Violett | nicht nötig |
| `Nachtglas Plus`, `… Plus Mint`, `… Plus Orange`, `… Plus Violet` | wie oben | empfohlen |

| Mint | Orange | Violett |
|---|---|---|
| ![Mint](docs/images/accent-mint.png) | ![Orange](docs/images/accent-orange.png) | ![Violett](docs/images/accent-violet.png) |

### Plus und card-mod

Die Plus-Varianten legen einen sanften Schein um jede Karte. Dafür brauchst du
[card-mod](https://github.com/thomasloven/lovelace-card-mod), das du getrennt über HACS installierst.
Ohne card-mod funktionieren die Plus-Varianten trotzdem, nur der Schein fehlt. Unschärfe-Effekte können
ältere Tablets bremsen. Nimm dort die normalen Varianten.

![Plus-Variante](docs/images/plus-dark.png)

## Weitere Bildschirmfotos

| Dunkel | Hell |
|---|---|
| ![Dashboard, dunkel](docs/images/home-dark.png) | ![Dashboard, hell](docs/images/home-light.png) |
| ![Bedienung und Verlauf, dunkel](docs/images/more-dark.png) | ![Bedienung und Verlauf, hell](docs/images/more-light.png) |
| ![Energie, dunkel](docs/images/energy-dark.png) | ![Energie, hell](docs/images/energy-light.png) |
| ![Dialog, dunkel](docs/images/dialog-dark.png) | ![Dialog, hell](docs/images/dialog-light.png) |
| ![Handy, dunkel](docs/images/phone-dark.png) | ![Handy, hell](docs/images/phone-light.png) |

Alle Bilder zeigen die Demodaten, die Home Assistant mitbringt. Für die Plus-Bilder wurden die
Karten-Stile des Themes direkt eingesetzt, ohne card-mod selbst.

## Schriften

Das Theme nutzt Inter, Space Grotesk und JetBrains Mono, **wenn sie auf deinem Gerät installiert
sind**. Sonst erscheint Roboto, das Home Assistant mitbringt. Es wird nichts heruntergeladen.

## Eigene Farben

Alle Farben stehen in einer Datei und werden über YAML-Anker geteilt. Für einen anderen Akzent änderst
du seine zwei Blöcke, zum Beispiel `&blue-dark` und `&blue-light`. Ein HACS-Update überschreibt deine
Änderungen. Arbeite deshalb mit einer umbenannten Kopie der Datei und der Themes darin.

## Bekannte Grenzen

- Home Assistant zeichnet das Symbol eines gewählten Kachel-Knopfs immer weiß. Auf den hellen
  Akzentfarben im dunklen Modus ist der Kontrast gering, und ein Theme kann das nicht ändern.
- Farbige Lampen zeigen ihre echte Farbe statt des Akzents.
- Medienkarten übernehmen ihre Farben vom Cover.

Getestet mit Home Assistant 2026.12.

## Lizenz

[MIT](LICENSE)
