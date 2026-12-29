# Pipe filled with porous matter

A pipe is filled with porous matter (resistance after Darcy) and the liquid also sticks to the wall. In the middle the speed is even; near the wall it falls to zero over about a fifth of the
radius (Brinkman). Profile and flow rate are known exactly for a given pressure drop.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| u_mean | 0.01 | m/s | 0.01001 | +0.12 % | 0.01001 | +0.12 % | 2 % |
| u_max_over_u_mean | 1.4989 | - | 1.496 | -0.18 % | 1.497 | -0.14 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 61712 | 0.785 | 747 | - | 3 cores, 64 s | steady (-0.79 MB per 100 steps) | 3.2e-10 |
| cut | pass | 69597 | 2.56 | 964 | - | 3 cores, 93 s | steady (-1.8 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Speed over the diameter in the middle of the pipe.

## What to know

The porous zone is a box round the whole pipe ("Zone of cells (box)") with "Porous zone" in it: d 2.5e5 1/m2, f 0.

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
| Physics | porous medium (Darcy with wall friction) |
| Solver module | incompressibleFluid |
| Mesh | 3D pipe of 20 mm, 20 mm long; cells 0.5 mm (40 across) and 3 wall layers, the first 0.1 mm, growth 1.2 |
| Fluid and model | nu 1e-5, Darcy d 2.5e5 1/m2 everywhere |
| Boundaries | both ends: pressure outlet that lets flow in; inlet 0.778 Pa, outlet 0 Pa; wall |
| Start | at rest |
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.05 % over 300 iterations) or residual 1e-6 |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (Brinkman equation, Bessel function I0)

Why this tolerance: wall layer R/5 with 4 cells and layers

Data: [pipe_brinkman.csv](../../references/data/pipe_brinkman.csv)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run pipe_brinkman`. Set-ups without the mesh: `setup/`.
