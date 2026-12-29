# Shock tube in a round pipe

A pipe is filled with air of 1 bar on the left and 0.1 bar on the right. At the start the wall between them is gone: a shock runs to the right, an expansion to the left. After 0.6 ms
the exact solution of the Riemann problem (Sod's case) is known everywhere.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| rho_L1_error | 0 | kg/m3 | 0.003774 | +0.0038 kg/m3 | 0.0041 | +0.0041 kg/m3 | 0.01 kg/m3 |
| p_star | 30313 | Pa | 3.031e+04 | -0.02 % | 3.031e+04 | -0.01 % | 1 % |
| shock_speed | 554.08 | m/s | 553.7 | -0.07 % | 553.9 | -0.03 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 53064 | 1.2 | 547 | 1.2e-07 s | 3 cores, 36 s | steady (+0.24 MB per 100 steps) | - |
| cut | pass | 67406 | 2.34 | 1100 | 1.2e-07 s | 3 cores, 102 s | steady (-0.35 MB per 100 steps) | - |

- snapped, place of the shock at the end (m), exact 0.3324: 0.33372

- snapped, largest pressure difference across the pipe on the plateau (Pa): 29.968

- cut, place of the shock at the end (m), exact 0.3324: 0.33389

- cut, largest pressure difference across the pipe on the plateau (Pa): 42.849

![results against the reference](figure.png)

Density along the axis at 0.6 ms.

## What to know

Density and pressure are averages over the cells within 12 mm of the axis, section by section (5 mm, one cell). The step between the two gases is spread over about 10 cells, the shock over 3;
with the scheme of second order that is usual. The GUI warns that nothing drives the flow (it looks for an inlet); the run was started all the same.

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
| Physics | compressible, unsteady: shock, contact, expansion |
| Solver module | shockFluid |
| Mesh | 3D pipe of 100 mm, 1 m long, cells 5 mm (200 along the pipe), no layers |
| Fluid and model | gamma 1.4, inviscid |
| Boundaries | all walls slip |
| Start | left half 1e5 Pa and 348.31 K, right half 1e4 Pa and 278.65 K (density 1 and 0.125) |
| Numerics | transient, vanLeer, Courant 0.2 |
| End | 0.6 ms |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (exact Riemann solution; G. A. Sod, J. Comput. Phys. 27 (1978) 1)

Why this tolerance: 200 cells along the tube

Data: [sod_tube.csv](../../references/data/sod_tube.csv)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run sod_tube`. Set-ups without the mesh: `setup/`.
