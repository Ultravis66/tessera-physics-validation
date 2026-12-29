# Turbulent pipe, Re 100 000: the RAS models

Water flows at 1 m/s through a smooth pipe of 0.1 m. The pressure drop of the developed flow is known from measurements (Prandtl's friction law,
friction factor 0.0180). The same meshes are run with five turbulence models, all with wall functions. The speed on the axis is reported without a verdict.

[All cases](../../README.md)

## Result

**kOmegaSST**: k-omega SST

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.01767 | -1.84 % | 0.01782 | -0.99 % | 5 % |
| u_centre_over_bulk | None | - | 1.144 | - | 1.147 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 19980 | 0.333 | 912 | - | 4 cores, 42 s | steady (-0.099 MB per 100 steps) | 0 |
| cut | pass | 24012 | 0.333 | 877 | - | 4 cores, 49 s | steady (-0.25 MB per 100 steps) | 0 |

**kEpsilon**: standard k-epsilon

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.018 | -0.00 % | 0.01795 | -0.29 % | 5 % |
| u_centre_over_bulk | None | - | 1.164 | - | 1.166 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 19980 | 0.333 | 1019 | - | 4 cores, 43 s | steady (+0.3 MB per 100 steps) | 0 |
| cut | pass | 24012 | 0.333 | 974 | - | 4 cores, 49 s | steady (+0.75 MB per 100 steps) | 0 |

**realizableKE**: realizable k-epsilon

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.01725 | -4.17 % | 0.01717 | -4.63 % | 5 % |
| u_centre_over_bulk | None | - | 1.179 | - | 1.18 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 19980 | 0.333 | 1151 | - | 4 cores, 48 s | steady (-1.1 MB per 100 steps) | 0 |
| cut | pass | 24012 | 0.333 | 1129 | - | 4 cores, 64 s | steady (+0.55 MB per 100 steps) | 0 |

**RNGkEpsilon**: RNG k-epsilon

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.01737 | -3.50 % | 0.01732 | -3.78 % | 5 % |
| u_centre_over_bulk | None | - | 1.177 | - | 1.18 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 19980 | 0.333 | 1007 | - | 4 cores, 49 s | steady (-0.062 MB per 100 steps) | 1.1e-10 |
| cut | pass | 24012 | 0.333 | 1034 | - | 4 cores, 54 s | steady (+0.79 MB per 100 steps) | 0 |

**SpalartAllmaras**: Spalart-Allmaras

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.01911 | +6.18 % **miss** | 0.0191 | +6.09 % **miss** | 5 % |
| u_centre_over_bulk | None | - | 1.164 | - | 1.168 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 19980 | 0.333 | 903 | - | 4 cores, 38 s | steady (-1.7 MB per 100 steps) | 0 |
| cut | **miss** | 24012 | 0.333 | 938 | - | 4 cores, 42 s | steady (-0.3 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Friction factor of each model against the friction law (black) with the tolerance of 5 % (grey).

## What to know

The section of the pipe is a rectangle in the wedge, so the wall runs along the grid: the cut mesh differs from the snapped one only by the layers (offset layers against the planner) and by sliced cells at the axis.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_kOmegaSST_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_kOmegaSST_cut.png)

The flow, snapped

![flow snapped](flow_kOmegaSST_snapped.png)

The flow, cut cells

![flow cut](flow_kOmegaSST_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) |
| Solver module | incompressibleFluid |
| Mesh | wedge of 2 degrees, one cell thick, 10 m long; cells 5 mm (10 over the radius) with 2 wall layers, first cell 1.7 mm (centre at y+ 40) |
| Fluid and model | water, 1.002 m/s |
| Boundaries | inlet: velocity, 5 %, 7 mm; outlet: pressure; wall: wall functions, first cell centre y+ 40 |
| Start | inflow |
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.05 % over 300 iterations) or residual 1e-6 |
| End | steady |

Not possible in the GUI, done by hand: one cell thick mesh from the slab: tools/solver/flatten.py (round), no button in the GUI

## Reference

Prandtl-Karman friction law for smooth pipes, 1/sqrt(f) = 2 log10(Re sqrt f) - 0.8; S. E. Haaland, J. Fluids Eng. 105 (1983) 89 gives the same within 1 %

Why this tolerance: the law itself is good to about 2 %; wall functions 3 to 5 %

Run with Tessera 66e8578e, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run pipe_turbulent_models`. Set-ups without the mesh: `setup/`.
