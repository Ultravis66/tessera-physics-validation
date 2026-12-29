# Drop of one liquid between two others

A round column of a third liquid sits on the boundary between two others. All three weigh the same and pull at each other equally hard, so at rest the three boundaries meet at 120 degrees and the column has become a lens of two arcs.
Its length follows from its area alone (Neumann's triangle).

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lens_length | 0.41549 | m | 0.3926 | -5.51 % **miss** | 0.3505 | -15.63 % **miss** | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 6664 | 0.0797 | 15000 | 0.0002 s | 2 cores, 310 s | steady (-0.019 MB per 100 steps) | -3.2e-09 (liquid) |
| cut | **miss** | 7095 | 2.25 | 20004 | 0.00015 s | 2 cores, 507 s | steady (-0.007 MB per 100 steps) | 0 (liquid) |

- snapped, highest speed at the end, exact 0 (m/s): 0.053

- snapped, length at the last six saved times (m): 0.3925, 0.3925, 0.3926, 0.3926, 0.3926, 0.3926

- snapped, thickness in the middle (m), exact 0.2399: 0.2482

- cut, highest speed at the end, exact 0 (m/s): 0.092

- cut, length at the last six saved times (m): 0.3582, 0.3562, 0.3540, 0.3524, 0.3502, 0.3505

- cut, thickness in the middle (m), exact 0.2399: 0.2619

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

Both meshes miss the tolerance of 5 %: the lens is 5.5 % (snapped) and 15.6 % (cut cells) too short. Two things add up.
**The tips are blunt.** The three liquids should meet in a sharp corner of 120 degrees. The solver smears each boundary over two or three cells, so the thin ends of the lens are lost. This is the 5.5 %. Cells twice as large give 6.4 %, so finer cells help only slowly.
**The place in the grid matters more than the kind of mesh.** The two outer liquids meet along y = 0. In the snapped mesh cell faces lie there. In the cut mesh the grid is shifted by a third of a cell, and the boundary runs through a row of cells: the lens turns out lopsided, too short, and still changes its length at the end of the run.
Checked with a third set-up ("aligned"): the same cut mesh, but the start shapes moved by a third of a cell, so that the boundary lies on cell faces. The lens is then 5.4 % too short, as on the snapped mesh.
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

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run liquid_lens`. Set-ups without the mesh: `setup/`.
