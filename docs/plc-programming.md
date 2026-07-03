# PLC & HMI Programming — Siemens

> Part of [FrED Factory — Station 1](../README.md). The PLC coordinates conveyor,
> photoelectric sensor, stack lights, camera and robot; the Siemens SIMATIC HMI
> gives the operator start/inspection control and live process status.

## Role in the cell

A fixture with six SW-3 grip pieces travels on the conveyor. When the operator
presses **Start** and the photoelectric sensor detects the fixture, the PLC stops
the conveyor and signals the robot to begin its pick & place routine. From there
the PLC tracks each stage of the process and drives the HMI status lamps and the
red/green stack lights, including the camera-driven pass/fail result of the final
inspection.

## Ladder logic (7 networks)

### Network 1 — conveyor start & seal-in

`Start` (HMI button, %M0.1) energizes `CONVEYOR` (%Q0.0); the output's own contact
seals the rung in, keeping the belt running until the normally-closed `SENSOR`
(%I0.7) contact breaks it when the fixture arrives.

![Network 1](images/plc-network-1.png)

### Network 2 — inspection pass light

`pass_inspect` (%I0.5, camera discrete output) turns on the station's green light
`LUZVERDE` (%Q0.3).

![Network 2](images/plc-network-2.png)

### Network 3 — part detected → robot start

`SENSOR` (%I0.7) energizes `LUZROJA` (%Q0.1, red light: cycle in progress) and
`ROBOT` (%Q0.5), the output wired to the robot's CI1 that launches the assembly
routine.

![Network 3](images/plc-network-3.png)

### Network 4 — inspection order

`Inspection` (HMI button, %M0.2) energizes `robot2` (%Q0.4 → robot CI2, starts the
inspection sweep) and `inspectionled` (%M0.5, HMI lamp "Inspection rutine").

![Network 4](images/plc-network-4.png)

### Network 5 — "profiles" status lamp

`ROBOT` (%Q0.5) sets the `profiles` memory (%M0.3) with a seal-in contact — the
HMI lamp that indicates the skeleton assembly has started stays on for the rest of
the process.

![Network 5](images/plc-network-5.png)

### Network 6 — "holders" status lamp

`inputrobot` (%I0.2, robot CO3) sets `holders` (%M0.4) with seal-in: the PLA-holder
pick & place stage has started.

![Network 6](images/plc-network-6.png)

### Network 7 — "final" status lamp

`inputrobo2` (%I0.3, robot CO7) sets `final` (%M0.6) with seal-in: the station
cycle completed successfully.

![Network 7](images/plc-network-7.png)

## I/O tag table

| Name | Address | Definition |
|---|---|---|
| inputRobot3 | %I0.1 | Input from robot |
| inputRobot | %I0.2 | Input from robot (Phase A done, CO3) |
| inputRobo2 | %I0.3 | Input from robot (inspection done, CO7) |
| pass_inspect | %I0.5 | Input from camera (inspection PASS) |
| boton | %I0.6 | 24 V push button |
| Sensor | %I0.7 | 24 V PNP photoelectric proximity sensor |
| Conveyor | %Q0.0 | 24 V conveyor belt |
| LuzRoja | %Q0.1 | Red station light |
| LuzVerde | %Q0.3 | Green station light |
| robot2 | %Q0.4 | Orders robot to start inspection routine |
| Robot | %Q0.5 | Orders robot to start assembly routine |
| Start | %M0.1 | HMI Start button memory |
| Inspection | %M0.2 | HMI Inspection button memory |
| profiles | %M0.3 | HMI lamp: Profiles routine |
| holders | %M0.4 | HMI lamp: Holders routine |
| inspectionled | %M0.5 | HMI lamp: Inspection routine |
| final | %M0.6 | HMI lamp: Inspection complete |

## HMI (Siemens SIMATIC)

The touch panel shows three buttons — **Start**, **End** (interrupts and ends the
program) and **Inspection** — plus five status lamps (On/Off, Profiles rutine,
Holders rutine, Inspection rutine, Inspection complete) that light up as the PLC
memories above are set.

| Idle | Process complete |
|---|---|
| ![HMI idle](images/hmi-idle.png) | ![HMI complete](images/hmi-complete.png) |

## Electrical & signal engineering

Most devices run on 24 V DC (PLC, xArm 6, conveyor, sensor, camera, buttons) fed
from the 110 V AC supply; the computer stays on 110 V AC and the gripper is
pneumatic. PLC, robot, computer and camera share an Ethernet LAN
(192.168.1.0/24); buttons, sensor, relay and gripper are wired binary signals in
NPN or PNP configuration as listed below.

| Diagram | |
|---|---|
| ![Power distribution](images/power-distribution-diagram.png) | ![Communications](images/communications-diagram.png) |

![Digital signals](images/digital-signals-diagram.png)
