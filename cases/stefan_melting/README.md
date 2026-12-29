# Melting front in a block

A block of ice-like material sits at its melting temperature. One end is suddenly held 10 K warmer. A front between liquid and solid moves into the block, fast at first, then slower and slower,
because the heat has to cross the liquid that is already there. Its position has an exact solution (Stefan and Neumann): 11.1 mm after 1000 s.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| front(1000 s) | 0.011111 | m | 0.01112 | +0.05 % | 0.01112 | +0.12 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 1152 | 0.805 | 10000 | - | 1 core, 23 s | steady (-0.003 MB per 100 steps) | - |
| cut | pass | 1188 | 2.96 | 10000 | - | 1 core, 24 s | steady (+0 MB per 100 steps) | - |

- snapped, largest difference from the exact front at the saved times (mm): 0.006

- cut, largest difference from the exact front at the saved times (mm): 0.014

![results against the reference](figure.png)

Distance of the front from the warm end; black: exact.

## What to know

The GUI offers freezing and melting only for the free-surface flow with compression. Here the source comes from its list "Any OpenFOAM model" (Source or model of the flow, solidificationMelting).
The strip is turned so that the warm end and the front lie askew to the grid. A one-dimensional problem needs no round body.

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
| Physics | melting and solidification |
| Solver module | fluid |
| Mesh | strip of 30 x 10 mm turned by 20 degrees against the grid, one cell thick, no wall layers |
| Fluid and model | kappa 0.6, rho 1000, Cp 4200, latent heat 84 kJ/kg, no gravity |
| Boundaries | one end: 10 K above the melting temperature; all other walls: no heat; no gravity, so the melt stands still |
| Start | solid at the melting temperature |
| Numerics | transient, step 0.1 s, flow "Compressible gas (with energy)" with the density set to constant, melting by OpenFOAM's source solidificationMelting (enthalpy method) |
| End | 1000 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (Stefan/Neumann solution)

Why this tolerance: enthalpy method: steps of one cell (0.5 mm of 11 mm)

Data: [stefan_melting.csv](../../references/data/stefan_melting.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run stefan_melting`. Set-ups without the mesh: `setup/`.
