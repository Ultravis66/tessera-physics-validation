# Shear-thinning liquid in a pipe

A liquid that gets thinner the faster it is sheared (power law with exponent 0.5: polymer solutions, paint) is pushed through a pipe by a pressure difference.
Its profile is flatter than that of water, and the flow grows with the square of the pressure difference, so an error in the viscosity shows up doubled.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| u_mean | 0.1 | m/s | 0.1003 | +0.31 % | 0.1008 | +0.84 % | 3 % |
| u_max_over_u_mean | 1.6667 | - | 1.651 | -0.95 % | 1.654 | -0.78 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 17472 | 0.823 | 1500 | - | 2 cores, 188 s | steady (-0.28 MB per 100 steps) | -1.6e-10 |
| cut | pass | 20193 | 3.49 | 1500 | - | 2 cores, 194 s | steady (-0.25 MB per 100 steps) | 1.6e-10 |

![results against the reference](figure.png)

Speed across the middle of the pipe; black: exact profile.

## What to know

The GUI version used here has no field of its own for a viscosity that depends on the shear. The law comes from its list "Any OpenFOAM model": the stress model generalisedNewtonian and the viscosity powerLaw. The second alone is not enough: the run then stops at once.
**The largest viscosity (nuMax) must not be set far above what the flow needs.** On the axis nothing is sheared, so the law gives an endless viscosity there and nuMax decides. With 1 m2/s, 10 000 times the value near the wall, the run blew up within the first 0.2 s in both meshes. With 0.01 m2/s and nothing else changed it is the result above. The cap then acts only within 1.4 % of the radius from the axis.
First tries that are not shown: steady flow with the relaxation the GUI starts with (0.7) and nuMax 1 was still growing evenly after 4000 iterations (71 % and 79 % of the exact flow); with relaxation 0.95 it blew up. So the case marches in time now and starts at the mean speed. Steady flow with the lower cap was not tried.
With pressure given at both ends the flow is developed over the whole pipe, so one diameter of length is enough. The GUI warns that nothing drives the flow, which is not so here: the pressure difference does.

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
| Physics | non-Newtonian |
| Solver module | incompressibleFluid |
| Mesh | pipe of 20 mm diameter and 20 mm length, cells 0.8 mm (25 across), 3 wall layers with ratio 1.2 |
| Fluid and model | power law n 0.5, k 1e-3 m2/s s^-0.5, nuMin 1e-8, nuMax 1 |
| Boundaries | both ends: pressure outlet with backflow "Allow backflow", pressure difference 0.028 m2/s2 times the density; wall: no slip |
| Start | at rest |
| Numerics | transient until steady (3 s, step 2 ms), started at the mean speed, linearUpwind (GUI "balanced") |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (power-law pipe flow, Metzner and Reed 1955)

Why this tolerance: 24 cells across; the flow follows the square of the pressure drop, so errors double

Data: [pipe_power_law.csv](../../references/data/pipe_power_law.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run pipe_power_law`. Set-ups without the mesh: `setup/`.
