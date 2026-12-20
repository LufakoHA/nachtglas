# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions follow
[Semantic Versioning](https://semver.org/): major = theme renamed or removed, minor = new variant or
visible redesign, patch = colour or contrast fix.

## [Unreleased]

### Added

- Theme **Nachtglas** with dark and light mode and the accents blue (default), mint, orange and violet.
- **Plus** variants with glowing edges and glass effect, also for Mushroom and Bubble Card. card-mod is
  optional and adds a calm media card.
- Automated checks: file structure, WCAG AA contrast, no external requests.
- Card snippets for card-mod: tinted toggle button, thermostat and alarm modes, weather tile.
- Installation through the built-in Marketplace; requires Home Assistant 2026.5.
- Privacy check for files, image metadata and commit messages.

### Changed

- Light mode: cooler background, pure white cards, clearly visible edges, darker secondary text.
- Every accent has its own OK, warning and error colours, so they never look like the accent.
- The first chart line uses the accent colour.
- Toggles use a darker accent tone, so that the white icon stays readable.
- Dialogs have a fine edge, on phones along the top.
- Plus: subtle glowing edge of the same strength on every card, adjustable in one place.
