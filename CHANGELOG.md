# Changelog

All notable changes to this project are recorded here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- `parts/electronics` — documentation of the controller, host and bed wiring, with links to the
  upstream Klipper, SKR Pico and Mainsail resources. `cfg/` is deliberately empty until a verified
  `printer.cfg` exists.

### Planned
- `electronics` — mid shelf and vented bottom floor for the base bay (needs PSU dimensions)
- `effector` — toolhead for a V6-class hotend
- `pillars` — tower covers

## [0.1.0] — 2026-12-02

Fresh start. The repository was reset: the previous Doron Velta styling project and all of its
files were removed, and the scope is now plain upgrades for the Anycubic Kossel Linear Plus.

### Added
- `parts/base` — plinth the printer stands on: six honeycomb skirt panels, three corners, a
  three-piece vented top plate and alignment pins. STL and STEP, both exported from one source model.
- Frame measurements the base depends on, documented in `parts/base/README.md`.

### Removed
- All parts derived from [Doron Velta](https://github.com/rogerlz/Doron-Velta). Nothing in the
  current tree is derived from that project.
- The `upgrade/`, `STEP/`, `STLs/` and `images/` trees from the previous layout (154 MB).

### Known limitations
- No part has been printed or test-fitted.
- The base outline is not symmetric, so there are three distinct side panels and three distinct
  corners instead of one of each.
- The three-piece top plate needs a bed of Ø232 or larger and will not print on the Kossel itself.
