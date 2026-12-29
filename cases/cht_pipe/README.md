# Heat through a pipe wall into the flow

A glass pipe (inside radius 10 mm, wall 5 mm) is heated evenly on the outside; the heat goes through the wall into laminar flow. In the developed part the
temperature difference between the outside and the liquid is known: the logarithm law in the wall and Nusselt number 48/11 inside.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dT_outer_minus_bulk | 14.676 | K | 14.6 | -0.50 % | 14.67 | -0.02 % | 3 % |
| heat_balance | 1 | - | 1.002 | +0.15 % | 1.001 | +0.07 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 192632 | 0.856 | 1728 | - | 4 cores, 472 s | steady (-0.31 MB per 100 steps) | -1.6e-09 |
| cut | pass | 208502 | 2.59 | 1827 | - | 4 cores, 575 s | steady (-0.21 MB per 100 steps) | 0 |

- snapped, rise of the bulk temperature (K/m): 75.214

- cut, rise of the bulk temperature (K/m): 75.253

![results against the reference](figure.png)

Temperature of the outer surface and mean temperature of the liquid along the pipe, over the inlet temperature.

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
| Physics | conjugate heat transfer |
| Solver module | fluid |
| Mesh | 3D; fluid cells 1 mm with 3 wall layers; the wall is added in the GUI ("solid behind walls"), 5 cells thick, joined face to face |
| Fluid and model | fluid as pipe_heat_wall_T (kappa 0.8 W/(m K)); solid kappa 1 W/(m K) |
| Boundaries | inlet 0.001 m/s, 300 K; outside of the pipe 1000 W/m2; ends of the wall insulated |
| Start | 300 K |
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.05 % over 300 iterations) or residual 1e-6 |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (Nu 48/11 inside, logarithm in the wall)

Why this tolerance: developed flow with an even flux: temperatures rise evenly along the pipe, so conduction along it changes nothing away from the ends

Run with Tessera 7dd1d240, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run cht_pipe`. Set-ups without the mesh: `setup/`.
