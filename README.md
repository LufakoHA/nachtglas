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
- Optional **Plus** variants with glowing edges and glass

## Installation

Requires Home Assistant **2026.5** or newer, tested with Home Assistant 2026.12.

Your `configuration.yaml` must load themes. If these lines are missing, add them and restart Home Assistant
once:

```yaml
frontend:
  themes: !include_dir_merge_named themes
```

### Marketplace (Home Assistant 2026.11 and newer)

The Marketplace is built in, you no longer need HACS.

1. Open **Settings > Marketplace** and choose **Add from link**.
2. Enter `https://github.com/LufakoHA/nachtglas`. The type must be **Theme**. The first time, Home Assistant
   asks you to connect GitHub.
3. Open **Nachtglas** and choose **Install**. Home Assistant then reloads the themes by itself.
4. If Nachtglas does not show up in your profile, run the action `frontend.reload_themes`.

Shortcut: [Add Nachtglas to my Home Assistant](https://my.home-assistant.io/redirect/hacs_repository/?owner=LufakoHA&repository=nachtglas&category=theme).

### HACS (only Home Assistant 2026.5 to 2026.10)

Open HACS, choose **Custom repositories** in the three-dot menu, add the address above with the type
**Theme** and download **Nachtglas**.

### Manual

1. Copy [`themes/nachtglas.yaml`](https://github.com/LufakoHA/nachtglas/blob/main/themes/nachtglas.yaml) to `config/themes/nachtglas.yaml`.
2. Run the action `frontend.reload_themes`.

If you switch to the Marketplace later, delete this file first. Otherwise the theme exists twice.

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
| `Nachtglas Plus`, `… Plus Mint`, `… Plus Orange`, `… Plus Violet` | as above | optional |

| Mint | Orange | Violet |
|---|---|---|
| ![Mint](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/accent-mint.png) | ![Orange](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/accent-orange.png) | ![Violet](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/accent-violet.png) |

### Plus and card-mod

The Plus variants give every card a subtle glowing edge in the accent colour. This needs no add-on. With
[card-mod](https://github.com/thomasloven/lovelace-card-mod), which you install separately, the media card
also gets a calm surface instead of the colour from the cover, and the edge becomes stronger when you point
at a card. Tested with card-mod 4.2.1. Blur effects can slow down older tablets. Use the normal variants
there.

These cards get the glowing edge:

| Cards | Glowing edge |
|---|---|
| Home Assistant cards and badges | yes |
| [Mushroom](https://github.com/piitaya/lovelace-mushroom), chips included | yes (tested with 5.4.0) |
| [Bubble Card](https://github.com/Clooos/Bubble-Card): button, climate, media | yes (tested with 3.4.3); separators and the pop-up frame are left out on purpose |
| Other cards built on `ha-card` | yes |
| Headings, titles and cards without a frame | no |
| Cards inside `vertical-stack-in-card` | only the stack as a whole |
| Cards with their own edge or shadow (for example through `card_mod`) | no, your setting wins |

**Change the strength:** all values are in one place in the theme file, under "Glow of every card":
`nachtglas-glow-width` (size), `nachtglas-glow-dark` and `-light` (glow), `nachtglas-edge-dark` and `-light`
(edge).

![Plus variant, dark](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/plus-dark.png)

### Snippets (card-mod)

No theme can reach some parts of a tile. With card-mod you can change them per card. This works with every
variant, not only with Plus.

| Snippet | Effect |
|---|---|
| [toggle.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/toggle.yaml) | Active button tinted, edge and icon in the accent colour |
| [modes.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/modes.yaml) | Selected thermostat mode tinted instead of white on a bright colour |
| [alarm.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/alarm.yaml) | Selected alarm mode tinted, icon in the text colour |
| [weather.yaml](https://github.com/LufakoHA/nachtglas/blob/main/docs/card-mod/weather.yaml) | Strong line and bars in the weather tile |

How to add a snippet:

1. Open the snippet from the table and copy all of it.
2. Edit the dashboard (pencil, top right) and choose **Edit** on the card.
3. Select **Show code editor** at the bottom of the window.
4. Paste the snippet below the last line. `card_mod:` must start at the very left.
5. Save. If nothing changes, reload the page.

If the card already has a `card_mod:` entry, do not add a second one. If it contains `style: |` with your own
CSS, move that CSS into an entry `.: |` below `style:` and put the lines of the snippet next to it.

Before (left) and after (right):

| Dark | Light |
|---|---|
| ![Left: theme only, right: with snippet, dark](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/snippets-dark.png) | ![Left: theme only, right: with snippet, light](https://raw.githubusercontent.com/LufakoHA/nachtglas/main/docs/images/snippets-light.png) |

**Why does Plus not do this by itself?** The theme would need keys such as `card-mod-card-yaml`. With
card-mod 4.2.1 and current Home Assistant (tested: 2026.12) they switch off every card-mod style on the page,
including your own. See
[card-mod issue 617](https://github.com/thomasloven/lovelace-card-mod/issues/617).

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
blocks, for example `&blue-dark` and `&blue-light`. An update overwrites your changes, so keep a
renamed copy of the file and of the themes in it.

## Known limits

- **White icon on selected buttons:** Home Assistant fixes this colour. Toggles therefore use a darker tone
  of the accent that keeps the icon readable. Mode buttons of thermostats and alarm panels stay bright in
  dark mode. The snippets `modes.yaml` and `alarm.yaml` change that.
- **Weather tile:** the temperature line has fixed Home Assistant colours, and the precipitation bars are
  fixed at 40 % opacity. The snippet `weather.yaml` changes both.
- **Media cards** take their colour from the cover art. Only Plus with card-mod changes that.
- **Coloured lights** show their real colour instead of the accent.
- **Dialogs on phones** slide in from the bottom. Their fine edge runs only along the top, between the round
  corners.
- **The theme fonts** only appear if they are installed on the device, see [Fonts](#fonts).

## Security

Please report security problems privately, see
[SECURITY.md](https://github.com/LufakoHA/nachtglas/blob/main/SECURITY.md).

## License

[MIT](https://github.com/LufakoHA/nachtglas/blob/main/LICENSE)
