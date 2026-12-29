# Liquid metal in a magnetic field

A conducting liquid flows between two insulating plates, a magnetic field stands square to them (Hartmann number 20). The field brakes the middle and leaves only thin layers at the walls:
the speed in the middle is 1.053 times the mean, where it is 1.5 times without the field.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| u_centre/u_mean | 1.0526 | - | 1.043 | -0.91 % | 1.043 | -0.92 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 5544 | 0.082 | 800 | - | 1 core, 21 s | too short | - |
| cut | pass | 5829 | 0.0607 | 800 | - | 1 core, 21 s | too short | - |

- snapped, mean speed 15 m behind the inlet (m/s), 1 comes in: 1.0

- snapped, change of the speed on the axis from 10 to 15 m (%): -0.00026288

- cut, mean speed 15 m behind the inlet (m/s), 1 comes in: 1.0

- cut, change of the speed on the axis from 10 to 15 m (%): 0.0

![results against the reference](figure.png)

Speed over the gap 15 m behind the inlet.

## What to know

mhdFoam is a solver of its own without a form in the GUI: its files (those of OpenFOAM's tutorial "hartmann", with the patches of this mesh) are typed into the file editor and it is started with
"Run a program..." (Mesh tab).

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
| Physics | magnetohydrodynamics |
| Solver module | mhdFoam |
| Mesh | one cell thick (a slab first, then flattened); 20 x 2 m, cells 0.1 m and 5 wall layers, the first 8 mm, growth 1.3 |
| Fluid and model | Hartmann number 20 |
| Boundaries | inlet: 1 m/s, even; outlet: pressure 0; plates: wall, field 20 T square to them |
| Start | - |
| Numerics | mhdFoam, linear, Euler in time to a steady state (2 s, step 2.5 ms) |
| End | steady |

Not possible in the GUI, done by hand: the case files of mhdFoam, written in the file editor (stand-alone solvers have no form)

## Reference

own calculation, refs/references.py (J. Hartmann 1937)

Why this tolerance: wall layer 1/20 of the half width: 4 layers

Data: [hartmann.csv](../../references/data/hartmann.csv)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run hartmann`. Set-ups without the mesh: `setup/`.
