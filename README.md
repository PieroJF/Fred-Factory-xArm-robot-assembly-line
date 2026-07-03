# FrED Factory — Station 1: Semi-Autonomous Assembly Cell (xArm 6)

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![xArm SDK](https://img.shields.io/badge/UFACTORY-xArm%206-orange)
![PLC](https://img.shields.io/badge/Siemens-PLC%20%2B%20SIMATIC%20HMI-009999)
![Vision](https://img.shields.io/badge/Datalogic-Machine%20Vision-red)
![License](https://img.shields.io/badge/License-MIT-green)

A complete industrial automation workcell that assembles the structural base of
**FrED** — MIT's low-cost Fiber Extrusion Device teaching platform — combining a
**collaborative robot, PLC-coordinated I/O, an HMI, machine vision and a digital
twin**. Built as Station 1 of a semi-autonomous FrED production line for the
course *MR2007B — Automation of Manufacturing Systems* (Tecnológico de Monterrey,
Nov–Dec 2023), in collaboration with MIT's FrED Factory initiative.

![Station photo](docs/images/station-photo.png)

**▶ Watch the station run:** https://youtu.be/r6A4-Nst3AQ · **▶ Vision-guided pick:** https://youtu.be/lyrSYIsIt5w

## What the cell does

1. The operator presses **Start** on the Siemens HMI; the conveyor brings a
   fixture with six grip pieces until a photoelectric sensor stops it and the PLC
   hands control to the robot.
2. **Phase A** — the xArm 6, with a custom-designed pneumatic gripper, picks and
   places the three aluminium profiles and the MDF base plate that form the FrED
   skeleton.
3. **Phase B** — the robot stages the six PLA holders one by one next to the
   assembly, where the operator inserts them (collaborative workflow).
4. **Inspection** — on the HMI's *Inspection* button, the robot sweeps the six
   holder positions; a Datalogic smart camera checks each one and the PLC turns
   on the green (pass) or red (fail) stack light.
5. Every movement is timestamped to a log file for cycle-time analysis, and the
   whole station is mirrored by a **Plant Simulation digital twin**.

## System architecture

```mermaid
flowchart LR
    HMI[Siemens SIMATIC HMI] --> PLC[Siemens PLC - 7 ladder networks]
    PLC -->|Q0.0| CONV[Conveyor]
    SENS[Photoelectric sensor PNP] -->|I0.7| PLC
    PLC -->|Q0.5 → CI1 assembly| ROBOT[xArm 6 - Python SDK]
    PLC -->|Q0.4 → CI2 inspection| ROBOT
    ROBOT -->|CO3 / CO7 status| PLC
    ROBOT -->|CO0| GRIP[Pneumatic gripper]
    ROBOT <-->|CO2 trigger / TCP-IP| CAM[Datalogic smart camera]
    CAM -->|I0.5 pass/fail| PLC
    PLC --> LIGHTS[Red / green stack lights]
```

## Repository map

| Path | Content |
|---|---|
| [`src/station_program.py`](src/station_program.py) | Final station program: PLC handshake, Phase A/B assembly, 6-point vision sweep, timestamped logging |
| [`src/early_prototype.py`](src/early_prototype.py) | First iteration: linear 4-cycle pick & place (evolution evidence) |
| [`src/vision_guided_pick.py`](src/vision_guided_pick.py) | TCP/IP client for the camera + pixel→mm mapping + rotation-compensated pick |
| [`sample-output/output.txt`](sample-output/output.txt) | Real run log captured on the hardware (2023-12-01) |
| [`docs/station-design.md`](docs/station-design.md) | Gripper & fixture CAD, layout, process times, DOP, digital twin |
| [`docs/robot-programming.md`](docs/robot-programming.md) | Program architecture, GPIO handshake map, transcription notes |
| [`docs/plc-programming.md`](docs/plc-programming.md) | The 7 ladder networks, full I/O tag table, HMI, electrical design |
| [`docs/vision-system.md`](docs/vision-system.md) | Inspection tool chain + vision-guided pick math |

## Results

- **Full assembly cycle on hardware:** Phase A (skeleton) 125.9 s, Phase B
  (holders) 118.7 s, inspection 0.25 s per point — meeting the line's
  ≤ 2 min-per-station target. Evidence: [`sample-output/output.txt`](sample-output/output.txt).
- **Digital twin (Plant Simulation):** 245 units, 41 TPH, 81.45 % value-added time.
- **Custom pneumatic gripper** designed, 3D-printed and iterated from scratch —
  one tool handles profiles, MDF plate and PLA holders.
- **Vision-guided pick:** camera-to-robot coordinate mapping accurate enough to
  pick arbitrarily placed/rotated pieces off the conveyor
  (42 mm/466 px calibration, rotation compensation).

## Tech stack

| Layer | Technology |
|---|---|
| Robot | UFACTORY xArm 6 + [xArm-Python-SDK](https://github.com/xArm-Developer/xArm-Python-SDK) |
| Control | Siemens PLC (ladder, TIA-style networks) + SIMATIC HMI |
| Vision | Datalogic smart camera (Pinpoint Pattern, Blob, Line Find, TCP/IP Out) |
| Simulation | Siemens Tecnomatix Plant Simulation |
| CAD | SolidWorks (gripper, fixtures, storage, workbench) |
| Language | Python 3 (`socket`, context managers, timing instrumentation) |

## Running the code

> ⚠️ **These programs move a real robot.** They connect to an xArm 6 at
> `192.168.1.204` and start moving immediately. Only run them with the physical
> cell, its fixtures, and a clear workspace.

```bash
pip install -r requirements.txt   # installs xArm-Python-SDK
python src/station_program.py     # requires the full cell (PLC signals gate execution)
```

The code is a faithful reconstruction of the November 2023 station programs from
the project's technical reports — including the original Spanish comments and
quirks — so it reads as the working artifact it was, not a retrospective rewrite.
See the transcription notes in [`docs/robot-programming.md`](docs/robot-programming.md)
and [`docs/vision-system.md`](docs/vision-system.md) for the exact methodology.

## Team & credits

Team project — **Tecnológico de Monterrey, MR2007B (Group 601), November 2023**:

- Andrick Alvarez Cruz
- Daniela Karely Díaz García
- Piero Jesús Flores López *(this repository's maintainer — robot programming & integration)*
- Diana Patricia García Fernández *(vision mini-challenge)*
- Marcela Lindsey

Instructors: Erick Ramírez, Alexandro Ortiz.
FrED (Fiber Extrusion Device) is a teaching platform created at **MIT**; this
station was built as part of the FrED Factory collaboration.
xArm SDK © UFACTORY (BSD-3-Clause), referenced as a dependency, not vendored.

## License

[MIT](LICENSE) — © 2023–2026 Piero Flores López.
