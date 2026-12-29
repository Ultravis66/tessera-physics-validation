# Flow between two cylinders, the inner one turning

The ring between a turning inner cylinder (radius 0.5 m, 0.5 m/s) and a resting outer one (1 m) is filled with a viscous fluid.
The velocity follows u = A r + B / r exactly, and so does the torque. The same answer must come from a turning wall, from a rotating frame of
reference (MRF) and from a mesh of which the inner part turns.

[All cases](../../README.md)

## Result

**wall**: the inner wall turns, the mesh stands still

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| torque_per_m | 0.10472 | N m/m | 0.1057 | +0.92 % | 0.1049 | +0.22 % | 2 % |
| u_theta_rms | 0 | m/s | 0.00369 | +0.0037 m/s | 0.003904 | +0.0039 m/s | 0.005 m/s |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 3664 | 0.915 | 1299 | - | 1 core, 7 s | steady (+0.009 MB per 100 steps) | - |
| cut | pass | 3752 | 3.12 | 1515 | - | 1 core, 20 s | steady (-0.015 MB per 100 steps) | - |

**frame**: one rotating frame for all cells (steady), the inner wall turns with it, the outer stands still

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| torque_per_m | 0.10472 | N m/m | 0.1056 | +0.88 % | 0.1049 | +0.19 % | 2 % |
| u_theta_rms | 0 | m/s | 0.003609 | +0.0036 m/s | 0.003901 | +0.0039 m/s | 0.005 m/s |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 3664 | 0.915 | 1251 | - | 1 core, 7 s | steady (-0.045 MB per 100 steps) | - |
| cut | pass | 3752 | 3.12 | 1541 | - | 1 core, 20 s | steady (-0.039 MB per 100 steps) | - |

**sliding**: the inner part of the mesh (up to 0.75 m) turns with the wall, transient, two meshes joined at a ring

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| torque_per_m | 0.10472 | N m/m | 0.1054 | +0.64 % | 0.1052 | +0.46 % | 2 % |
| u_theta_rms | 0 | m/s | 0.003605 | +0.0036 m/s | 0.004243 | +0.0042 m/s | 0.005 m/s |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 6560 | 1.37 | 1200 | - | 4 cores, 173 s | steady (+0.084 MB per 100 steps) | - |
| cut | pass | 19678 | 3.46 | 1200 | - | 4 cores, 395 s | steady (-0.27 MB per 100 steps) | - |

![results against the reference](figure.png)

Velocity round the axis over the radius: exact solution (black), all runs. The curves lie on each other.

## What to know

The velocity error is taken over all cells. A first evaluation along eight lines gave 1.7 % for the sliding mesh with cut cells: one point of the
lines lies on the sliding ring, and there the picture tool's values at the mesh points are wrong (dark spots on the ring in the flow picture). The cell values are right.
The first sliding runs used time steps up to 0.07 s and the first-order scheme (Euler) and gave 7 to 8 % too much torque; with 0.01 s and the second-order scheme the error is below 1 %.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_wall_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_wall_cut.png)

The flow, snapped

![flow snapped](flow_wall_snapped.png)

The flow, cut cells

![flow cut](flow_wall_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | laminar, rotating wall; the same again with MRF and with a sliding mesh |
| Solver module | incompressibleFluid |
| Mesh | cells 0.025 m, 20 across the gap; one cell thick (a slab first, then flattened); the sliding mesh is a slab of 3D cells |
| Fluid and model | laminar, rho 1, nu 0.025 (Re of the gap 10, below the first instability at about 68) |
| Boundaries | inner: wall, rotating about z at 9.5493 rpm; outer: wall at rest; sides: symmetry |
| Start | at rest |
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.05 % over 300 iterations) or residual 1e-6 |
| End | steady |

Not possible in the GUI, done by hand: one cell thick mesh from the slab: tools/solver/flatten.py (flat), no button in the GUI

## Reference

own calculation, refs/references.py; textbook: Schlichting, Boundary-Layer Theory, exact solutions

Why this tolerance: second order, 20 cells across the gap: below 1 % expected; the facets of the circle (128) cost 0.04 %

Data: [couette_annulus.csv](../../references/data/couette_annulus.csv)

Run with Tessera 66e8578e, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run couette_annulus`. Set-ups without the mesh: `setup/`.
