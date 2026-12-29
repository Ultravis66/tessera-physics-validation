# Cylinder in a channel, Re 20

A cylinder of 0.1 m stands a little off the middle of a channel 0.41 m high; the inflow is a parabola with a mean speed of 0.2 m/s. The flow is
laminar and steady. Drag, the very small lift and the pressure difference between front and back are known to many digits.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cd | 5.5795 | - | 5.563 | -0.30 % | 5.569 | -0.19 % | 2 % |
| Cl | 0.010619 | - | 0.01068 | +0.60 % | 0.01088 | +2.49 % | 20 % |
| dp_front_rear | 0.11752 | Pa | 0.1167 | -0.73 % | 0.117 | -0.44 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 38422 | 0.559 | 1200 | - | 4 cores, 39 s | steady (+0.046 MB per 100 steps) | 0 |
| cut | pass | 37919 | 2.4 | 1148 | - | 4 cores, 83 s | steady (+0.12 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Pressure along the cylinder, from the front (0 degrees) over the top (90) to the back (180) and round the lower side; black: the reference pressure difference between front and back, drawn from the value at the front of the snapped run.

## What to know

The lift is only 0.2 % of the drag: it comes from the cylinder standing 5 mm off the middle.
The first result with cut cells was Cd -0.17 %, pressure difference -0.42 % and lift +18.15 % (0.01255; inside the tolerance of 20 %, but only just). The cause was the tool that makes the flat mesh: it had joined 31 small cells above the layers
into uneven ones, and the pressure on the wall jumped by up to 0.021 Pa (of 0.146 Pa in all) between neighbouring faces near 45 degrees. That tool was mended afterwards. The numbers on this page are from a second run with the same settings and
tolerances: one joined cell, largest jump 0.008 Pa, lift +2.49 %. The snapped mesh had no joined cells; its result is the first one.
With 1.6 mm cells on the cylinder (half as fine), before the tool was mended, the cut mesh gave Cd 5.576 (-0.1 %), pressure difference -0.4 % and lift 0.0135 (+27 %, a miss); the snapped mesh Cd +0.1 %, pressure difference -0.9 %, lift +7 %.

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
| Physics | laminar, steady |
| Solver module | incompressibleFluid |
| Mesh | one cell thick; cells 12.5 mm, 3.1 mm near the cylinder, 0.8 mm on it (128 over the diameter), 3 wall layers |
| Fluid and model | laminar, rho 1, nu 1e-3 |
| Boundaries | inlet: velocity, PARABOLIC 4*0.3*y*(0.41-y)/0.41^2; outlet: pressure 0; top, bottom, cylinder: wall; sides: symmetry |
| Start | 0.2 m/s along x |
| Numerics | steady SIMPLE, stop when the monitors are steady (0.05 % over 300 iterations) or residual 1e-6; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate") |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

M. Schaefer, S. Turek, Benchmark computations of laminar flow around a cylinder, 1996; high-order values on the FEATFLOW page "DFG 2D-1" of TU Dortmund (read 2026-12-29): wwwold.mathematik.tu-dortmund.de/~featflow/en/benchmarks/cfdbenchmarking/flow/dfg_benchmark1_re20.html

Why this tolerance: the reference is exact for our purpose; 40 cells on the diameter give 1 to 2 %

Run with Tessera 7dd1d240, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run cylinder_channel_re20`. Set-ups without the mesh: `setup/`.
