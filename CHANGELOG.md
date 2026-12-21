# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions follow
[Semantic Versioning](https://semver.org/): major = theme renamed or removed, minor = new variant or
visible redesign, patch = colour or contrast fix.

## [1.0.1] - 2026-12-21

Maintenance: project rules, no changes to the theme.

## [1.0.0] - 2026-12-20

First release. Requires Home Assistant 2026.5, tested with Home Assistant 2026.12.

### Added

- Theme **Nachtglas** with dark and light mode and the accents blue (default), mint, orange and violet.
- **Plus** variants with a subtle glowing edge and glass effect, also for Mushroom and Bubble Card. The
  strength is adjustable in one place. card-mod is optional and adds a calm media card.
- Every accent has its own OK, warning and error colours, so they never look like the accent.
- Toggles use a darker accent tone, so that the white icon stays readable.
- Dialogs have a fine edge, on phones along the top.
- Card snippets for card-mod: tinted toggle button, thermostat and alarm modes, weather tile.
- Installation through the built-in Marketplace of Home Assistant.
- Automated checks: file structure, WCAG AA contrast, no external requests, no private data.
