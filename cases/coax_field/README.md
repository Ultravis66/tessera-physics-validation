# Electric field in a coaxial cable

The inner conductor (radius 10 mm) of a cable is at 1000 V, the outer one (50 mm) at 0 V. Without charge between them the voltage falls with the logarithm of the radius; the field at the inner
conductor is 62.1 kV/m.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E_inner | 62133 | V/m | 6.209e+04 | -0.07 % | 6.211e+04 | -0.04 % | 2 % |
| phi(0.02 m)/V | 0.56932 | - | 0.5685 | -0.14 % | 0.5685 | -0.14 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 7416 | 0.909 | 1 | - | 1 core, 1 s | too short | - |
| cut | pass | 7529 | 2.67 | 1 | - | 1 core, 1 s | too short | - |

- snapped, field on single faces of the inner conductor, lowest and highest (kV/m): 61.4, 63.7

- snapped, largest error of a cell (V): 1.7478

- cut, field on single faces of the inner conductor, lowest and highest (kV/m): 58.8, 68.8

- cut, largest error of a cell (V): 1.9471

![results against the reference](figure.png)

Voltage over the radius: every cell.

## What to know

electrostaticFoam is a solver of its own without a form in the GUI: its files are typed into the file editor and it is started with "Run a program..." (Mesh tab).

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
| Physics | electrostatics |
| Solver module | electrostaticFoam |
| Mesh | one cell thick (a slab first, then flattened), cells 1 mm (63 round the inner conductor) |
| Fluid and model | no charge |
| Boundaries | inner: 1000 V; outer: 0 V |
| Start | 0 |
| Numerics | electrostaticFoam, 40 steps (the voltage equation is solved once in each; the later ones settle the correction for slanted faces) |
| End | - |

Not possible in the GUI, done by hand: the case files of electrostaticFoam, written in the file editor (stand-alone solvers have no form)

## Reference

own calculation, refs/references.py

Why this tolerance: Laplace equation

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run coax_field`. Set-ups without the mesh: `setup/`.
