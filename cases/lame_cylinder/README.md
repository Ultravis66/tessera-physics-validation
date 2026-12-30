# Thick pipe under pressure; the same with a hot inside

A steel pipe (radius 0.1 m inside, 0.2 m outside) that cannot get longer. Once with 100 bar inside, once without pressure but 100 K hotter inside than outside.
Hoop stress and widening follow the formulas of Lame, the thermal stress those of Timoshenko and Goodier.

[All cases](../../README.md)

## Result

**pressure**: 100 bar inside, cells 2.5 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sigma_theta_inner | 1.6667e+07 | Pa | 1.662e+07 | -0.27 % | 1.639e+07 | -1.64 % | 3 % |
| u_r_inner | 9.5333e-06 | m | 9.531e-06 | -0.02 % | 9.531e-06 | -0.03 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 3635 | 0.864 | 3317 | - | 1 core, 7 s | too short | - |
| cut | pass | 3790 | 3.05 | 2896 | - | 1 core, 8 s | steady (+0 MB per 100 steps) | - |

- snapped, largest difference of a cell from the formula (MPa): 0.72275

- cut, largest difference of a cell from the formula (MPa): 0.62683

**thermal**: inside 400 K, outside 300 K, no pressure, cells 2.5 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sigma_theta_inner_thermal | -2.0982e+08 | Pa | -2.088e+08 | +0.49 % | -2.057e+08 | +1.95 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 3635 | 0.864 | 1030 | - | 1 core, 7 s | too short | - |
| cut | pass | 3790 | 3.05 | 971 | - | 1 core, 8 s | too short | - |

- snapped, largest difference of a cell from the formula (MPa): 6.6563

- cut, largest difference of a cell from the formula (MPa): 6.676

**pressure, coarse mesh**: 100 bar inside, cells 5 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sigma_theta_inner | 1.6667e+07 | Pa | 1.667e+07 | +0.02 % | 1.612e+07 | -3.29 % | 3 % |
| u_r_inner | 9.5333e-06 | m | 9.532e-06 | -0.02 % | 9.524e-06 | -0.09 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 878 | 0.914 | 13914 | - | 1 core, 7 s | steady (+0 MB per 100 steps) | - |
| cut | too coarse | 947 | 3.07 | 13155 | - | 1 core, 7 s | steady (-0 MB per 100 steps) | - |

- snapped, largest difference of a cell from the formula (MPa): 0.49283

- cut, largest difference of a cell from the formula (MPa): 1.2492

**thermal, coarse mesh**: the hot inside, cells 5 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sigma_theta_inner_thermal | -2.0982e+08 | Pa | -2.084e+08 | +0.67 % | -2.013e+08 | +4.04 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 878 | 0.914 | 2412 | - | 1 core, 7 s | steady (-0 MB per 100 steps) | - |
| cut | pass | 947 | 3.07 | 2046 | - | 1 core, 7 s | steady (-0 MB per 100 steps) | - |

- snapped, largest difference of a cell from the formula (MPa): 9.558

- cut, largest difference of a cell from the formula (MPa): 14.255

![results against the reference](figure.png)

Hoop stress through the wall: under pressure (left) and with the hot inside (right).

## What to know

**Cut cells need 2.5 mm cells here (40 through the wall).** With 5 mm the hoop stress at the bore came out 3.3 % too low, outside the tolerance of 3 %; with cells half as large it is 1.6 %. Snapped cells pass with both. The tolerance was fixed before any run and was not changed; the coarse runs stay below as a mesh study.

| mesh | cells | hoop stress, 100 bar | hoop stress, hot inside |
|---|---|---|---|
| cut cells, 5 mm | 947 | -3.3 %, too coarse | +4.0 % |
| cut cells, 2.5 mm | 3,790 | -1.6 % | +2.0 % |
| snapped, 5 mm | 878 | +0.02 % | +0.7 % |
| snapped, 2.5 mm | 3,635 | -0.3 % | +0.5 % |

**Where the error sits.** In the row of cells at the bore: on the coarse cut mesh their hoop stress is up to 1.3 MPa too low (thermal: up to 14 MPa too weak); the cells further in and the widening of the bore are right.
Cut cells at a curved wall give a stress there of first order only, snapped cells do better. For peak stresses at a wall take snapped cells, or smaller cut ones.

A quarter is meshed because nothing would hold a whole ring in its place. The hoop stress at the bore is carried on to the wall by a curve of second order through the first four cells.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_pressureFine_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_pressureFine_cut.png)

The flow, snapped

![flow snapped](flow_pressureFine_snapped.png)

The flow, cut cells

![flow cut](flow_pressureFine_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | elastic stress, thermal stress |
| Solver module | solidDisplacement |
| Mesh | a quarter of the ring, one cell thick (a slab first, then flattened), cells 2.5 mm (40 through the wall); coarse mesh of the study: 5 mm (20 through the wall) |
| Fluid and model | steel, plane strain |
| Boundaries | inner: pressure 100 bar (or 400 K); outer: free (300 K); the two cuts: symmetry; plane strain |
| Start | 0 |
| Numerics | steady |
| End | residual 1e-7 |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (Lame; Timoshenko and Goodier)

Why this tolerance: cell values half a cell from the wall: carry on linearly

Data: [lame_cylinder.csv](../../references/data/lame_cylinder.csv)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run lame_cylinder`. Set-ups without the mesh: `setup/`.
