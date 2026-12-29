# Two gases mixing in a closed tube

The left half of a closed tube holds gas A, the right half gas B. Both have the same weight and the same properties, so nothing flows and the gases only spread into each other by diffusion.
The share of A at any place and time is a known series.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Y(x=0, 60 s) | 0.69477 | - | 0.6949 | +0.00011  | 0.698 | +0.0033  | 0.01  |
| Y_rms | 0 | - | 0.0001808 | +0.00018  | 0.001422 | +0.0014  | 0.01  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 26264 | 1.2 | 1200 | - | 3 cores, 399 s | steady (-0.06 MB per 100 steps) | - |
| cut | pass | 33853 | 2.39 | 1200 | - | 3 cores, 490 s | steady (+0.041 MB per 100 steps) | - |

![results against the reference](figure.png)

Share of gas A along the tube after 10, 30 and 60 s; black: exact.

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
| Physics | species diffusion |
| Solver module | multicomponentFluid |
| Mesh | tube of 20 mm diameter and 100 mm length, cells 1 mm, no wall layers |
| Fluid and model | two species of equal properties, D 2e-5 (Schmidt/Lewis number set for it), no reactions |
| Boundaries | all walls closed, no heat through them |
| Start | left half gas A, right half gas B |
| Numerics | transient, step 0.05 s, flow "Gas mixture" with two gases of own values, diffusion coefficient 2e-5 m2/s for each |
| End | 60 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py

Why this tolerance: diffusion only

Data: [species_tube.csv](../../references/data/species_tube.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run species_tube`. Set-ups without the mesh: `setup/`.
