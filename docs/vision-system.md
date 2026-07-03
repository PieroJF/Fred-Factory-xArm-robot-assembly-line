# Machine Vision — Datalogic Camera

> Part of [FrED Factory — Station 1](../README.md). The cell uses a Datalogic
> smart camera in two ways: **(1)** as the in-station quality inspection tied to
> the PLC, and **(2)** as a TCP/IP position/rotation sensor guiding the robot's
> pick in the "Mini Reto Python SDK" challenge
> ([`src/vision_guided_pick.py`](../src/vision_guided_pick.py)).

## 1. In-station inspection (assembly quality gate)

When the operator presses **Inspection** on the HMI, the PLC raises the robot's
CI2 input and the robot sweeps the six PLA-holder positions. At each stop it
pulses CO2 to the camera, which runs the inspection program and reports pass/fail
back to the PLC as discrete outputs.

Camera wiring: PNP configuration — bridge between the power supply and the
positive outputs (O1+/O2+), ground to the PLC ground, direct outputs from O1-/O2-
into PLC inputs. Camera output 1 (pin 5) drives the green light (assembly
accepted); the counterpart drives the red light (assembly rejected).

The inspection program chains four tools:

1. **Pinpoint Pattern** — locates a trained model of the part inside a region of
   interest, tolerant to position changes; anchors the ROI to the piece center.
2. **Contrast – Multiple ROI** — measures the grayscale pixel area inside/outside
   the user-defined range across several regions.
3. **Pass/Fail** — combines the tool results into a single accept/reject verdict.
4. **Discrete Output** — drives the physical outputs read by the PLC, deciding
   which stack light turns on.

![Inspection software](images/inspection-software.png)

The inspection takes **0.25 s** per check and enforces the ≤ 2 min assembly-time
target per station: the operator decides when to trigger it from the HMI, so it
adapts to the actual assembly pace instead of blocking the flow.

## 2. Vision-guided pick (TCP/IP)

The mini-challenge: pick pieces arriving on the conveyor **wherever and however
rotated they arrive**, using the camera to locate them. This requires object
detection, coordinate translation, gripper rotation compensation and TCP/IP
communication — all in Python.

![Cell connections](images/vision-cell-connections.png)

### Camera side

Task chain in the Datalogic software: shutter-speed calibration → **Pinpoint
Pattern Find** (detect the trained piece pattern) → **Blob** (segment the object)
→ **Line Find** (piece contour/orientation) → **String Build** + **TCP/IP Out**
(compose `"x y r"` and serve it over the network, e.g. payload `452.535.0` on
port 20000).

![Camera programming](images/camera-programming.png)

### Robot side ([`src/vision_guided_pick.py`](../src/vision_guided_pick.py))

1. `receive_CAMdata()` opens a TCP socket to the camera server, sends
   `cmd Online` + `cmd trigger`, reads 24 bytes, splits the payload into
   `x`, `y` (pixels) and `r` (degrees). A `0,0` reading aborts with *"Por favor
   colocar la pieza de manera apropiada."*
2. `move_piece(x_px, y_px, r)` converts pixels to millimetres with the measured
   scale **42 mm / 466 px**, subtracts the camera-origin offset (874, 379 px),
   maps the difference into the robot's base frame
   (`x_new = -449.2 - diff_y`, `y_new = 656.1 + diff_x`) and compensates the
   gripper rotation with `r_new = 1.9° + r`.
3. The main routine grips the located piece and palletizes it; a `contador`
   variable tracks which of the four pallet slots receives the piece. The cycle
   ran four times, one per piece on the conveyor.

The program started as a UFACTORY Studio Blockly export
(![Blockly program](images/blockly-program.png)) and was hand-extended with the
socket client and the coordinate math.

**Result video:** https://youtu.be/lyrSYIsIt5w

## Transcription notes

`vision_guided_pick.py` was reconstructed from the report's code screenshots. The
right edge of two figures is cut off in the original PDF; the truncated argument
tails were completed with the standard signature that UFACTORY Studio's Blockly
export generates (`radius=-1.0, wait=True`), and the un-shown scaffold (robot
connection, `params` dict) follows that same template. Every reconstructed region
is marked with a `# [reconstructed]` comment in the source. The report only shows
the palletizing branch for `contador == 1`; the remaining three branches existed
in the original but are not reproduced. Note also that the screenshots show
`HOST = "192.168.1.204"` (the robot's IP) while the report text quotes the camera
server at `192.168.1.130:20000` — transcribed as shown, discrepancy preserved.
