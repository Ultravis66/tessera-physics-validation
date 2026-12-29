# Heat transfer in a laminar pipe, wall at a fixed temperature

Water-like liquid (Reynolds number 20, Prandtl number 5) flows through a pipe of 20 mm. The first 0.1 m of the wall is as cold as the liquid,
so the flow is fully developed where the warm wall begins; from there the mean temperature and the heat transfer follow the series of Graetz and Nusselt.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nu_developed | 3.6568 | - | 3.725 | +1.86 % | 3.724 | +1.83 % | 2 % |
| theta_bulk(z=0.1) | 0.3953 | - | 0.3893 | -1.53 % | 0.3895 | -1.46 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 17964 | 0.333 | 1184 | - | 2 cores, 64 s | steady (+0.26 MB per 100 steps) | 0 |
| cut | pass | 20496 | 3 | 1232 | - | 2 cores, 74 s | steady (+0.59 MB per 100 steps) | 0 |

**long**: run on to 2,500 steps to check the memory

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nu_developed | 3.6568 | - | 3.725 | +1.86 % | 3.724 | +1.83 % | 2 % |
| theta_bulk(z=0.1) | 0.3953 | - | 0.3893 | -1.53 % | 0.3895 | -1.46 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | info | 17964 | 0.333 | 2500 | - | 2 cores, 130 s | steady (+0.023 MB per 100 steps) | 0 |
| cut | info | 20496 | 3 | 2500 | - | 2 cores, 143 s | steady (+0.45 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Share of the starting temperature difference that is left (mixed mean) over the distance from the start of the warm wall.

## What to know

The section of the pipe is a rectangle in the wedge, so the wall runs along the grid: the cut mesh differs from the snapped one only by sliced cells of another height at the wall and the axis.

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
| Physics | forced convection |
| Solver module | fluid |
| Mesh | wedge of 2 degrees, one cell thick, cells 0.5 mm (20 over the radius), no wall layers |
| Fluid and model | compressible with constant density, laminar; rho 1000, mu 1e-3, Cp 4000, Pr 5 (Re 20, Re Pr 100) |
| Boundaries | inlet: 0.001 m/s, 290 K; wall for x < 0: 290 K; wall from x = 0: 300 K; outlet: pressure |
| Start | 290 K |
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.05 % over 300 iterations) or residual 1e-6 |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (Graetz-Nusselt series, eigenvalues by integration); same number in any heat transfer book

Why this tolerance: 20 cells across: about 1 %

Data: [graetz.csv](../../references/data/graetz.csv)

Run with Tessera 7dd1d240, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run pipe_heat_wall_T`. Set-ups without the mesh: `setup/`.
