# Drop of one liquid between two others

A round column of a third liquid sits on the boundary between two others. All three weigh the same and pull at each other equally hard, so at rest the three boundaries meet at 120 degrees and the column has become a lens of two arcs.
Its length follows from its area alone (Neumann's triangle).

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lens_length | 0.41549 | m | 0.3928 | -5.47 % **miss** | 0.351 | -15.52 % **miss** | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 6664 | 0.0797 | 15000 | 0.0002 s | 2 cores, 365 s | steady (-0.002 MB per 100 steps) | -3.2e-09 (liquid) |
| cut | **miss** | 7095 | 2.25 | 20004 | 0.00015 s | 2 cores, 576 s | steady (-0.021 MB per 100 steps) | 0 (liquid) |

- snapped, highest speed at the end, exact 0 (m/s): 0.050

- snapped, length at the last six saved times (m): 0.3924, 0.3925, 0.3926, 0.3927, 0.3927, 0.3928

- snapped, thickness in the middle (m), exact 0.2399: 0.2450

- cut, highest speed at the end, exact 0 (m/s): 0.040

- cut, length at the last six saved times (m): 0.3561, 0.3537, 0.3526, 0.3520, 0.3514, 0.3510

- cut, thickness in the middle (m), exact 0.2399: 0.2653

**aligned**: cells 10 mm, cut cells only: start shapes moved by 3.33 mm in x and y, so that the boundary of the two liquids lies on cell faces

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lens_length | 0.41549 | m | - | - | 0.3931 | -5.40 % **miss** | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cut | **miss** | 7095 | 2.25 | 20004 | 0.00015 s | 2 cores, 436 s | steady (-0.003 MB per 100 steps) | 0 (liquid) |

- cut, highest speed at the end, exact 0 (m/s): 0.052

- cut, length at the last six saved times (m): 0.3926, 0.3927, 0.3928, 0.3929, 0.3930, 0.3931

- cut, thickness in the middle (m), exact 0.2399: 0.2479

**unshifted**: cells 10 mm, cut cells only: "Grid shift" 0 instead of 0.333 in the mesh settings, so that the same boundary lies on cell faces

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lens_length | 0.41549 | m | - | - | 0.3928 | -5.46 % **miss** | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cut | **miss** | 7000 | 4.43e-14 | 15000 | 0.0002 s | 2 cores, 409 s | steady (-0.003 MB per 100 steps) | -3.2e-09 (liquid) |

- cut, highest speed at the end, exact 0 (m/s): 0.050

- cut, length at the last six saved times (m): 0.3924, 0.3925, 0.3926, 0.3927, 0.3927, 0.3928

- cut, thickness in the middle (m), exact 0.2399: 0.2450

**coarse**: cells 20 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lens_length | 0.41549 | m | 0.389 | -6.39 % **miss** | 0.3716 | -10.56 % **miss** | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 1632 | 0.0733 | 5364 | 0.00056 s | 2 cores, 39 s | steady (+0 MB per 100 steps) | 0 (liquid) |
| cut | **miss** | 1760 | 1.12 | 7152 | 0.00042 s | 2 cores, 58 s | steady (+0.009 MB per 100 steps) | 0 (liquid) |

- snapped, highest speed at the end, exact 0 (m/s): 0.041

- snapped, length at the last six saved times (m): 0.3889, 0.3890, 0.3890, 0.3890, 0.3890, 0.3890

- snapped, thickness in the middle (m), exact 0.2399: 0.2349

- cut, highest speed at the end, exact 0 (m/s): 0.045

- cut, length at the last six saved times (m): 0.3720, 0.3739, 0.3750, 0.3721, 0.3746, 0.3716

- cut, thickness in the middle (m), exact 0.2399: 0.2471

![results against the reference](figure.png)

Outline of the lens (share of its liquid 0.5) at the end; black: the two arcs that meet at 120 degrees.

## What to know

Both meshes miss the tolerance of 5 %: the lens is 5.5 % (snapped) and 15.5 % (cut cells) too short. Two things add up.
**The tips are blunt.** The three liquids should meet in a sharp corner of 120 degrees. The solver smears each boundary over two or three cells, so the thin ends of the lens are lost. This is the 5.5 %. Cells twice as large give 6.4 %, so finer cells help only slowly.
**The place in the grid matters more than the kind of mesh.** The two outer liquids meet along y = 0. In the snapped mesh cell faces lie there. In the cut mesh the grid is shifted by a third of a cell, and the boundary runs through a row of cells: the lens turns out lopsided, too short, and still changes its length at the end of the run.
Checked with a third set-up ("aligned"): the same cut mesh, but the start shapes moved by a third of a cell, so that the boundary lies on cell faces. The lens is then 5.4 % too short, as on the snapped mesh.
**What to do about it:** set "Grid shift" to 0 in the mesh settings (fourth set-up, "unshifted"). The boundary then lies on cell faces without moving anything, and the lens is 5.5 % too short. That is the advice for liquids that rest on each other with cut cells.
The rough start is not the reason. The main runs were repeated with a newer Tessera that gives each cell which a start shape cuts its true share of the liquid, instead of all or nothing: 15.5 % too short instead of 15.6 % with cut cells, 5.5 % as before with snapped ones. So it is the run itself that treats a flat boundary inside a row of cells worse than one on cell faces. "aligned" and "coarse" are from the older version.
In none of the runs do the liquids come to rest: false currents of 4 to 9 cm/s stay at the boundaries, a known weakness of this way to calculate surface tension. The area of the lens is kept to the last digit.
The extra set-ups were made after the first result was seen. The results that count are the first ones.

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
| Physics | three fluids |
| Solver module | incompressibleMultiphaseVoF |
| Mesh | slice one cell thick, 1 m x 0.7 m, cells 10 mm |
| Fluid and model | three liquids of equal density, equal tensions |
| Boundaries | walls all round |
| Start | cylinder radius 0.15 on the boundary of the two others |
| Numerics | transient, three liquids of 1 kg/m3 and 0.08 Pa s, 1 N/m between each two (numbers chosen so that the lens comes to rest within seconds), no gravity |
| End | rest |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (Neumann triangle, 120 degrees)

Why this tolerance: diffuse triple line

Run with Tessera 84262684, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run liquid_lens`. Set-ups without the mesh: `setup/`.
