# Mach 5 on a wedge of 15 degrees

Air at Mach 5 meets a ramp of 15 degrees. A straight oblique shock starts at the corner; its angle, the pressure behind it and the Mach number
there follow exactly from the shock relations.

[All cases](../../README.md)

## Result

**central**: the central flux of Kurganov (OpenFOAM's shockFluid)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| p2_over_p1 | 4.7808 | - | 4.783 | +0.04 % | 4.778 | -0.06 % | 1 % |
| shock_angle | 24.322 | deg | 24.3 | -0.08 % | 24.29 | -0.13 % | 1 % |
| M2 | 3.504 | - | 3.497 | -0.19 % | 3.488 | -0.46 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 20653 | 0.707 | 4185 | - | 2 cores, 74 s | steady (-0.032 MB per 100 steps) | 2.3e-05 |
| cut | pass | 21224 | 3 | 2796 | - | 2 cores, 58 s | steady (+0.023 MB per 100 steps) | 0.00011 |

**ausm**: the AUSM+-up flux (Tessera's add-on densityFluid)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| p2_over_p1 | 4.7808 | - | 4.78 | -0.02 % | 4.776 | -0.09 % | 1 % |
| shock_angle | 24.322 | deg | 24.27 | -0.21 % | 24.26 | -0.24 % | 1 % |
| M2 | 3.504 | - | 3.496 | -0.22 % | 3.486 | -0.51 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 20653 | 0.707 | 3422 | - | 2 cores, 120 s | steady (-0.042 MB per 100 steps) | 6.3e-07 |
| cut | pass | 21224 | 3 | 3196 | - | 2 cores, 120 s | steady (-0.061 MB per 100 steps) | 8.1e-08 |

![results against the reference](figure.png)

Pressure along a vertical line at x = 0.8 m, from the ramp up through the shock, over the pressure of the stream.

## What to know

With the first setting of the GUI (stop when the watched pressure stays within 0.05 % over 300 iterations) three of the four runs stopped after 1,100 to 1,400 iterations while the shock
was still moving: angle 20.1 to 21.6 degrees, 11 to 17 % too small. The GUI now sets this test by itself for supersonic flow; the runs here use that and stop with the shock at rest.
The tolerances were not touched.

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

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (oblique-shock relations; checked with NACA Report 1135 at Mach 2)

Why this tolerance: mesh Mach 2 ramp passed at 0.1 % on such cells

Run with Tessera 7dd1d240, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run wedge_mach5`. Set-ups without the mesh: `setup/`.
