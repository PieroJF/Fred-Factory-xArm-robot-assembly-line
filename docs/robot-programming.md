# Robot Programming — xArm 6 (Python SDK)

> Part of [FrED Factory — Station 1](../README.md). This page documents
> [`src/station_program.py`](../src/station_program.py), the program that runs the
> station's assembly and inspection routines on a UFACTORY xArm 6.

## Why Python instead of Blockly

The xArm ships with UFACTORY Studio's visual Blockly editor. The team moved to the
Python SDK for three reasons:

1. **Control flow** — loops and phases as functions; any cycle can be re-run in
   isolation while teaching positions.
2. **Exact positions** — joint angles typed directly instead of jog-and-record.
3. **Timing instrumentation** — every movement is timestamped, giving per-phase
   cycle times for the process study (see
   [`sample-output/output.txt`](../sample-output/output.txt), a real run captured
   on 2023-12-01).

## Architecture

The program is a sequential state machine coordinated with the PLC through the
robot controller's GPIO:

```mermaid
flowchart TD
    A[Start: plcSignal] -->|wait CI1 from PLC| B[Phase A: skeleton assembly]
    B --> B1[phase1: ST-1 right] --> B2[phase2: ST-1 left] --> B3[phase3: ST-2 center] --> B4[phase4: MDF plate]
    B4 -->|CO3 pulse to PLC| C[Phase B: holders]
    C --> C1[phaseFixture1..6: stage six SW-3 pieces]
    C1 --> D[vision: wait CI2 from PLC]
    D -->|operator presses Inspection on HMI| E[Sweep 6 inspection points]
    E -->|CO2 handshake with camera at each point| E
    E -->|CO7 end pulse| F[Log written to output.txt]
```

![Original flow diagram](images/robot-code-flowchart.png)

## GPIO handshake map

| Channel | Direction | Meaning |
|---|---|---|
| CI1 | PLC → robot | Start assembly routine (Network 3 `ROBOT` output) |
| CI2 | PLC → robot | Start inspection routine (Network 4 `robot2` output) |
| CO0 | robot → gripper | Pneumatic gripper close (1) / open (0) |
| CO3 | robot → PLC | Phase A finished (`inputrobot` seal-in on HMI) |
| CO2 | robot → camera | Position reached — trigger inspection shot |
| CO7 | robot → PLC | Inspection routine start/end pulse (`inputrobo2`) |

## Function inventory

| Function | Role |
|---|---|
| `plcSignal()` | Busy-waits on controller input 1 until the PLC orders the start; logs the wait time |
| `robotArm(angles, speed=20, mvacc=500)` | Wrapper over `set_servo_angle(wait=True)` with timestamp logging — the building block of every trajectory |
| `safePosition()` / `safePositionFixture()` | Taught retreat poses between operations |
| `pickPosition()` / `pickPositionFixture()` | Pre-pick approach poses (also force the gripper open) |
| `phase1()`–`phase4()` | Phase A: pick & place of the two ST-1 profiles, the ST-2 profile and the MDF plate (phase4 includes a seating adjustment routine) |
| `phaseFixture1()`–`phaseFixture6()` | Phase B: pick each SW-3 from the holder fixture and stage it for the operator |
| `PhaseA()` / `PhaseB()` | Orchestrators; pulse CO3 to the PLC and log phase totals |
| `vision()` | Waits for the PLC inspection order, then visits the 6 holder locations doing a CO2 handshake with the camera at each stop |
| `outputLogger` | Context manager that redirects `stdout` to `output.txt` so every timestamp of the run is captured |

All trajectories run at `speed=20 °/s`, `mvacc=500 °/s²` — deliberately slow: the
cell is collaborative and an operator works next to the arm.

## Transcription notes

This file was reconstructed from the code screenshots in the original project
report (November 2023); the original `.py` files were not preserved. Method:

- Every screenshot was extracted from the PDF at native resolution, upscaled and
  transcribed value-by-value; all joint-angle arrays were verified against the
  images character by character.
- Original quirks are preserved verbatim: Spanish inline comments
  (`#esto es pa agarrar`, `#timer de espera`), leftover progress markers
  (`#DONE`, `#MISSING PLACE`), a commented-out `safePosition()` in `phase4`, a
  leading-zero-less `.5` in `phase3`, a trailing comma in one array, and two
  **5-element** angle arrays in `phase1` (`[58.1, 48.9, -107.3, 53.8, 54.1]`) that
  ran as-is on the hardware.
- One deliberate normalization: in the report screenshots every two-line `print`
  shows a literal `and` joining the string fragments. That construct would print
  only the second fragment unformatted, which contradicts the recorded
  `output.txt` shown in the same report. The `and` token was dropped so that the
  fragments (kept verbatim) reproduce the recorded log byte-for-byte — fragments
  ending in `,` are passed as separate `print` arguments; fragments starting with
  `", "` are joined by implicit f-string concatenation.
- The `sys.path.append(...)` line reflects how the team vendored the xArm SDK
  locally; installing `xArm-Python-SDK` from pip (see
  [`requirements.txt`](../requirements.txt)) makes it unnecessary today.

## Safety warning

`station_program.py` connects to a real robot at `192.168.1.204` and moves it
immediately. Do not run it without the physical cell, clear surroundings and the
original fixtures in place.
