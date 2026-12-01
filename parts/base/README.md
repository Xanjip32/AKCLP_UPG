# Base

A plinth the printer stands on. Honeycomb skirt walls around the outside, a vented top plate across
the top, and a clear bay inside for the PSU and electronics.

<p align="center">
  <img src="../../docs/images/base_assembly.png" width="520" alt="Base assembly"/>
</p>

<p align="center">
  <img src="../../docs/images/topplate_3parts.png" width="880" alt="Top plate, three parts"/>
</p>

**Status: v0.1, published but never printed.** See the caveat in the root README.

---

## What it fits

Measured from a model of the stock Linear Plus frame:

| | Measured |
|---|---|
| Base rails | 2× 2020 per side, stacked |
| Lower rail | Z −62.60 … −42.60, slot centreline **Z = −52.60** |
| Upper rail | Z −23.00 … −3.00, slot centreline **Z = −13.00** |
| Rail outer face | apothem **124.48 mm** |
| Rail length | **300.00 mm** |
| Towers | 2020, radius 194.6 mm, rotated to face centre |
| Bed | Ø240.00, top face at Z = 0 |

Check the two slot centrelines on your own machine before you print — everything bolts to those.

---

## Geometry

Rounded triangle, **62 mm** skirt plus a **4 mm** top plate.

| | Length | | Radius |
|---|---|---|---|
| Side A | 298.000 mm | Corner 1 (A↔B) | 38.454 mm |
| Side B | 300.065 mm | Corner 2 (B↔C) | 37.670 mm |
| Side C | 301.222 mm | Corner 3 (C↔A) | 38.693 mm |

**The outline is not symmetric.** It is traced from a hand-drawn sketch and the three sides differ by
up to 3.2 mm, the corner radii by 1.0 mm. That is why there are three different side panels and three
different corners rather than one of each. Keep that in mind if you adapt this — a regularised
version would need only two unique parts.

Each side is offset outward by its own amount (0.780 / 1.145 / 0.781 mm) so that all three inner
faces land on apothem **124.78**, i.e. 0.30 mm clear of the rail face.

---

## Parts

| File | Qty | Notes |
|---|---|---|
| `skirt-side-A-half` | 2 | 149.0 mm |
| `skirt-side-B-half` | 2 | 150.0 mm |
| `skirt-side-C-half` | 2 | 150.6 mm |
| `skirt-corner-1/2/3` | 1 each | carries the `//` mark, 1.2 mm recess |
| `topplate-1/2/3-of-3` | 1 each | **needs a bed of Ø232 or larger** |
| `alignment-pin` | 18 | Ø2.4 × 16 mm, print spares |

### Bed size

The skirt parts all fit a Kossel comfortably — largest is 150 × 62 mm lying flat.

The **top plate does not**. Split in three, each piece needs an enclosing radius of 115.8 mm, so a
bed of at least Ø232. The Kossel's Ø230 bed, with its smaller reliable area, is not enough. Print the
top plate on a 256 × 256 machine, or re-split the STEP into seven pieces for a Kossel — four pieces
is worse than three, seven is the first split that fits under R 95.

---

## Hardware

| Qty | Item |
|---|---|
| 24 | M3 T-nut for 2020 |
| 24 | M3 × 10 |
| 6 | M3 × 16 |

No heat-set inserts, no nuts, no glue.

---

## How the pieces join

**Skirt:** butt joints located by two Ø2.4 printed pins each. Every panel bolts to the rails through
its own M3s, so the pins only align — they carry no load. The corners take no fasteners at all; they
are captured by the pins and the two bolted panels either side.

**Top plate:** two connectors per seam.

1. A **dovetail** cut through the plate — narrow at the seam, wider inside, so the pieces cannot pull
   apart in plane. Two per seam.
2. An **8 mm rib** on the underside of both pieces, bolted together with an M3 × 16 running
   horizontally through it: counterbored clearance hole one side, self-tapping Ø2.6 the other.

Vent cells are suppressed in an 11 mm band either side of every seam, so each joint is solid plate
with a continuous rib beneath it.

---

## Printing

PLA, 0.2 mm layers, 0.4 mm nozzle, 3 perimeters, 25 % gyroid. **No supports anywhere.**

| Part | Orientation |
|---|---|
| Skirt sides | flat on the back, honeycomb face up |
| Skirt corners | upright, **8 mm brim** |
| Top plate | top face down, lip and ribs pointing up |
| Pins | upright, brim |

The corners are the one print to watch: 62 mm tall on about 113 mm² of bed contact. The brim is not
optional.

Roughly **163 g** for the skirt and **370 g** for the top plate at these settings.

---

## Assembly

1. Lay the nine skirt parts out in ring order and push two pins into each joint:
   `A → A → corner 1 → B → B → corner 2 → C → C → corner 3`
2. Drop all 24 T-nuts into the side slots of the two base rails, hang the six panels on them
   finger-tight, then tighten from the middle outward.
3. Mount the PSU and electronics while the top is still open.
4. Lay the three top plate pieces in. The lip underneath drops inside the skirt and locates them.
   Engage the dovetails, then bolt the ribs together.
5. Stand the printer on top.

---

## What it does not do yet

- **No mid shelf and no bottom floor.** The bay is a 361.9 mm triangle, 59.6 mm tall, completely
  clear. Splitting it for a PSU below and electronics above needs the PSU's real dimensions.
- **The `//` marks are a recess only** — not colour-swapped in any supplied G-code.
- **No cable management.** Cables pass through the top plate's honeycomb.
