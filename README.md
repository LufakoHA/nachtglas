# Nachtglas

A dark, calm theme for [Home Assistant](https://www.home-assistant.io/): deep blue-black surfaces, one
accent colour, fine luminous edges and clear status colours. Light mode included.

[Deutsche Anleitung](https://github.com/LufakoHA/nachtglas/blob/main/README.de.md)

![Dashboard in dark mode](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/home-dark.png)

## Features

- Works with plain Home Assistant, no add-ons required
- Dark and light mode in every variant
- Four accents: blue (default), mint, orange, violet
- Covers cards, header, sidebar, switches, sliders, dialogs, history, charts and the energy dashboard
- Text colours checked against WCAG AA (4.5:1), icons and chart colours against 3:1
- No requests to the internet: no web fonts, no remote images
- Optional **Plus** variants with glowing edges and glass, using card-mod

## Installation

### HACS

1. Open HACS, then the three-dot menu > **Custom repositories**.
2. Add `https://github.com/LufakoHA/nachtglas` with the type **Theme**.
3. Search for **Nachtglas** and download it.
4. Make sure your `configuration.yaml` loads themes (see below).

### Manual

1. Copy [`themes/nachtglas.yaml`](https://github.com/LufakoHA/nachtglas/blob/main/themes/nachtglas.yaml) to `config/themes/nachtglas.yaml`.
2. Make sure your `configuration.yaml` contains:

   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```

3. If you had to add these lines, check the configuration and restart Home Assistant. Otherwise run the
   action `frontend.reload_themes`.

## Activate

Open your user profile (your name at the bottom of the sidebar) and choose **Nachtglas** under
**Theme**. There you also pick the mode: **Auto** follows your device, **Dark** is the look this theme
was designed for.

To set it as the default for everyone, run this action once:

```yaml
action: frontend.set_theme
data:
  name: Nachtglas
  name_dark: Nachtglas
```

## Variants

| Theme | Accent | card-mod |
|---|---|---|
| `Nachtglas` | Blue | not needed |
| `Nachtglas Mint` | Mint | not needed |
| `Nachtglas Orange` | Orange | not needed |
| `Nachtglas Violet` | Violet | not needed |
| `Nachtglas Plus`, `… Plus Mint`, `… Plus Orange`, `… Plus Violet` | as above | recommended |

| Mint | Orange | Violet |
|---|---|---|
| ![Mint](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/accent-mint.png) | ![Orange](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/accent-orange.png) | ![Violet](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/accent-violet.png) |

### Plus and card-mod

The Plus variants give every card a glowing edge in the accent colour, and the media card a calm surface
instead of the colour from the cover. This needs
[card-mod](https://github.com/thomasloven/lovelace-card-mod), which you install separately through HACS.
Tested with card-mod 4.2.1. Without card-mod the Plus variants still work; only these two effects are
missing. Blur effects can slow down older tablets. Use the normal variants there.

![Plus variant, dark](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/plus-dark.png)

### Snippets for single cards

No theme can reach some parts of a tile. With card-mod you can change them per card: edit the card,
choose **Show code editor** and add the content of the snippet at the end.

| Snippet | Effect |
|---|---|
| [toggle.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/toggle.yaml) | Active button tinted, edge and icon in the accent colour |
| [modes.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/modes.yaml) | Selected thermostat mode tinted instead of white on a bright colour |
| [weather.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/weather.yaml) | Strong line and bars in the weather tile |

![Left: theme only, right: with snippet](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/snippets-light.png)

## More screenshots

| Dark | Light |
|---|---|
| ![Dashboard, dark](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/home-dark.png) | ![Dashboard, light](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/home-light.png) |
| ![Controls and history, dark](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/more-dark.png) | ![Controls and history, light](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/more-light.png) |
| ![Energy, dark](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/energy-dark.png) | ![Energy, light](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/energy-light.png) |
| ![Dialog, dark](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/dialog-dark.png) | ![Dialog, light](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/dialog-light.png) |
| ![Phone, dark](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/phone-dark.png) | ![Phone, light](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/phone-light.png) |

All screenshots show the demo data that ships with Home Assistant.

## Fonts

The theme uses [Inter](https://rsms.me/inter/), [Space Grotesk](https://fonts.google.com/specimen/Space+Grotesk) and [JetBrains Mono](https://www.jetbrains.com/lp/mono/)
**if they are installed on your device**. Otherwise it falls back to Roboto, which ships with Home
Assistant. Nothing is downloaded.

## Custom colours

All colours live in one file and are shared through YAML anchors. To change an accent, edit its two
blocks, for example `&blue-dark` and `&blue-light`. A HACS update overwrites your changes, so keep a
renamed copy of the file and of the themes in it.

## Known limits

- **White icon on selected buttons:** Home Assistant fixes this colour. Toggles therefore use a darker tone
  of the accent that keeps the icon readable. Mode buttons of thermostats and alarm panels stay bright in
  dark mode. For thermostats, use the snippet `modes.yaml`.
- **Weather tile:** the temperature line has fixed Home Assistant colours, and the precipitation bars are
  fixed at 40 % opacity. The snippet `weather.yaml` changes both.
- **Media cards** take their colour from the cover art. Only Plus with card-mod changes that.
- **Coloured lights** show their real colour instead of the accent.
- **Dialogs on phones** slide in from the bottom and have no edge.

## License

[MIT](https://github.com/LufakoHA/nachtglas/blob/main/LICENSE)
