# Electronics

Documentation only — no printed parts in this module yet.

This records what the machine actually runs on. Flashing and Klipper installation are covered well
upstream, so this page links out rather than repeating them.

---

## What's fitted

| | |
|---|---|
| Controller | **BigTreeTech SKR Pico** |
| Host | **Raspberry Pi 3B**, connected over **USB serial** |
| Firmware | Klipper |
| Heated bed | **12 V**, driven through a **generic external MOSFET module** |
| Bed supply | **external 12 V SMPS**, separate from the board supply |
| Everything else | stock Anycubic Kossel Linear Plus — motors, endstops, arms, bed, frame |

---

## As built

<p align="center">
  <img src="../../docs/images/electronics_bay.png" width="460" alt="Electronics bay as built"/>
</p>

SKR Pico on the left, external MOSFET module with the red heatsink top right, Raspberry Pi 3B
below. Bed current reaches the MOSFET's screw terminals directly from the external SMPS; the only
thing running between the board and the module is the signal pair.

---

## Block diagram

```mermaid
flowchart TB
    MAINS["AC mains"]

    subgraph POWER["Power"]
        PSU["Stock 12 V PSU<br/>board and motors"]
        SMPS["External 12 V SMPS<br/>heated bed only"]
        PI5["5 V supply"]
    end

    subgraph CONTROL["Control"]
        PI["Raspberry Pi 3B<br/>Klipper host + Mainsail"]
        PICO["BTT SKR Pico<br/>Klipper MCU"]
    end

    subgraph BEDPATH["Bed circuit"]
        MOS["Generic MOSFET module"]
        BED["Heated bed 12 V"]
    end

    subgraph MACHINE["Stock machine"]
        STEP["3x tower stepper<br/>+ extruder"]
        ENDS["3x endstop<br/>+ Z probe"]
        HOT["Hotend heater<br/>+ thermistor"]
        FANS["Hotend and part cooling fans"]
        BEDT["Bed thermistor"]
    end

    MAINS --> PSU
    MAINS --> SMPS
    MAINS --> PI5

    PI5 --> PI
    PI <-->|"USB serial"| PICO
    PSU -->|"12 V"| PICO

    PICO --> STEP
    PICO --> ENDS
    PICO --> HOT
    PICO --> FANS
    BEDT --> PICO

    PICO -->|"bed output = SIGNAL only"| MOS
    SMPS ==>|"12 V load current"| MOS
    MOS ==> BED

    PSU -.- SMPS
```

Thick lines carry bed current. The board's bed output is a **signal** into the MOSFET module — no
bed current passes through the SKR Pico. The two 12 V supplies share a common ground.

---

## Why the bed runs through an external MOSFET

The SKR Pico's onboard bed output is rated for **120 W at 12 V** (240 W at 24 V), and that MOSFET
has no heatsink. A 240 mm bed sits right at that limit with no headroom. Feeding the bed from a
separate 12 V SMPS through an external module keeps that current off the board entirely.

In Klipper nothing changes: `heater_bed`'s `heater_pin` still points at the board's bed output,
which is now driving a signal rather than the load.

> Sizing a bed yourself: measure its **cold resistance**. About **1.2 Ω** means a 12 V bed (120 W).
> About **2.4–3 Ω** means a 24 V bed, which on a 12 V supply makes only a quarter of its rated power
> and will never reach temperature. Many beds also have 12 V / 24 V solder pads that do not
> auto-detect.

---

## Reference

| | |
|---|---|
| SKR Pico — hardware, pinout, firmware | https://github.com/bigtreetech/SKR-Pico |
| Raspberry Pi — setup and OS | https://www.raspberrypi.com/documentation/ |
| Klipper — install, config reference, sample configs | https://www.klipper3d.org/ |
| Delta calibration | https://www.klipper3d.org/Delta_Calibrate.html |

### Building a config for this combination

Klipper ships no config for *this* pairing, because the board and the printer come from different
places. Merge two of its own samples:

- **Pins** from `config/printer-bigtreetech-skr-pico-v1.0.cfg`
- **Delta geometry** from Klipper's Anycubic Kossel sample, which covers the Linear Plus / Pulley
  Plus "Large Printing Size" machines from 2017

Then calibrate. `DELTA_CALIBRATE` probes seven points and recalculates tower angles, endstop
positions and delta radius; `SAVE_CONFIG` writes them back. Worth knowing first: delta kits often
ship Z probes that are not accurate enough for this, because small arm-length differences tilt the
effector and skew the probe.

Stock arm length on the Linear Plus is around **271.5 mm**, but `delta_radius` and the endstop
positions belong to each individual machine and must come from your own calibration. Published
values vary widely and copying them will drive the toolhead into the bed.

> Klipper's own samples carry this warning and it applies here: do not copy a config without reading
> and updating it first. Incorrectly configured parameters may cause damage.

---

## Config files

`cfg/` is where this machine's working `printer.cfg` will live. It is **empty on purpose** — the
config has not been added yet. Nothing in this repository should be flashed or loaded as-is.

---

## Open items

- **`printer.cfg` not yet committed.**
- **Bed does not reach 60 °C** — under investigation. Outstanding: bed cold resistance, supply
  voltage at the MOSFET input under load, and voltage at the bed terminals under load.
- No printed parts yet. A mid shelf and vented bottom floor for the base bay are planned and need
  the PSU's measured dimensions.
