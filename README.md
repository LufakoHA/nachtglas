# Nachtglas

A dark, calm theme for [Home Assistant](https://www.home-assistant.io/): deep blue-black surfaces, one
accent colour, fine luminous edges and clear status colours. Light mode included.

[Deutsche Anleitung](README.de.md)

![Dashboard in dark mode](docs/images/home-dark.png)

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

1. Copy [`themes/nachtglas.yaml`](themes/nachtglas.yaml) to `config/themes/nachtglas.yaml`.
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
| ![Mint](docs/images/accent-mint.png) | ![Orange](docs/images/accent-orange.png) | ![Violet](docs/images/accent-violet.png) |

### Plus and card-mod

The Plus variants add a soft glow around every card. This part needs
[card-mod](https://github.com/thomasloven/lovelace-card-mod), which you install separately through HACS.
Without card-mod the Plus variants still work; only the glow is missing. Blur effects can slow down
older tablets. Use the normal variants there.

![Plus variant](docs/images/plus-dark.png)

## More screenshots

| Dark | Light |
|---|---|
| ![Dashboard, dark](docs/images/home-dark.png) | ![Dashboard, light](docs/images/home-light.png) |
| ![Controls and history, dark](docs/images/more-dark.png) | ![Controls and history, light](docs/images/more-light.png) |
| ![Energy, dark](docs/images/energy-dark.png) | ![Energy, light](docs/images/energy-light.png) |
| ![Dialog, dark](docs/images/dialog-dark.png) | ![Dialog, light](docs/images/dialog-light.png) |
| ![Phone, dark](docs/images/phone-dark.png) | ![Phone, light](docs/images/phone-light.png) |

All screenshots show the demo data that ships with Home Assistant. The glow in the Plus screenshots was
rendered by applying the theme's card styles directly, without card-mod itself.

## Fonts

The theme uses Inter, Space Grotesk and JetBrains Mono **if they are installed on your device**.
Otherwise it falls back to Roboto, which ships with Home Assistant. Nothing is downloaded.

## Custom colours

All colours live in one file and are shared through YAML anchors. To change an accent, edit its two
blocks, for example `&blue-dark` and `&blue-light`. A HACS update overwrites your changes, so keep a
renamed copy of the file and of the themes in it.

## Known limits

- Home Assistant draws the icon of a selected tile button in white. On the bright accents in dark mode
  its contrast is low, and a theme cannot change it.
- Lights with a colour show their real colour instead of the accent.
- Media cards take their colours from the cover art.

Tested with Home Assistant 2026.12.

## License

[MIT](LICENSE)
