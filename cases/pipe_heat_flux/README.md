# Heat transfer in a laminar pipe, even heat flux

The same liquid and pipe as in the case with a wall at a fixed temperature (Reynolds number 20, Prandtl number 5), but every part of the wall gives
100 W/m2. Far from the inlet the wall is warmer than the liquid by a fixed amount, which is the Nusselt number 48/11, and the liquid warms up by the heat given over its heat capacity.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nu_developed | 4.3636 | - | 4.393 | +0.68 % | 4.375 | +0.27 % | 2 % |
| dT_bulk | 2 | K | 1.996 | -0.20 % | 1.996 | -0.20 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 14364 | 0.333 | 1592 | - | 2 cores, 80 s | steady (-0.39 MB per 100 steps) | 0 |
| cut | pass | 16589 | 3 | 1746 | - | 2 cores, 94 s | steady (+0.36 MB per 100 steps) | -3.2e-09 |

![results against the reference](figure.png)

Wall temperature and mixed mean temperature of the liquid along the pipe; black: exact (heat balance, and 48/11 far from the inlet).

## What to know

The Heat list of a wall of a flow has "adiabatic" and "fixed temperature", no heat flux. The flux is set here with "Any OpenFOAM condition..." (externalTemperature, q = 100 W/m2),
which is a step of the GUI too.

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
| Physics | forced convection, given heat flux |
| Solver module | fluid |
| Mesh | wedge of 2 degrees, one cell thick, cells 0.5 mm (20 over the radius), no wall layers |
| Fluid and model | as pipe_heat_wall_T |
| Boundaries | inlet: 0.001 m/s (parabola), 290 K; wall: 100 W/m2 into the liquid; outlet: pressure |
| Start | 290 K |
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.001 % over 300 iterations) |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (48/11)

Why this tolerance: 20 cells across: about 1 %

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run pipe_heat_flux`. Set-ups without the mesh: `setup/`.
