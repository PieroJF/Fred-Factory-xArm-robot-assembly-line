# Station Design — Mechanical Engineering & Process

> Part of [FrED Factory — Station 1](../README.md). This page covers the physical
> design of the workcell: end-of-arm tooling, fixtures, storage, layout, process
> engineering and the digital twin.

## Context: what is FrED?

FrED (Fiber Extrusion Device) is a low-cost, reconfigurable fiber-extrusion machine
developed at MIT and used as a teaching platform for advanced manufacturing. The
challenge of the course was to design a semi-autonomous production line able to
assemble a complete FrED unit, improving efficiency and cost against the manual
baseline. **Station 1** — this project — assembles the structural base of the
device: three aluminium profiles, an MDF base plate and six PLA holders with their
TPU swivel locks.

## Part nomenclature

| Part ID | Name | Quantity |
|---|---|---|
| ST-1 | Aluminium profile 29.2 cm (20×40 mm) | 2 |
| ST-2 | Aluminium profile 17 cm (20×40 mm) | 1 |
| ST-10 | MDF base plate | 1 |
| ST-12 | PLA holder | 6 |
| SW-3 | TPU swivel lock for ST-12 | 6 |

## Custom pneumatic gripper

The end-of-arm tool was designed from scratch for this application. The jaw has
three grip levels: a wider upper section sized for the MDF plate (ST-10), a lower
section for the ST-12 holders and SW-3 swivels, and a third level so the same
gripper can hold the PLA holders without re-tooling. It is actuated with the
station's compressed-air lines.

| CAD | Technical drawing |
|---|---|
| ![Gripper CAD](images/gripper-cad.png) | ![Gripper drawing](images/gripper-drawing.png) |

Building the gripper was the hardest part of the project: air leaks, sealing
problems and insufficient grip force required several design iterations before it
performed reliably.

## Fixtures and storage

Purpose-built fixtures guarantee repeatable part positions — a hard requirement
when the robot plays back taught joint positions.

| Element | Purpose |
|---|---|
| Holder fixture | Presents the six ST-12 grip pieces to the robot on the conveyor |
| Lock system (SW-3) | 3D-printed T-lock that joins ST-12 holders to the profiles |
| Base fixture | Locates the profile skeleton during assembly |
| Profile fixture + storage unit | Stores and presents the 40×20 aluminium profiles |

| | |
|---|---|
| ![Holder fixture CAD](images/holder-fixture-cad.png) | ![Holder fixture drawing](images/holder-fixture-drawing.png) |
| ![Lock system CAD](images/lock-system-cad.png) | ![Lock drawing](images/lock-system-drawing.png) |
| ![Base fixture](images/base-fixture-cad.png) | ![Storage unit](images/storage-unit-cad.png) |
| ![Profile fixture](images/profile-fixture-cad.png) | ![Profile fixture drawing](images/profile-fixture-drawing.png) |

## Station layout

The profile storage sits directly in front of the robot to minimize travel; the
ST-12 grip pieces arrive over the conveyor; computer and HMI sit at the
operator's corner.

![Layout diagram](images/station-layout.png)

![Station photo](images/station-photo.png)

![Station close-up](images/station-photo-closeup.png)

## Assembly sequence (operator + robot)

**Phase A — skeleton assembly (robot):**
1. Pick first ST-1 profile → place on the right side of the base fixture
2. Return to safe position → pick second ST-1 → place on the left side
3. Return to safe position → pick ST-2 → place at the top-center
4. Pick the MDF plate (ST-10) → lay it over the profiles for the operator to seat it

**Phase B — holders (robot + operator):**
The robot picks the six SW-3 grip pieces one by one from the holder fixture
(lower-left, lower-center, lower-right, upper-right, upper-center, upper-left) and
stages each one next to the assembly, where the operator inserts it.

**Vision — final inspection (robot + camera + PLC):**
On the HMI *Inspection* button, the robot sweeps the six PLA-holder locations; at
each one it hand-shakes with the Datalogic camera, which checks the holder is
correctly placed (see [vision-system.md](vision-system.md)).

## Operation times (measured)

| Operation | Time |
|---|---|
| Transport & placement of ST-1 in fixture | 29.62 s |
| Transport & placement of ST-2 in fixture | 25.42 s |
| Placement of ST-10 over ST-12 | 0.21 min |
| Assembly of ST-12 pieces | 1.12 min |
| Insertion of SW-3 pieces | 1.18 min |
| Inspection | 0.25 s |

The measured full-cycle evidence is in [`sample-output/output.txt`](../sample-output/output.txt):
Phase A 125.9 s, Phase B 118.7 s, full run (including operator wait states) 503.3 s.
The station met the 2-minute-per-station assembly target set for the line.

## Process Operations Diagram

![DOP](images/process-operations-diagram.png)

## Final workbench design

| 3D station model | Workbench drawing |
|---|---|
| ![Station 3D](images/station-3d.png) | ![Workbench drawing](images/workbench-drawing.png) |

## Digital twin — Siemens Plant Simulation

A digital twin of the station was built in Plant Simulation to analyze material
flow and station performance before/alongside physical operation.

![Plant Simulation statistics](images/plant-simulation-stats.png)

Key simulation results: **245 finished units** processed in the simulated window,
**41 TPH** throughput, **81.45 % value-added** portion of the part lifetime.

## Videos

- Station operating (full assembly + inspection): https://youtu.be/r6A4-Nst3AQ
- Vision-guided pick mini-challenge: https://youtu.be/lyrSYIsIt5w
