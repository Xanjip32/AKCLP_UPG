# DV_AKLP upgrade — corner covers, tower covers, top V1/V2, PSU/inlet, V6 probe

New parts for your Anycubic Kossel Linear Plus, designed around the Thingiverse 2965780 frame model,
your printed DV bottom skirts, the golf-ball feet (thing 2767711 v2) and the SKR/MOSFET holder (thing 3607356).
Original repo files are untouched; everything new is in this folder.

> **Status: prototype.** All geometry is checked in CAD against the frame model and your part files,
> but several frame dimensions are **provisional** (see *Measure list*). Print `clip_coupon` and one
> `corner_cover` first and test-fit before printing the rest.

![V1](img/assembly_V1.png)
![V2](img/assembly_V2.png)

## Folder

| Folder | Content |
|---|---|
| `cad/` | Parametric CadQuery source. **All key dimensions are in `params.py`.** `python build_all.py` rebuilds every STL/STEP. |
| `stl/` | Print-ready STL, already in print orientation, mm. |
| `step/` | Editable STEP per part + `assembly_V1.step` / `assembly_V2.step` (stock frame model + new parts in place). |
| `img/` | Assembly views, exploded view, base/power, effector + probe. |

Coordinates: origin on the bed axis, Z = 0 at the underside of the bottom corners. **Tower A = front-left, B = front-right, C = rear** (Klipper order).

## Key findings from the folder inspection

| Item | Finding |
|---|---|
| Frame model (2965780) | mm, 2020 extrusion, tower centres 196.1 mm from bed axis (339.7 mm apart), horizontals 300 mm, verticals 680 mm, lower horizontals **40 mm** c-c. Author states ±0.5 mm. |
| Your DV bottom skirts | 114 × 66 × 20 mm, 2 per side + logo tabs = 227.6 mm per side, stopping 113.8 mm from each side midpoint → ~59 mm gap to each corner. M4 bosses **45 mm** apart vertically. |
| **Mismatch** | Skirt bosses assume 45 mm rail spacing, frame model says 40 mm (DV README also lists 720 mm verticals vs 680 mm in the model). → measure (item 1–2). |
| Golf feet | Plate 5 mm, cup Ø52 × 36 mm, ball seat 14 mm below the plate → floor ≈ 54 mm under the frame with a 40 mm ball. |
| SKR holder | Clips between two lower rails (20.4 mm end blocks), deck flush with the frame underside. Placed pointing at tower C in the model (provisional). |
| PSU / inlet | No model files. Used the repo values: 215 × 115 × 50 mm 12 V box PSU, IEC C14 + fuse + switch module (one 48 × 28 cut-out, M3 40 mm). |
| V6 / microswitch | Repo `effector_v6` uses joint blocks at R30 with 46 mm ball spacing; used here. Switch modelled as 20 × 10.2 × 6.4 (holes 9.5 mm). |
| Repo full assembly STEP | `DVF_ACLP_FULL_ASSEMBLY.step` has 587 syntax errors and crashes the OpenCascade reader; not used. |

## Parts list (print quantities)

| Group | File | Qty | Material | Print orientation | Size mm (X×Y×Z) | Status |
|---|---|---:|---|---|---|---|
| lower corners | `corner_cover.stl` | 2 | PETG | upside down, top rim on the bed | 135.1 × 70.6 × 66.0 | provisional |
| lower corners | `corner_cover_dock.stl` | 1 | PETG | upside down, top rim + dock tab on the bed (fit at tower A) | 135.1 × 84.6 × 66.0 | provisional |
| test | `clip_coupon.stl` | 1 | PETG (same as covers) | upright as exported, 0.2 mm layers | 152.8 × 28.8 × 20.0 | ready |
| tower covers | `tower_cover_1.stl` | 3 | PETG | upright, bottom end on the bed | 24.8 × 28.8 × 198.7 | provisional |
| tower covers | `tower_cover_2.stl` | 3 | PETG | upright, joint plug pointing up | 24.8 × 28.8 × 208.7 | provisional |
| tower covers | `tower_cover_3.stl` | 3 | PETG | upright, joint plug pointing up | 24.8 × 28.8 × 208.7 | provisional |
| top V1 | `top_cap.stl` | 3 | PETG | roof down | 117.4 × 100.7 × 29.0 | provisional |
| top V1 | `top_fascia_R.stl` | 3 | PETG | upside down, top lip on the bed | 135.5 × 24.6 × 29.0 | provisional |
| top V1 | `top_fascia_L.stl` | 3 | PETG | upside down, top lip on the bed | 135.5 × 24.6 × 29.0 | provisional |
| top V2 | `spool_hub.stl` | 1 | PETG 40% infill | flat | 102.8 × 90.1 × 16.0 | provisional |
| top V2 | `spool_spoke.stl` | 3 | PETG 40% infill | flat, foot pad on the bed | 46.0 × 85.6 × 16.0 | provisional |
| top V2 | `spool_post.stl` | 1 | PETG 40% infill | flange on the bed | 94.0 × 81.4 × 117.0 | provisional |
| top V2 | `spool_arm_root.stl` | 3 | PETG 50% infill | on its side (bolt holes vertical) | 28.0 × 44.0 × 22.0 | provisional |
| top V2 | `spool_spacer.stl` | 3 | PETG | flat | 18.0 × 18.0 × 3.0 | ready |
| top V2 | `spool_cone.stl` | 6 | PETG | flange on the bed | 88.0 × 88.0 × 21.0 | ready |
| top V2 | `spool_knob.stl` | 3 | PETG | flat face down | 40.0 × 40.0 × 14.0 | ready |
| effector | `effector.stl` | 1 | ASA/ABS (PETG ok) | plate bottom on the bed | 78.6 × 68.1 × 10.0 | provisional |
| effector | `eff_clamp.stl` | 1 | ASA/ABS | as exported, support under the clamp body (tongue down) | 47.5 × 34.0 × 22.9 | provisional |
| effector | `eff_shroud.stl` | 1 | ASA/ABS (required, near hot block) | top face down | 39.0 × 35.0 × 50.8 | provisional |
| effector | `probe_bracket.stl` | 1 | ASA/PETG | back of the arm on the bed | 17.0 × 58.4 × 14.0 | provisional |
| power | `psu_strap_1_CA.stl` | 1 | PETG 50% infill | rail side down | 174.4 × 49.3 × 10.0 | provisional |
| power | `psu_strap_1_BC.stl` | 1 | PETG 50% infill | rail side down | 174.4 × 49.3 × 10.0 | provisional |
| power | `psu_strap_2_CA.stl` | 1 | PETG 50% infill | rail side down | 135.2 × 49.3 × 10.0 | provisional |
| power | `psu_strap_2_BC.stl` | 1 | PETG 50% infill | rail side down | 135.2 × 49.3 × 10.0 | provisional |
| power | `psu_clip.stl` | 2 | PETG | leg flat on the bed | 34.0 × 18.0 × 14.0 | provisional |
| power | `psu_term_cover.stl` | 1 | PETG/ASA (V-0 PC-ABS if available) | bottom wall on the bed | 138.2 × 46.2 × 52.8 | provisional |
| power | `inlet_bracket.stl` | 1 | PETG/ASA | face plate on the bed | 75.8 × 85.4 × 39.5 | provisional |
| power (alt) | `psu_strap_2_BC_inlet.stl` | alt. | PETG/ASA | ALTERNATIVE to psu_strap_2_BC + inlet_bracket (one print); face plate on the bed, support under the strap | 75.8 × 128.5 × 136.5 | provisional |
| power | `golf_riser.stl` | 3 | PETG 60% infill | flat | 105.1 × 62.4 × 22.0 | provisional |

Mirrored parts: none — corner covers, tower covers and top caps are rotated 120° per tower; fascia L/R are separate files.
Corners checked individually: all three see the same skirts/feet/rails, so one design fits all; tower A uses `corner_cover_dock`
(same part + probe parking tab). Estimated filament ≈ 1.3–1.8 kg PETG (CAD volume 2.4 L at 100 %).

## Hardware

| Where | Hardware |
|---|---|
| Corner covers | 4 × M4×12 + 2020 T-nut each (12) |
| Tower covers | snap-on; optional 1 × M3×16 + M3 T-nut per section (9) |
| Top caps / fascia | snap-on (clips), no screws |
| Golf risers | M4 screws 22 mm longer than your current foot screws (6) |
| PSU straps | per pad 2 × M4×12 + T-nut (strap 2 B-C pad: M4×20, shared with the inlet bracket); lap joint 2 × M4×20 + nut per strap |
| PSU clips / cover | 4 × M3 heat-set insert in the straps, 4 × M3×8; 4 × M4 into the PSU sides — **max 4 mm into the PSU case** (check PSU manual) |
| Inlet | 2 × M3×10 + nuts (module flange), zip tie |
| V2 spider | 6 × M4×16 + T-nut (spokes→rails), 6 × M5×16 + M5 inserts (spokes→hub), 3 × M5×12 + inserts (post→hub) |
| V2 arms | 3 × M8 rod 144 mm (steel 4.6+), 9 × M8 nut, 6 × M5×50 + nut (arm roots), 6 × 608 bearing |
| Effector | stock ball studs/arms, 4 × M3 insert + M3×12 (clamp), 2 × M3×10 (shroud), M3×50 cable post, fan screws (3010: 4 × M3×14 self-tap; 4010: 2 × M3) |
| Probe | 1 × M3×12 + nut (clip), 2 × M2.5×12 + nuts (switch) |

## Installation order (see `img/exploded.png`)

1. Print `clip_coupon`; snap each variant onto a tower. Pick the variant that snaps in firmly and pulls off with a flat screwdriver; set `CLIP_BARB_OVER` in `params.py` to it (default 0.8 = variant 3) and rebuild.
2. Lift the printer, fit `golf_riser` + feet (only needed for the PSU; see below).
3. Corner covers: T-nuts in the lower rails' outer slots, slide each cover against the skirt ends (0.5 mm seam), M4×12. Dock version at tower A.
4. Tower covers bottom-up: section 1 sits on the corner cover, sections 2/3 plug into the one below. Route tower wiring in the hollow nose. Release: flat screwdriver in the notches at each section's bottom.
5. Top V1: caps clip into the top rails near each corner, then the fascia halves (alignment key into the cap).
6. Top V2 (optional): T-nuts in the top-rail top slots at each side midpoint, spokes + hub + post, arm roots, rods, cones, spools, knobs.
7. Base: straps (slide them along the rail slots onto your PSU's base-hole rows), PSU, side clips, terminal cover, inlet bracket.
8. Effector: V6 into the groove slot, clamp, shroud + fans, arms. Probe stays parked on the dock.

## Clearances checked in CAD

All parts were checked by boolean intersection + minimum distance against the frame model, your skirts, feet, risers,
SKR holder, carriage/belt envelope (28 × 36 mm inside each tower) and each other (V1 + base: 220 pairs, V2: 44 pairs).
Remaining contacts are intended seating faces (covers on rail faces, cap on the top corner).

| Check | Result |
|---|---|
| Corner covers ↔ skirt ends / golf feet | 0.2 mm seam / 12.6 mm |
| Tower covers ↔ carriage envelope / endstops / extrusion | 3.2 mm / ≥ 3.7 mm / 0.35 mm |
| Spokes ↔ fascia, spool ↔ caps/fascia, spool ↔ spool | 0.4 / 12 / 30 mm |
| Spool removal (slide 110 mm outward along the arm) | clear on A, B, C |
| PSU ↔ holder / feet; fan air ↔ floor (with 22 mm risers) | 10 mm / ≥ 3.7 mm; 15 mm free air, 16 mm to floor |
| Inlet ↔ strap / terminal cover / riser C; plug envelope | 0.85 / 0.7 / 5.5 mm; open, 9.9 mm below the skirt |
| Arms ↔ probe / shroud (centre + 4 bed-edge positions) | ≥ 4.6 / ≥ 4.3 mm |
| Probe ↔ heater block (sock); shroud ↔ heater block | 20 mm (PETG ok); 5 mm (**ASA/ABS required**) |
| Probe trigger below nozzle (deployed) | 3.0 mm (slots ±2.5 mm) |

### STL checks (mm, print orientation)

| File | Watertight | Bodies | Fits Ø230 × 300 | Volume cm³ |
|---|---|---:|---|---:|
| corner_cover | yes | 1 | yes | 116.7 |
| corner_cover_dock | yes | 1 | yes | 119.9 |
| clip_coupon | yes | 5 | yes | 24.4 |
| tower_cover_1 | yes | 1 | yes | 47.1 |
| tower_cover_2 | yes | 1 | yes | 48.2 |
| tower_cover_3 | yes | 1 | yes | 48.2 |
| top_cap | yes | 1 | yes | 48.0 |
| top_fascia_R | yes | 1 | yes | 27.3 |
| top_fascia_L | yes | 1 | yes | 27.3 |
| spool_hub | yes | 1 | yes | 106.6 |
| spool_spoke | yes | 1 | yes | 31.3 |
| spool_post | yes | 1 | yes | 79.7 |
| spool_arm_root | yes | 1 | yes | 21.9 |
| spool_spacer | yes | 1 | yes | 0.6 |
| spool_cone | yes | 1 | yes | 61.4 |
| spool_knob | yes | 1 | yes | 14.5 |
| effector | yes | 1 | yes | 22.9 |
| eff_clamp | yes | 1 | yes | 7.7 |
| eff_shroud | yes | 1 | yes | 16.4 |
| probe_bracket | yes | 1 | yes | 7.6 |
| psu_strap_1_CA | yes | 1 | yes | 34.9 |
| psu_strap_1_BC | yes | 1 | yes | 35.3 |
| psu_strap_2_CA | yes | 1 | yes | 24.7 |
| psu_strap_2_BC | yes | 1 | yes | 25.1 |
| psu_clip | yes | 1 | yes | 2.4 |
| psu_term_cover | yes | 1 | yes | 35.7 |
| inlet_bracket | yes | 1 | yes | 23.7 |
| psu_strap_2_BC_inlet | yes | 1 | yes | 48.7 |
| golf_riser | yes | 1 | yes | 87.8 |

`clip_coupon` = 5 separate test pieces by design.

### Must still be checked physically
1. Lower rail spacing and skirt boss positions (corner-cover bosses use the rail centres from the model).
2. Clip fit on your extrusion (coupon), corner nose clearance, top-corner screw heads under the cap roof (6 mm assumed).
3. Real carriage/belt/endstop positions and wiring near the tower covers through the full travel.
4. PSU hole pattern, fan side, terminal layout; inlet module flange and body depth.
5. Effector arm-joint geometry, V6 lengths, heater-block orientation, switch operating point.

## Measure list (send these and I'll finalise the provisional parts)

| # | Measure / send | Where | Affects |
|---:|---|---|---|
| 1 | Centre-to-centre spacing of the two lower horizontals | at a tower, outer face, centre of each slot (or underside → centre of each slot) | corner covers, skirts fit |
| 2 | Vertical extrusion length + top-of-bottom-corner to underside-of-top-corner | each tower | tower covers (`VERT_TOP_Z`) |
| 3 | Bed axis → outermost point of a bottom corner (or tower outer face → corner nose) | bottom corner | `CORNER_NOSE_D` |
| 4 | Underside of a bottom corner to the floor with the feet fitted; golf ball Ø | any corner | PSU clearance, riser height |
| 5 | Photo of a fitted DV skirt + which skirt files you printed (is the 'combined skirt' `dv_bottom_skirt_power_RIGHT`?) | — | corner covers |
| 6 | PSU make/model (label photo), base & side hole positions, fan face | PSU | straps, clips, cover |
| 7 | Inlet module part number or flange W×H, hole spacing, depth behind panel | inlet | inlet bracket |
| 8 | Photo of the SKR/MOSFET holder in the printer (which corner, board up/down, anything below the frame) | underside | PSU position |
| 9 | Your Klipper `printer.cfg` (delta_radius, arm_length) + stock effector ball spacing/offset | — | effector, probe offsets |
| 10 | Microswitch: body L×H×T, hole Ø and spacing, lever type, operating point | switch | probe bracket |
| 11 | V6: genuine or clone, heater block side | hotend | effector, shroud |
| 12 | Top of a top corner: tallest screw head / idler bolt above the corner | top corner | cap roof gap |
| 13 | Extruder(s): type and where mounted; printer mass | — | V2 filament routing, stability note |

## PSU and power — read before powering
* Floor clearance with stock feet (≈54 mm) is **not enough** for a 50 mm PSU under the frame plus the 10 mm straps and fan air.
  The 22 mm `golf_riser` gives ≈76 mm (15 mm air under the fan). If your PSU is 30 mm tall (e.g. LRS-350) you can drop the risers — set `GOLF_RISER = 0` / `PSU_H` and rebuild.
* Mains wiring only unplugged; use mains-rated wire (≥ 0.75 mm²) with crimped insulated faston/fork terminals, fuse rated per the PSU label/manual
  (e.g. T3.15 A at 230 V or T6.3 A at 115 V for ~360 W — verify), switch in L.
* Earth: inlet PE → PSU PE terminal, and bond the frame (ring lug under a strap T-nut screw) — check continuity < 0.1 Ω inlet PE ↔ frame before first power-up.
* The printed terminal cover is not a certified enclosure; print it in PETG/ASA (V-0 PC-ABS if available), keep the PSU's own terminal guard if it has one.
* Check PSU manual for mounting-screw penetration (4 mm assumed), mounting orientation and minimum fan clearance.
* Strain-relieve the mains lead at the inlet bracket tie bar; keep 12 V leads away from the arms (route up beside the SKR holder).

## V2 spool holders — loads used
Spool Ø200 × 70, bore 52 (cones fit 38–80), max 1.3 kg each (`SPOOL_*` in `params.py`). Spools at R75–145 towards each tower, axle 803 mm above the frame underside.
Per spool 12.8 N → M8 rod 0.59 N·m, 22 MPa (steel 4.6 ≥ 240 MPa). One spool alone: 1.4 N·m on the spider → ≈ 6 N per T-nut.
Spool CG (R110) stays inside the feet triangle (feet at R≈154 toward the towers), so uneven loading cannot tip the printer.
Filament: PTFE Ø4 guide hole through each top cap nose; run tubes from each spool to your extruder(s) (location TBD, item 13).

## Probe commissioning (Klipper, SKR Pico)
Firmware settings depend on your board, firmware and measured offsets; the values below are starting points.
```ini
[probe]
pin: ^gpio16          # SKR Pico E0-STOP (free on a delta); NO switch -> '^gpio16', NC -> '^!gpio16'
x_offset: 0.0
y_offset: -40.2        # CAD value, measure
z_offset: 3.0          # placeholder, set with PROBE_CALIBRATE
speed: 5
samples: 3
sample_retract_dist: 4
samples_tolerance: 0.05
[delta_calibrate]
radius: 65             # probe must stay on the bed: bed radius - 40 mm offset - margin
horizontal_move_z: 10
```
1. Clip the probe on, `QUERY_PROBE` → *open*; press the lever by hand → *TRIGGERED*. Fix the pin inversion if reversed.
2. Home, move to X0 Y0 Z15, jog down in 1 mm then 0.1 mm steps holding paper: the switch must click while the nozzle is still ≈3 mm above the bed. If not, slide the switch down in its slots.
3. `PROBE` at the centre with a hand on the e-stop, then `PROBE_ACCURACY SAMPLES=10` → range ≤ 0.02–0.05 mm.
4. `PROBE_CALIBRATE` (paper test) → `SAVE_CONFIG`, then `DELTA_CALIBRATE` → `SAVE_CONFIG`.
5. Remove the probe and park it on the tower A dock before printing (it hangs 3 mm below the nozzle).

## Material and clearance assumptions
* Printed fits: 0.4 mm on frame/printed mating faces, 0.5 mm visible seams, ≥ 3 mm to moving parts.
* PETG for covers/trim/structure; ASA/ABS for the shroud and clamp (heater-block distance 5 mm with silicone sock); probe bracket ≥ 8 mm from the block.
* Snap clips are tuned with the coupon; screws are used where load, heat or mains safety need them (spool structure, PSU, inlet).
