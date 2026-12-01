# Electronics

Documentation only — no printed parts in this module yet.

This records what the machine actually runs on, so the rest of the repo has something concrete to
refer to. Flashing, Klipper installation and web UI setup are all covered well upstream, so this
page links out rather than repeating them.

---

## What's fitted

| | |
|---|---|
| Controller | **BigTreeTech SKR Pico** |
| Host | **Raspberry Pi 3B**, connected over **USB** |
| Firmware | Klipper |
| Heated bed | **12 V**, driven through a **generic external MOSFET module** |
| Bed supply | **external 12 V SMPS**, separate from the board supply |
| Everything else | stock Anycubic Kossel Linear Plus — motors, endstops, arms, bed, frame |

Host communication is plain USB serial, not CAN and not the Pi's UART header.

---

## Why the bed runs through an external MOSFET

The SKR Pico's onboard bed output is rated for **120 W at 12 V** (240 W at 24 V). A 240 mm bed sits
right at that limit with no headroom, and the onboard MOSFET has no heatsink. Driving the bed from a
separate 12 V SMPS through an external MOSFET module keeps that current off the board entirely.

Wiring, in short: the board's bed output drives only the **signal** input of the MOSFET module. Bed
current flows from the external SMPS, through the module, to the bed. The two supplies share a
common ground.

In Klipper this changes nothing — `heater_bed`'s `heater_pin` still points at the board's bed output,
which is now a signal rather than the load.

> If you are sizing this yourself: measure the bed's cold resistance. About **1.2 Ω** means a 12 V
> bed (120 W). About **2.4–3 Ω** means it is a 24 V bed, which on a 12 V supply makes only a quarter
> of its rated power and will never reach temperature. Many beds also have 12 V / 24 V solder pads
> that do not auto-detect.

---

## Firmware and host setup

All of this is documented upstream and is not duplicated here.

| What | Where |
|---|---|
| Klipper — install, flash, config reference | https://www.klipper3d.org/ |
| Klipper source and sample configs | https://github.com/Klipper3d/klipper |
| Sample config for the SKR Pico | `config/printer-bigtreetech-skr-pico-v1.0.cfg` in the Klipper repo |
| Sample config for this printer | `config/printer-anycubic-kossel-*.cfg` in the Klipper repo — Klipper ships one covering the Kossel Linear Plus / Pulley Plus "Large Printing Size" machines from 2017 |
| SKR Pico hardware docs and pinout | https://github.com/bigtreetech/SKR-Pico |
| Mainsail | https://docs.mainsail.xyz/ |
| KIAUH — installs Klipper, Moonraker and a web UI on the Pi | https://github.com/dw-0/kiauh |
| Delta calibration | https://www.klipper3d.org/Delta_Calibrate.html |

### Building a config for this combination

Klipper does not ship a config for *this* pairing, because the board and the printer are from
different sources. You merge two of its samples:

- **Pins** — from the SKR Pico sample. Steppers, endstops, heaters, thermistors, fans.
- **Delta geometry and kinematics** — from the Anycubic Kossel sample. `arm_length`, `delta_radius`,
  `print_radius`, tower angles, endstop positions.

Then calibrate. Klipper's `DELTA_CALIBRATE` probes seven points and recalculates tower angles, endstop
positions and delta radius, and `SAVE_CONFIG` writes them back. Worth knowing before you trust the
result: delta kits often ship Z probes that are not accurate enough for this, because small
differences in arm length tilt the effector and skew the probe.

Stock arm length on the Linear Plus is around **271.5 mm**, but `delta_radius` and the endstop
positions are specific to each machine and must come from your own calibration — published values
vary widely and copying them will drive the toolhead into the bed.

> Klipper's own sample configs carry this warning, and it applies here: do not copy a config without
> reading and updating it first. Incorrectly configured parameters may cause damage.

---

## Config files

`cfg/` is where this machine's working `printer.cfg` will live. It is **empty on purpose** — the
config has not been added yet.

Nothing in this repository should be flashed or loaded as-is until that file is real and verified
on the machine.

---

## Open items

- **`printer.cfg` not yet committed.**
- **Bed does not reach 60 °C** — under investigation. Outstanding measurements: bed cold resistance,
  supply voltage at the MOSFET input under load, and voltage at the bed terminals under load.
- No printed parts yet. A mid shelf and a vented bottom floor for the base bay are planned, and need
  the PSU's measured dimensions before they can be drawn.
