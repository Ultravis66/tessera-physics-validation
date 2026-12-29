# Bubbles that merge

A closed box holds water with a thousand million bubbles of 0.1 mm in each cubic metre. Any two of them merge with the same probability, so their number falls as Smoluchowski worked out in 1916: to half after 20 s.
Nothing flows and nothing depends on the place; the case tests the size groups of the population balance and their time steps.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| N/N0(20 s) | 0.5 | - | 0.5004 | +0.09 % | 0.5004 | +0.09 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 64 | 0.00527 | 400 | - | 1 core, 26 s | steady (-0 MB per 100 steps) | - |
| cut | pass | 139 | 2.64 | 400 | - | 1 core, 57 s | steady (-0 MB per 100 steps) | - |

- snapped, bubbles per m3 at the start: 1e+09

- snapped, volume of the bubbles at the end over the start: 1.000000

- cut, bubbles per m3 at the start: 1e+09

- cut, volume of the bubbles at the end over the start: 1.000000

![results against the reference](figure.png)

Number of bubbles over the number at the start; black: exact.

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
| Physics | population balance |
| Solver module | multiphaseEuler |
| Mesh | box of 100 mm, cells 20 mm |
| Fluid and model | constant kernel 1e-10 m3/s, 1e9 drops/m3 |
| Boundaries | closed all round; no gravity |
| Start | all drops of one size |
| Numerics | transient, step 0.05 s, flow "Several phases" (two fluids), 25 bubble sizes from 0.1 to 0.4 mm, merging rate 1e-10 m3/s, no breaking |
| End | 20 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (M. von Smoluchowski 1916)

Why this tolerance: size classes: 1 to 3 %

Data: [coalescence.csv](../../references/data/coalescence.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run coalescence`. Set-ups without the mesh: `setup/`.
