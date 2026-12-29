# Heated square cavity

A closed square box of fluid, one side warm, the opposite side cold, the other two insulated. The fluid rises along the warm side and sinks along the cold one,
and carries more heat across than conduction alone would: the ratio is the Nusselt number. It is a classic test of buoyancy together with heat transfer (Prandtl number 0.71, Rayleigh numbers 10 000 and 100 000).

[All cases](../../README.md)

## Result

**Ra1e4**: Rayleigh number 10 000

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nu(1e4) | 2.243 | - | 2.25 | +0.29 % | 2.247 | +0.18 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 6084 | 0.0351 | 1468 | - | 2 cores, 44 s | steady (+0.006 MB per 100 steps) | - |
| cut | pass | 6492 | 1.54 | 1491 | - | 2 cores, 44 s | steady (-0.12 MB per 100 steps) | - |

- snapped, Nusselt number at the cold side: 2.2495

- snapped, highest speed (m/s): 0.0423

- cut, Nusselt number at the cold side: 2.2470

- cut, highest speed (m/s): 0.0422

**Ra1e5**: Rayleigh number 100 000

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nu(1e5) | 4.519 | - | 4.558 | +0.86 % | 4.542 | +0.50 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 6084 | 0.0351 | 1611 | - | 2 cores, 34 s | steady (+0.007 MB per 100 steps) | - |
| cut | pass | 6492 | 1.54 | 1770 | - | 2 cores, 38 s | steady (-0.007 MB per 100 steps) | - |

- snapped, Nusselt number at the cold side: 4.5578

- snapped, highest speed (m/s): 0.0467

- cut, Nusselt number at the cold side: 4.5418

- cut, highest speed (m/s): 0.0467

**turned**: Rayleigh number 100 000, box and gravity turned by 20 degrees, so that the walls cut through the grid

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nu(1e5) | 4.519 | - | 4.523 | +0.10 % | 4.545 | +0.57 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 6308 | 0.731 | 1833 | - | 2 cores, 55 s | steady (-0.026 MB per 100 steps) | - |
| cut | pass | 6370 | 2.27 | 1742 | - | 2 cores, 54 s | steady (+0.032 MB per 100 steps) | - |

- snapped, Nusselt number at the cold side: 4.5234

- snapped, highest speed (m/s): 0.0464

- cut, Nusselt number at the cold side: 4.5448

- cut, highest speed (m/s): 0.0465

![results against the reference](figure.png)

Heat flux along the warm side over that of pure conduction (local Nusselt number), from the lower to the upper end of the warm side.

## What to know

In the straight box the walls run along the grid, so cut cells and snapped cells give nearly the same mesh. The turned box is the real test of the two ways to make a mesh: the exact answer does not change with the turn.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_Ra1e4_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_Ra1e4_cut.png)

The flow, snapped

![flow snapped](flow_Ra1e4_snapped.png)

The flow, cut cells

![flow cut](flow_Ra1e4_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | buoyancy |
| Solver module | fluid |
| Mesh | slab one cell thick, cells 1/80 of the side, no wall layers |
| Fluid and model | Pr 0.71, Boussinesq-like small difference |
| Boundaries | warm and cold side: fixed temperatures 1 K apart; the other two sides: no heat; all walls: no slip; gravity along the insulated direction |
| Start | mean temperature |
| Numerics | flow "Buoyant", density linear in the temperature (Boussinesq), laminar; steady by pseudo-time marching, linearUpwind (GUI "balanced"), stop when the heat through the walls is steady (0.005 % over 300 iterations) |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

G. de Vahl Davis, Int. J. Numer. Meth. Fluids 3 (1983) 249-264; numbers read in arXiv physics/0305049, Table 1, whose own spectral values are 2.245 and 4.522

Why this tolerance: reference good to 0.1 to 0.3 %

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run cavity_convection`. Set-ups without the mesh: `setup/`.
