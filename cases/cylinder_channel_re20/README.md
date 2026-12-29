# Cylinder in a channel, Re 20

A cylinder of 0.1 m stands a little off the middle of a channel 0.41 m high; the inflow is a parabola with a mean speed of 0.2 m/s. The flow is
laminar and steady. Drag, the very small lift and the pressure difference between front and back are known to many digits.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cd | 5.5795 | - | 5.577 | -0.05 % | 5.575 | -0.08 % | 2 % |
| Cl | 0.010619 | - | 0.01009 | -5.02 % | 0.01238 | +16.56 % | 20 % |
| dp_front_rear | 0.11752 | Pa | 0.1173 | -0.23 % | 0.1172 | -0.25 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 38422 | 0.559 | 1269 | - | 4 cores, 62 s | steady (-0.56 MB per 100 steps) | 0 |
| cut | pass | 37889 | 3.32 | 1190 | - | 4 cores, 53 s | steady (-0.34 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Pressure along the cylinder, from the front (0 degrees) over the top (90) to the back (180) and round the lower side; black: the reference pressure difference between front and back, drawn from the value at the front of the snapped run.

## What to know

The lift is only 0.2 % of the drag: it comes from the cylinder standing 5 mm off the middle. With 1.6 mm cells on the cylinder (half as fine) the cut mesh gave
Cd 5.576 (-0.1 %), pressure difference -0.4 % and lift 0.0135 (+27 %, a miss); the snapped mesh Cd +0.1 %, pressure difference -0.9 %, lift +7 %.
The pressure on the wall jumps up and down between neighbouring faces where the wall lies askew to the grid. It hardly touches the forces. Largest jump: 0.010 Pa snapped and 0.020 Pa cut,
of 0.13 Pa in all. On the cut mesh it sits at 45 degrees, where the tool that makes the flat mesh had joined 31 small cells above the layers into uneven ones. An earlier cut run was meant to have layers
but had none (the height of the first layer was missing, and the mesher then makes none); it gave Cd -0.1 %, lift -0.4 % and pressure difference -0.5 %. So the layers do not make this case better.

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
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.05 % over 300 iterations) or residual 1e-6 |
| End | steady |

Not possible in the GUI, done by hand: 0/U: parabolic velocity over the inlet (OpenFOAM: fixedProfile); one cell thick mesh from the slab: tools/solver/flatten.py (flat), no button in the GUI

## Reference

M. Schaefer, S. Turek, Benchmark computations of laminar flow around a cylinder, 1996; high-order values on the FEATFLOW page "DFG 2D-1" of TU Dortmund (read 2026-12-29): wwwold.mathematik.tu-dortmund.de/~featflow/en/benchmarks/cfdbenchmarking/flow/dfg_benchmark1_re20.html

Why this tolerance: the reference is exact for our purpose; 40 cells on the diameter give 1 to 2 %

Run with Tessera 66e8578e with changes in flatten.py, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run cylinder_channel_re20`. Set-ups without the mesh: `setup/`.
