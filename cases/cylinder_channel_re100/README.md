# Cylinder in a channel, Re 100: vortex street

The same channel and cylinder as at Re 20, with five times the speed (1 m/s in the mean): vortices leave the cylinder in turn from above and
below. Compared are the largest drag, the largest lift and the frequency, over the last periods.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cd_max | 3.22 | - | 3.199 | -0.65 % | 3.214 | -0.18 % | 3 % |
| Cl_max | 0.986 | - | 0.9495 | -3.70 % | 0.9646 | -2.17 % | 5 % |
| strouhal | 0.3019 | - | 0.3013 | -0.19 % | 0.3015 | -0.13 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 29634 | 0.559 | 14000 | - | 4 cores, 1530 s | steady (+0.002 MB per 100 steps) | 0 |
| cut | pass | 29789 | 1.09 | 14000 | - | 4 cores, 1269 s | steady (-0.003 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Lift coefficient over the last second, shifted so that the runs start with the same phase; black: the largest value and the period of the reference.

## What to know

An earlier run with cut cells and no wall layers gave drag +0.3 %, lift -1.0 % and frequency -0.2 %: the layers are not what makes the case work.
A first look at a run that had been stopped after 3.6 s showed the lift 10 % too low; the vortices need about 4 s to reach their full strength, so the runs go to 7 s and the last 3 s count.

The film comes from an extra run with the same mesh settings and set-up, with recording on. It gave the same drag, lift and frequency to five digits; the results on this page are those of the first run.

## Pictures

In motion, cut cells: speed over one beat of the vortices (a third of a second), about six times slower than real.

![movie](movie_cut.gif)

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
| Physics | laminar, unsteady |
| Solver module | incompressibleFluid |
| Mesh | one cell thick; cells 12.5 mm, 3.1 mm near the cylinder, 1.6 mm on it (64 over the diameter), 3 wall layers, the first 0.32 mm |
| Fluid and model | laminar, rho 1, nu 1e-3 |
| Boundaries | as re20 with 1.5 m/s in the middle (mean 1 m/s) |
| Start | the steady run, or 1 m/s along x |
| Numerics | transient, backward in time, Courant number at most 0.5; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate") |
| End | 8 s (about 24 periods); judged on the last 3 s |

Not possible in the GUI, done by hand: nothing.

## Reference

as above, page "DFG 2D-2", mesh level 6; the 1996 paper gives intervals (Cd 3.22 to 3.24, Cl 0.99 to 1.01, St 0.295 to 0.305: from memory, not opened)

Why this tolerance: published solutions spread 1 to 2 %

Run with Tessera 7dd1d240, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run cylinder_channel_re100`. Set-ups without the mesh: `setup/`.
