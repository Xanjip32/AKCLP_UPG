<h1 align="center">AKCLP-UPG</h1>
<p align="center"><b>Upgrades for the Anycubic Kossel Linear Plus</b></p>

<p align="center">
  <img src="docs/images/topplate_3parts.png" width="880" alt="Base top plate, three parts"/>
</p>

<p align="center">
  <img alt="status" src="https://img.shields.io/badge/status-base%20v0.1%20untested-orange"/>
  <img alt="printer" src="https://img.shields.io/badge/printer-Kossel%20Linear%20Plus-lightgrey"/>
  <img alt="controller" src="https://img.shields.io/badge/controller-SKR%20Pico%20%2B%20Klipper-blue"/>
  <img alt="license" src="https://img.shields.io/badge/license-GPL--3.0-green"/>
</p>

---

## The machine

<p align="center">
  <img src="docs/images/printer.png" width="420" alt="The printer this repository is for"/>
</p>

A stock Anycubic Kossel Linear Plus frame, now running a BTT SKR Pico with a Raspberry Pi 3B on
Klipper, and a 12 V heated bed fed through an external MOSFET from its own supply. Printed upgrades
replace the stock parts one module at a time. See [`parts/electronics`](parts/electronics) for how
it is wired.

---

## What this is

A set of printed upgrades for the stock **Anycubic Kossel Linear Plus**. Each module is
self-contained: print it, bolt it on, keep the rest of the machine as it is.

Every part is dimensioned from the printer's own frame — the 2020 rails, their slot centrelines and
the Ø240 bed — not from guesswork. The measurements each part relies on are listed in its own README
so you can check them against your machine before printing.

Parts are published as **STL** (ready to slice) and **STEP** (real BRep solids, editable in any CAD).
Both are exported from the same source model, so they cannot drift apart.

> **Nothing here has been printed yet.** The geometry is validated in CAD — watertight solids,
> interference-checked against a model of the frame, sliced without warnings — but no part has been
> made or test-fitted on a real machine. Treat v0.x as a design you are helping to prove out.

---

## Modules

| Module | What it is | Status |
|---|---|---|
| [`base`](parts/base) | Plinth the printer stands on: skirt walls + vented top plate, PSU and electronics inside | **v0.1** — published, unprinted |
| `effector` | Toolhead for a V6-class hotend | planned |
| `pillars` | Tower covers | planned |
| [`electronics`](parts/electronics) | What the machine runs on: SKR Pico + Pi 3B over USB, external MOSFET bed. Docs and links, no parts yet | **v0.1** — documentation |

New modules land one at a time, each with its own README, parts list and measurements.

---

## Repository layout

```
parts/<module>/
    README.md        what it is, what it fits, hardware, assembly
    stl/             ready to slice
    step/            editable CAD
docs/images/         renders and reference photos
```

---

## Printing

Unless a module says otherwise: **PLA, 0.2 mm layers, 0.4 mm nozzle, 3 perimeters, 25 % infill.**
No part in this repository needs support material. Orientation is baked into every STL — slice as
loaded, don't rotate.

---

## License and credits

Released under **GPL-3.0** (see [LICENSE](LICENSE)).

All geometry here is original work for this project. Earlier versions of this repository carried
parts derived from [Doron Velta](https://github.com/rogerlz/Doron-Velta) by rogerlz; those have been
removed and nothing in the current tree is derived from them.
