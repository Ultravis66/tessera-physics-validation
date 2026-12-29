# Thick pipe under pressure; the same with a hot inside

A steel pipe (radius 0.1 m inside, 0.2 m outside) that cannot get longer. Once with 100 bar inside, once without pressure but 100 K hotter inside than outside.
Hoop stress and widening follow the formulas of Lame, the thermal stress those of Timoshenko and Goodier.

[All cases](../../README.md)

## Result

**pressure**: 100 bar inside

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sigma_theta_inner | 1.6667e+07 | Pa | 1.667e+07 | +0.01 % | 1.61e+07 | -3.41 % **miss** | 3 % |
| u_r_inner | 9.5333e-06 | m | 9.532e-06 | -0.02 % | 9.524e-06 | -0.09 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 878 | 0.914 | 13914 | - | 1 core, 7 s | steady (+0 MB per 100 steps) | - |
| cut | **miss** | 947 | 3.07 | 13155 | - | 1 core, 7 s | steady (-0 MB per 100 steps) | - |

- snapped, largest difference of a cell from the formula (MPa): 0.48455

- cut, largest difference of a cell from the formula (MPa): 1.2727

**thermal**: inside 400 K, outside 300 K, no pressure

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sigma_theta_inner_thermal | -2.0982e+08 | Pa | -2.084e+08 | +0.69 % | -2.008e+08 | +4.29 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 878 | 0.914 | 2412 | - | 1 core, 7 s | steady (-0 MB per 100 steps) | - |
| cut | pass | 947 | 3.07 | 2046 | - | 1 core, 7 s | steady (-0 MB per 100 steps) | - |

- snapped, largest difference of a cell from the formula (MPa): 9.3302

- cut, largest difference of a cell from the formula (MPa): 14.884

**pressureFine**: 100 bar inside, cells 2.5 mm: how the error shrinks with the cells

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sigma_theta_inner | 1.6667e+07 | Pa | 1.662e+07 | -0.27 % | 1.639e+07 | -1.68 % | 3 % |
| u_r_inner | 9.5333e-06 | m | 9.531e-06 | -0.02 % | 9.531e-06 | -0.03 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 3635 | 0.864 | 3317 | - | 1 core, 7 s | too short | - |
| cut | pass | 3790 | 3.05 | 2896 | - | 1 core, 8 s | steady (+0 MB per 100 steps) | - |

- snapped, largest difference of a cell from the formula (MPa): 0.72265

- cut, largest difference of a cell from the formula (MPa): 0.6333

**thermalFine**: the hot inside, cells 2.5 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sigma_theta_inner_thermal | -2.0982e+08 | Pa | -2.088e+08 | +0.50 % | -2.055e+08 | +2.04 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 3635 | 0.864 | 1030 | - | 1 core, 7 s | too short | - |
| cut | pass | 3790 | 3.05 | 971 | - | 1 core, 8 s | too short | - |

- snapped, largest difference of a cell from the formula (MPa): 6.6529

- cut, largest difference of a cell from the formula (MPa): 6.9205

![results against the reference](figure.png)

Hoop stress through the wall: under pressure (left) and with the hot inside (right).

## What to know

**Why the cut cells miss.** The error sits in the row of cells at the bore: their hoop stress is up to 1.3 MPa too low (thermal: up to 14 MPa too weak), the cells further in and the widening of the bore are right.
With cells half as large the error halves (3.4 to 1.7 %, thermal 4.3 to 2.0 %): cut cells at a curved wall give a stress there of first order only, snapped cells do better. For peak stresses at a wall take snapped cells, or smaller cut ones.

A quarter is meshed because nothing would hold a whole ring in its place. The hoop stress at the bore is carried on to the wall by a curve of second order through the first four cells.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_pressure_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_pressure_cut.png)

The flow, snapped

![flow snapped](flow_pressure_snapped.png)

The flow, cut cells

![flow cut](flow_pressure_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | elastic stress, thermal stress |
| Solver module | solidDisplacement |
| Mesh | a quarter of the ring, one cell thick (a slab first, then flattened), cells 5 mm (20 through the wall) |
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
