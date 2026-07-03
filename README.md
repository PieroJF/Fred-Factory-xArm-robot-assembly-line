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

## Inside the code

**PLC → robot handshake.** The station program refuses to move until the PLC
raises the robot controller's input CI1 (wired to ladder output `ROBOT %Q0.5`).
Same pattern gates the inspection sweep on CI2:

```python
def plcSignal():
    start_time = time.time()
    beginFred = 0
    while beginFred != 1:
        if arm.get_cgpio_digital(1)[1] == 0:
            beginFred = 1

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')},",
          f"Elapsed Time: {elapsed_time:.4f} seconds")
```

**Every move is instrumented.** One wrapper is the building block of all
trajectories — joint-space move, blocking, timestamped. That's how the
per-phase cycle times in [`sample-output/output.txt`](sample-output/output.txt)
were measured on the real hardware:

```python
def robotArm(angles, speed=20, mvacc=500):
    start_time = time.time()
    arm.set_servo_angle(angle=angles, speed=speed, mvacc=mvacc, wait=True)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')},",
          f"Elapsed Time: {elapsed_time:.4f} seconds")
```

**Robot ↔ camera handshake.** During inspection the robot parks at each of the
six holder positions and pulses CO2 so the Datalogic camera grabs and evaluates
the frame while the arm holds still:

```python
#POSICION 1
robotArm([72.9, -4.8, -51.8, 2.5, 57.1, 68.4])

arm.set_cgpio_digital(2, 0, delay_sec=0)
arm.set_cgpio_digital(2, 1, delay_sec=0)   # trigger camera
arm.set_pause_time(3)                      # hold while it inspects
arm.set_cgpio_digital(2, 0, delay_sec=0)
```

**Vision-guided pick — pixels to millimetres.** The camera reports the piece's
pixel coordinates and rotation over TCP/IP; the robot maps them into its base
frame with a measured 42 mm / 466 px calibration and compensates the gripper
angle before descending:

```python
def move_piece(x_px, y_px, r):
    x_mm = x_px * (42 / 466)          # px → mm calibration
    y_mm = y_px * (42 / 466)

    offset_x = 874 * (42/466)         # camera origin → reference pick point
    offset_y = 379 * (42/466)

    diff_x = x_mm - offset_x
    diff_y = y_mm - offset_y

    x_new = -449.2 - diff_y           # camera frame → robot base frame
    y_new = 656.1 + diff_x
    r_new = 1.9 + r                   # gripper rotation compensation

    arm.set_position(*[x_new, y_new, -26.4, -0.7, 1.3, r_new],
                     speed=params['speed'], mvacc=params['acc'],
                     radius=-1.0, wait=True)
    return x_new, y_new, r_new
```

## Inside the ladder

Seven networks coordinate the cell. Two examples — the classic start/seal-in
rung and the sensor rung that hands control to the robot:

```text
Network 1 — conveyor start, seal-in, stop on part arrival

    "Start"        "SENSOR"                             "CONVEYOR"
     %M0.1           %I0.7                                 %Q0.0
──────┤ ├──────┬──────┤/├───────────────────────────────────( )──────
               │
   "CONVEYOR"  │
     %Q0.0     │
──────┤ ├──────┘
```

The HMI *Start* button energizes the conveyor; the output's own contact keeps the
rung alive after the button is released, and the normally-closed photoelectric
sensor contact breaks it the instant the fixture arrives.

```text
Network 3 — part detected: red light on, robot cycle starts

    "SENSOR"                                            "LUZROJA"
     %I0.7                                                %Q0.1
──────┤ ├──────┬────────────────────────────────────────────( )──────
               │
               │                                          "ROBOT"
               │                                           %Q0.5
               └────────────────────────────────────────────( )──────
```

`ROBOT %Q0.5` is wired to the arm's CI1 — the exact input `plcSignal()` polls in
the Python program above. The remaining networks (inspection order, camera
pass/fail → stack lights, HMI status lamps with seal-ins) are documented rung by
rung with the original TIA screenshots in
[`docs/plc-programming.md`](docs/plc-programming.md).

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
