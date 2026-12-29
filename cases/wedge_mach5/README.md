# Mach 5 on a wedge of 15 degrees

Air at Mach 5 meets a ramp of 15 degrees. A straight oblique shock starts at the corner; its angle, the pressure behind it and the Mach number
there follow exactly from the shock relations.

[All cases](../../README.md)

## Result

**central**: the central flux of Kurganov (OpenFOAM's shockFluid)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| p2_over_p1 | 4.7808 | - | 4.783 | +0.04 % | 4.778 | -0.05 % | 1 % |
| shock_angle | 24.322 | deg | 24.29 | -0.14 % | 24.31 | -0.03 % | 1 % |
| M2 | 3.504 | - | 3.498 | -0.18 % | 3.488 | -0.45 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 20653 | 0.707 | 8000 | - | 2 cores, 688 s | steady (-0.067 MB per 100 steps) | 5.7e-05 |
| cut | pass | 21224 | 3 | 8000 | - | 2 cores, 169 s | steady (-0.061 MB per 100 steps) | -7.4e-05 |

**ausm**: the AUSM+-up flux (Tessera's add-on densityFluid)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| p2_over_p1 | 4.7808 | - | 4.78 | -0.02 % | 4.776 | -0.09 % | 1 % |
| shock_angle | 24.322 | deg | 24.27 | -0.21 % | 24.26 | -0.24 % | 1 % |
| M2 | 3.504 | - | 3.496 | -0.22 % | 3.486 | -0.51 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 20653 | 0.707 | 2754 | - | 2 cores, 100 s | steady (-0.12 MB per 100 steps) | 1.6e-06 |
| cut | pass | 21224 | 3 | 2502 | - | 2 cores, 115 s | steady (+0.001 MB per 100 steps) | -3.9e-06 |

![results against the reference](figure.png)

Pressure along a vertical line at x = 0.8 m, from the ramp up through the shock, over the pressure of the stream.

## What to know

With the GUI's own setting (stop when the watched pressure stays within 0.05 % over 300 iterations) three of the four runs stopped after 1,100 to 1,400 iterations while
the shock was still moving: angle 20.1 to 21.6 degrees, 11 to 17 % too small. The runs here use a band of 0.002 % (a field in the GUI). The central flux then never stopped by itself and went on to
the 8,000 iterations allowed; the AUSM flux stopped after 2,500 to 2,800. The tolerances were not touched.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_central_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_central_cut.png)

The flow, snapped

![flow snapped](flow_central_snapped.png)

The flow, cut cells

![flow cut](flow_central_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | supersonic/hypersonic, oblique shock |
| Solver module | densityFluid, shockFluid |
| Mesh | one cell thick, cells 6.3 mm, no layers (no friction) |
| Fluid and model | air as a perfect gas, inviscid; Kurganov flux, and once AUSM+-up |
| Boundaries | inlet: supersonic, M 5, 288.15 K, 101325 Pa; outlet, top: supersonic outlet; bottom, ramp: slip |
| Start | the inflow |
| Numerics | local time stepping; second order (vanLeer), Courant 0.2 |
| End | steady mass flow |

Not possible in the GUI, done by hand: one cell thick mesh from the slab: tools/solver/flatten.py (flat), no button in the GUI

## Reference

own calculation, refs/references.py (oblique-shock relations; checked with NACA Report 1135 at Mach 2)

Why this tolerance: mesh Mach 2 ramp passed at 0.1 % on such cells

Run with Tessera 66e8578e with changes in flatten.py, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run wedge_mach5`. Set-ups without the mesh: `setup/`.
