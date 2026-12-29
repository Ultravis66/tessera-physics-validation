# Sloshing in a round tank

Water stands 0.1 m deep in a round tank of radius 0.1 m. Gravity is tilted by 2 degrees at the start, so the water swings about its new rest position. The period of
the first mode follows from potential theory; the volume of water must stay the same.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| period | 0.47943 | s | 0.479 | -0.08 % | 0.4793 | -0.04 % | 2 % |
| volume_change | 0 | - | 2.656e-06 | +2.7e-06  | 1.861e-06 | +1.9e-06  | 0.0001  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 44384 | 1.3 | 594 | 0.0012 s | 4 cores, 64 s | steady (-0.17 MB per 100 steps) | -2.7e-06 (liquid) |
| cut | pass | 53178 | 2.45 | 1164 | 0.00078 s | 4 cores, 163 s | steady (-0.36 MB per 100 steps) | -1.9e-06 (liquid) |

- snapped, damping rate (1/s): 0.044578

- cut, damping rate (1/s): 0.038479

![results against the reference](figure.png)

Force of the water on the round wall, sideways, less its mean; black: the period of the theory.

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
| Physics | two fluids with a free surface: gravity waves |
| Solver module | incompressibleVoF |
| Mesh | 3D, cells 5 mm, no layers |
| Fluid and model | water and air, laminar, sigma 0 |
| Boundaries | wall and bottom: slip; top: open to the air |
| Start | water region: box from z = 0 to 0.1 (a level surface); gravity turned by 2 degrees: (0.3424, 0, -9.8040): the water then swings about its tilted rest position |
| Numerics | transient, Euler, interface Courant number 0.3 |
| End | 2.5 s (5 periods) |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (linear potential theory: omega^2 = g k tanh(k h), k = 1.8412/R)

Why this tolerance: small swing (3.5 mm at the wall): nonlinear part below 0.5 %

Run with Tessera 66e8578e, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run sloshing_cylinder`. Set-ups without the mesh: `setup/`.
