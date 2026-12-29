# Settling suspension

A closed column holds water with 10 % of fine solids, evenly mixed. The solids sink, and a sharp front between clear water and suspension moves down from the top.
Its speed is the sinking speed of the solids at 10 %, known from the settling law that the model is given (Kynch 1952). The case tests whether the front stays sharp and moves at the right speed.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| interface_speed | 0.0005736 | m/s | 0.0005672 | -1.11 % | 0.0005749 | +0.23 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 10184 | 1.2 | 545 | 0.0012 s | 3 cores, 24 s | steady (-0.76 MB per 100 steps) | - |
| cut | pass | 13726 | 2.9 | 762 | 0.0012 s | 3 cores, 51 s | steady (-0.23 MB per 100 steps) | - |

- snapped, solids at the end over the start: 1.00000

- cut, solids at the end over the start: 1.00000

![results against the reference](figure.png)

Height of the front (share of solids 5 %); black: exact.

## What to know

The height of the front is where the mean share of solids over a layer of 5 mm crosses 5 %, half of the start value. Its speed is the slope of a straight line through the heights saved every 10 s from 20 to 100 s; the first 20 s are left out, in which the front forms.
**The front falls at the right speed on both meshes, but it stays sharp only with cut cells.** Its width, from 9 % to 1 % of solids, is 9 to 11 mm there (two cells) from 20 to 100 s. On the snapped mesh it grows from 18 to 25 mm, and the bed at the bottom has a heap in the middle, as the pictures show.
Both runs have slow currents that the exact, one-dimensional solution does not have (a few mm/s on average, against 0.57 mm/s of the front). On the snapped mesh the cells are not all of the same height, which may set them off; that was not tested. All solids are still there at the end.
The solids gather at the bottom. How dense they get there was not compared with anything.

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
| Physics | drift flux |
| Solver module | incompressibleDriftFlux |
| Mesh | column of 100 mm diameter and 200 mm height, cells 5 mm, no wall layers |
| Fluid and model | solids 2000 in water 1000 kg/m3, share 0.1; relative velocity "simple" with a 2, Vc 1.0194e-4 s; laminar |
| Boundaries | closed all round; the side wall lets the mixture slip |
| Start | even mixture |
| Numerics | transient, flow "Settling mixture" (drift flux), law "simple" with 1 mm/s for a grain by itself and exponent 2, laminar |
| End | 100 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (G. J. Kynch 1952: the clear front falls with the settling speed of the mixture; formula of simple.C)

Why this tolerance: one-dimensional while the front is sharp

Data: [drift_settling.csv](../../references/data/drift_settling.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run drift_settling`. Set-ups without the mesh: `setup/`.
