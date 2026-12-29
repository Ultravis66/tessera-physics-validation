# Turbulent pipe, Re 100 000: the RAS models

Water flows at 1 m/s through a smooth pipe of 0.1 m. The pressure drop of the developed flow is known from measurements (Prandtl's friction law,
friction factor 0.0180). The same meshes are run with five turbulence models, all with wall functions. The speed on the axis is reported without a verdict.

[All cases](../../README.md)

## Result

**kOmegaSST**: k-omega SST

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.01767 | -1.84 % | 0.01782 | -0.99 % | 5 % |
| u_centre_over_bulk | - | - | 1.144 | - | 1.147 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 19980 | 0.333 | 934 | - | 4 cores, 43 s | steady (+0.52 MB per 100 steps) | 0 |
| cut | pass | 24012 | 0.333 | 965 | - | 4 cores, 43 s | steady (+0.32 MB per 100 steps) | 0 |

**kEpsilon**: standard k-epsilon

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.018 | -0.00 % | 0.01795 | -0.29 % | 5 % |
| u_centre_over_bulk | - | - | 1.164 | - | 1.166 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 19980 | 0.333 | 993 | - | 4 cores, 43 s | steady (+0.84 MB per 100 steps) | 8e-10 |
| cut | pass | 24012 | 0.333 | 1066 | - | 4 cores, 49 s | steady (-0.47 MB per 100 steps) | 0 |

**realizableKE**: realizable k-epsilon

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.01725 | -4.17 % | 0.01717 | -4.63 % | 5 % |
| u_centre_over_bulk | - | - | 1.179 | - | 1.18 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 19980 | 0.333 | 1097 | - | 4 cores, 54 s | steady (-0.21 MB per 100 steps) | 0 |
| cut | pass | 24012 | 0.333 | 1048 | - | 4 cores, 59 s | steady (-0.71 MB per 100 steps) | 0 |

**RNGkEpsilon**: RNG k-epsilon

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.01737 | -3.50 % | 0.01732 | -3.78 % | 5 % |
| u_centre_over_bulk | - | - | 1.177 | - | 1.18 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 19980 | 0.333 | 980 | - | 4 cores, 49 s | steady (-0.083 MB per 100 steps) | 1.5e-09 |
| cut | pass | 24012 | 0.333 | 964 | - | 4 cores, 54 s | steady (+0.42 MB per 100 steps) | 0 |

**SpalartAllmaras**: Spalart-Allmaras

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.01911 | +6.18 % **miss** | 0.0191 | +6.09 % **miss** | 5 % |
| u_centre_over_bulk | - | - | 1.164 | - | 1.168 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 19980 | 0.333 | 851 | - | 4 cores, 39 s | steady (-0.48 MB per 100 steps) | 0 |
| cut | **miss** | 24012 | 0.333 | 861 | - | 4 cores, 44 s | steady (+0.75 MB per 100 steps) | 0 |

**SpalartAllmarasFine**: Spalart-Allmaras, cells half as large (first cell as before), for information

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | 0.01885 | +4.70 % | 0.01902 | +5.68 % **miss** | 5 % |
| u_centre_over_bulk | - | - | 1.167 | - | 1.169 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | info | 75962 | 0.333 | 1425 | - | 4 cores, 218 s | steady (-0.94 MB per 100 steps) | 0 |
| cut | info | 84021 | 0.333 | 1424 | - | 4 cores, 265 s | LEAK? (+1.4 MB per 100 steps) | 0 |

**SpalartAllmarasFineLong**: as the one before, run on to 4,000 steps to check the memory

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| friction_factor | 0.018 | - | - | - | 0.01901 | +5.59 % **miss** | 5 % |
| u_centre_over_bulk | - | - | - | - | 1.17 | - | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cut | info | 84021 | 0.333 | 4000 | - | 4 cores, 650 s | steady (-0.52 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Friction factor of each model against the friction law (black) with the tolerance of 5 % (grey).

## What to know

The section of the pipe is a rectangle in the wedge, so the wall runs along the grid: the cut mesh differs from the snapped one only by the layers (offset layers against the planner) and by sliced cells at the axis.

Spalart-Allmaras misses by 6 % on both meshes. With cells half as large and the same height of the first cell it gives +5.7 % (cut) and +4.7 % (snapped), so the mesh is a small part of it.
An earlier run with small cells and a lower first cell gave +4.4 % (cut) and +9.9 % (snapped): with wall functions this model depends on the height of the first cell. The miss stays.

Memory: the run of Spalart-Allmaras with small cut cells was marked LEAK? (1.4 MB per 100 steps over 1,424 steps). The raw readings jump between 762 and 815 MB, but the lowest level does not rise.
The same case run on to 4,000 steps is steady (-0.5 MB per 100 steps; lowest reading 763 MB near step 1,000 and 762 MB at the end). So this was a false alarm of the test, not a leak.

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

Not possible in the GUI, done by hand: nothing.

## Reference

Prandtl-Karman friction law for smooth pipes, 1/sqrt(f) = 2 log10(Re sqrt f) - 0.8; S. E. Haaland, J. Fluids Eng. 105 (1983) 89 gives the same within 1 %

Why this tolerance: the law itself is good to about 2 %; wall functions 3 to 5 %

Run with Tessera 7dd1d240, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run pipe_turbulent_models`. Set-ups without the mesh: `setup/`.
