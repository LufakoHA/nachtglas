# Nachtglas

Ein dunkles, ruhiges Theme für [Home Assistant](https://www.home-assistant.io/): tiefe blauschwarze
Flächen, eine Akzentfarbe, feine Leuchtkanten und klare Zustandsfarben. Ein heller Modus ist dabei.

[English version](https://github.com/LufakoHA/nachtglas/blob/main/README.md)

![Dashboard im dunklen Modus](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/home-dark.png)

## Das bekommst du

- Läuft mit reinem Home Assistant, ohne Zusatzpakete
- Dunkler und heller Modus in jeder Variante
- Vier Akzentfarben: Blau (Standard), Mint, Orange, Violett
- Gestaltet Karten, Kopfzeile, Seitenleiste, Schalter, Regler, Dialoge, Verlauf, Diagramme und das
  Energie-Dashboard
- Textfarben nach WCAG AA geprüft (4,5:1), Symbole und Diagrammfarben mit 3:1
- Keine Abrufe aus dem Internet: keine Web-Schriften, keine fremden Bilder
- Auf Wunsch **Plus**-Varianten mit Leuchträndern und Glas-Effekt

## Installation

Benötigt Home Assistant **2026.5** oder neuer, getestet mit Home Assistant 2026.12.

Die `configuration.yaml` muss Themes laden. Fehlen diese Zeilen, ergänze sie und starte Home Assistant
einmal neu:

```yaml
frontend:
  themes: !include_dir_merge_named themes
```

### Über den Marketplace (ab Home Assistant 2026.11)

Der Marketplace ist fest eingebaut, HACS brauchst du nicht mehr.

1. **Einstellungen > Marketplace** öffnen und **Über Link hinzufügen** wählen.
2. `https://github.com/LufakoHA/nachtglas` eintragen. Als Typ muss **Design** stehen. Beim ersten Mal fragt
   Home Assistant nach einer Verbindung zu GitHub.
3. **Nachtglas** öffnen und **Installieren** wählen. Home Assistant lädt die Designs danach selbst neu.
4. Taucht Nachtglas im Profil nicht auf: unter **Einstellungen > Werkzeuge > YAML** die **Designs** neu laden.

Schneller geht es mit diesem Link: [Nachtglas in meinem Home Assistant hinzufügen](https://my.home-assistant.io/redirect/hacs_repository/?owner=LufakoHA&repository=nachtglas&category=theme).

### Mit HACS (nur Home Assistant 2026.5 bis 2026.10)

HACS öffnen, im Drei-Punkte-Menü **Benutzerdefinierte Repositories** wählen, die Adresse von oben mit dem
Typ **Theme** hinzufügen und **Nachtglas** herunterladen.

### Von Hand

1. [`themes/nachtglas.yaml`](https://github.com/LufakoHA/nachtglas/blob/main/themes/nachtglas.yaml) nach `config/themes/nachtglas.yaml` kopieren.
2. Unter **Einstellungen > Werkzeuge > YAML** auf **Konfiguration prüfen** klicken, dann dort die
   **Designs** neu laden.

Wechselst du später zum Marketplace, lösche zuerst diese Datei. Sonst ist das Theme doppelt vorhanden.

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
| `Nachtglas Plus`, `… Plus Mint`, `… Plus Orange`, `… Plus Violet` | wie oben | optional |

| Mint | Orange | Violett |
|---|---|---|
| ![Mint](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/accent-mint.png) | ![Orange](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/accent-orange.png) | ![Violett](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/accent-violet.png) |

### Plus und card-mod

Die Plus-Varianten geben jeder Karte einen dezent leuchtenden Rand in der Akzentfarbe. Das geht ohne
Zusatzpaket. Mit [card-mod](https://github.com/thomasloven/lovelace-card-mod), das du getrennt
installierst, bekommt die Medienkarte zusätzlich eine ruhige Fläche statt der Farbe aus dem Cover, und der
Rand wird kräftiger, wenn du mit der Maus auf eine Karte zeigst. Geprüft mit card-mod 4.2.1.
Unschärfe-Effekte können ältere Tablets bremsen. Nimm dort die normalen Varianten.

Den Leuchtrand bekommen:

| Karten | Leuchtrand |
|---|---|
| Karten von Home Assistant und Plaketten (Badges) | ja |
| [Mushroom](https://github.com/piitaya/lovelace-mushroom), auch die Chips | ja (geprüft mit 5.4.0) |
| [Bubble Card](https://github.com/Clooos/Bubble-Card): Knopf, Klima, Medien | ja (geprüft mit 3.4.3); Trenner und Pop-up-Rahmen bewusst nicht |
| Andere Karten, die auf `ha-card` aufbauen | ja |
| Überschriften, Titel und Karten ohne Rahmen | nein |
| Karten in `vertical-stack-in-card` | nur der Stapel als Ganzes |
| Karten mit eigenem Rand oder Schatten (z. B. über `card_mod`) | nein, deine Einstellung hat Vorrang |

**Stärke ändern:** Alle Werte stehen in der Theme-Datei an einer Stelle, unter „Glow of every card“:
`nachtglas-glow-width` (Weite), `nachtglas-glow-dark` und `-light` (Schein), `nachtglas-edge-dark` und
`-light` (Rand).

![Plus-Variante, dunkel](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/plus-dark.png)

### Vorlagen (card-mod)

Manche Teile einer Kachel erreicht kein Theme. Mit card-mod kannst du sie je Karte anpassen. Das geht mit
allen Varianten, nicht nur mit Plus.

| Vorlage | Wirkung |
|---|---|
| [toggle.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/toggle.yaml) | Eingeschalteter Knopf getönt, Rand und Symbol in der Akzentfarbe |
| [modes.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/modes.yaml) | Gewählter Thermostat-Modus getönt statt weiß auf hell |
| [alarm.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/alarm.yaml) | Gewählter Modus der Alarmanlage getönt, Symbol in der Textfarbe |
| [weather.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/weather.yaml) | Kräftige Linie und Balken in der Wetter-Kachel |

So fügst du eine Vorlage ein:

1. Die Vorlage über die Tabelle öffnen und den ganzen Inhalt kopieren.
2. Das Dashboard bearbeiten (Stift oben rechts) und bei der Karte auf **Bearbeiten** klicken.
3. Unten im Fenster **Code-Editor anzeigen** wählen.
4. Den Inhalt unter der letzten Zeile anfügen. `card_mod:` muss ganz links stehen.
5. Speichern. Wirkt die Vorlage nicht sofort, die Seite neu laden.

Hat die Karte schon einen Eintrag `card_mod:`, darf kein zweiter dazu. Steht dort `style: |` mit eigenem CSS,
rückst du dieses CSS unter `style:` in einen Eintrag `.: |` ein und setzt die Zeilen der Vorlage daneben.

Vorher (links) und nachher (rechts):

| Dunkel | Hell |
|---|---|
| ![Links nur das Theme, rechts mit Vorlage, dunkel](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/snippets-dark.png) | ![Links nur das Theme, rechts mit Vorlage, hell](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/snippets-light.png) |

**Warum macht Plus das nicht von selbst?** Das Theme bräuchte dafür Schlüssel wie `card-mod-card-yaml`.
Mit card-mod 4.2.1 und aktuellem Home Assistant (getestet: 2026.12) schalten sie alle card-mod-Stile der
Seite ab, auch deine eigenen. Siehe
[card-mod-Issue 617](https://github.com/thomasloven/lovelace-card-mod/issues/617).

## Weitere Bildschirmfotos

| Dunkel | Hell |
|---|---|
| ![Dashboard, dunkel](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/home-dark.png) | ![Dashboard, hell](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/home-light.png) |
| ![Bedienung und Verlauf, dunkel](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/more-dark.png) | ![Bedienung und Verlauf, hell](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/more-light.png) |
| ![Energie, dunkel](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/energy-dark.png) | ![Energie, hell](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/energy-light.png) |
| ![Dialog, dunkel](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/dialog-dark.png) | ![Dialog, hell](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/dialog-light.png) |
| ![Handy, dunkel](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/phone-dark.png) | ![Handy, hell](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/phone-light.png) |

Alle Bilder zeigen die Demodaten, die Home Assistant mitbringt.

## Schriften

Das Theme nutzt [Inter](https://rsms.me/inter/), [Space Grotesk](https://fonts.google.com/specimen/Space+Grotesk) und [JetBrains Mono](https://www.jetbrains.com/lp/mono/),
**wenn sie auf deinem Gerät installiert sind**. Sonst erscheint Roboto, das Home Assistant mitbringt.
Es wird nichts heruntergeladen.

## Eigene Farben

Alle Farben stehen in einer Datei und werden über YAML-Anker geteilt. Für einen anderen Akzent änderst
du seine zwei Blöcke, zum Beispiel `&blue-dark` und `&blue-light`. Ein Update überschreibt deine
Änderungen. Arbeite deshalb mit einer umbenannten Kopie der Datei und der Themes darin.

## Bekannte Grenzen

- **Weißes Symbol auf gewählten Knöpfen:** Home Assistant gibt es fest vor. Umschalter nutzen deshalb
  einen dunkleren Ton des Akzents, auf dem es lesbar bleibt. Modus-Knöpfe von Thermostat und Alarmanlage
  bleiben im dunklen Modus hell. Abhilfe: die Vorlagen `modes.yaml` und `alarm.yaml`.
- **Wetter-Kachel:** Die Temperaturlinie hat feste Farben von Home Assistant, die Niederschlagsbalken
  sind fest auf 40 % Deckkraft gestellt. Abhilfe: die Vorlage `weather.yaml`.
- **Medienkarten** übernehmen ihre Farbe aus dem Cover. Nur Plus mit card-mod ändert das.
- **Farbige Lampen** zeigen ihre echte Farbe statt des Akzents.
- **Dialoge am Handy** gleiten von unten herein. Der feine Rand läuft dort nur oben zwischen den runden Ecken.
- **Die Hausschriften** erscheinen nur, wenn sie auf dem Gerät installiert sind, siehe [Schriften](#schriften).

## Sicherheit

Sicherheitsprobleme bitte privat melden, siehe
[SECURITY.md](https://github.com/LufakoHA/nachtglas/blob/main/SECURITY.md).

## Lizenz

[MIT](https://github.com/LufakoHA/nachtglas/blob/main/LICENSE)
