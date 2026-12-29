# Actuator disk in a free stream

A disk of 1 m brakes the air like an ideal wind turbine: OpenFOAM's actuationDisk, induction factor 0.1. By the momentum theory of Rankine and Froude the air passes the disk at 0.9 of the
free speed and has 0.8 of it in the wake.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| u_disk/U | 0.9 | - | 0.8862 | -1.53 % | 0.8945 | -0.61 % | 2 % |
| u_wake/U | 0.8 | - | 0.8061 | +0.76 % | 0.8204 | +2.55 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 4925 | 0.558 | 877 | - | 2 cores, 18 s | steady (-0.085 MB per 100 steps) | 0 |
| cut | pass | 4834 | 3 | 3000 | - | 2 cores, 49 s | steady (+0.008 MB per 100 steps) | 0 |

- snapped, volume of the zone over that of the wedge piece: 0.99783

- cut, volume of the zone over that of the wedge piece: 1.0676

![results against the reference](figure.png)

Speed along the axis, a quarter of a radius off it; dotted: the values of the momentum theory at the disk and in the wake.

## What to know

The disk is a zone of cells (cylinder, 0.1 m thick) with the model on it. The model puts the thrust of the disk area it is told into the cells of the zone, so for a wedge the area must be that of the wedge,
2/360 of the disk: 0.004363 m2. Nothing in the GUI says so.
This is the way over OpenFOAM's list of models ("actuationDisk"), where the area is written as it is typed. The GUI also has a row "Turbine or rotor disk" that asks for the radius. From version dd0e7e62 on, that row works out by itself
which share of the disk lies in the mesh. Checked with that version: with the true radius of 0.5 m it writes the same area, 0.004363 m2, and gives the same numbers on both meshes. The results here are the first ones.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_cut.png)

The flow, snapped

![flow snapped](flow_snapped.png)

The flow, cut cells

![flow cut](flow_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | momentum source |
| Solver module | incompressibleFluid |
| Mesh | wedge of 2 degrees, one cell thick: 15 m long, 5 m radius; cells 0.2 m, 0.05 m round the disk and its wake (20 across the disk) |
| Fluid and model | air 10 m/s, k-omega SST with 0.1 % turbulence, disk diameter 1 m, 2 cells thick, a 0.1 (Cp 0.324, Ct 0.36) |
| Boundaries | inlet: 10 m/s, 0.1 % turbulence; outlet: pressure; side: slip |
| Start | 10 m/s |
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.05 % over 300 iterations) or residual 1e-6 |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (Rankine-Froude momentum theory)

Why this tolerance: blockage 1 %, about 0.3 % on the speed; the wake mixes behind 3 D

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run actuator_disk`. Set-ups without the mesh: `setup/`.
