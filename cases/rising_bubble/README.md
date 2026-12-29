# Rising bubble (benchmark of Hysing)

A light bubble of 0.5 m rises in a heavier liquid, in 2D. Surface tension holds it together; it flattens and reaches a steady speed. Three research codes
agree on speed, place and shape to better than 0.5 %.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v_max | 0.2417 | m/s | 0.2333 | -3.49 % **miss** | 0.2329 | -3.63 % **miss** | 3 % |
| y_c(3 s) | 1.0813 | m | 1.063 | -1.66 % **miss** | 1.062 | -1.74 % **miss** | 1 % |
| circularity_min | 0.9013 | - | 0.8965 | -0.53 % | 0.8972 | -0.45 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 50244 | 0.0351 | 6484 | 0.00012 s | 4 cores, 742 s | steady (-0.073 MB per 100 steps) | 2.8e-07 (liquid) |
| cut | **miss** | 51678 | 2.25 | 6484 | 0.00012 s | 4 cores, 730 s | steady (-0.017 MB per 100 steps) | 7e-07 (liquid) |

- snapped, time of the largest speed (s), reference 0.92: 0.95

- cut, time of the largest speed (s), reference 0.92: 0.95

![results against the reference](figure.png)

Rise speed of the bubble over time; black: the largest speed of the reference and its time.

## What to know

The shape passes, speed and place miss, by the same amount on both meshes. It is not the mesh: the same problem on a plain mesh of squares made with OpenFOAM's own blockMesh
gives the same speed error (-3.8 % with 6.25 mm squares, -2.3 % with 12.5 mm; side calculations, not part of the results). Finer squares make it worse, not better.
The reason found there is the setting that keeps the surface sharp (interface compression 1, the usual value and what the GUI fills in). With 0.25 the speed error falls from -3.8 to -1.7 % on 6.25 mm
and from -2.3 to -1.1 % on 12.5 mm squares, where the place is then -1.15 % (tolerance 1 %). Half the time step gives -1.9 %, three outer corrections -1.8 %, PLIC -2.2 %, another scheme for the velocity -2.3 %.
The results here keep the usual value: choosing the setting that fits the answer would not be a test.

Earlier steps: with the time step left to the Courant number (steps of 5 ms) the bubble was 9 to 10 % too slow; that is longer than surface tension allows (about 2.6 ms on 12.5 mm cells). The GUI now limits
the step by itself. With 12.5 mm cells the speed was within 3 % (-2.1 % cut, -1.9 % snapped) and the place was not (-1.3 and -1.4 %).
The evaluation of the shape was changed after the first results: the 0.5 line was drawn through triangles, which makes it zigzag. On a perfect circle that gave 0.977 instead of 1; drawn through squares it
gives 0.998. This moved the shape from -2.2 to -0.4 % (cut) and from -2.1 to -0.5 % (snapped), from a miss to a pass.
The evaluation was corrected on 2026-12-29: it now takes the centres of the cells as OpenFOAM works them out (before, they were up to 0.5 mm off in 3 cells of the cut mesh, less in the snapped one). No number moved by that.
Both runs were made again with a newer Tessera that gives the cells the bubble cuts at the start their true share, instead of all or nothing: speed and place moved by less than 0.1 %.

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
| Physics | two fluids: surface tension and buoyancy |
| Solver module | incompressibleVoF |
| Mesh | one cell thick, cells 6.3 mm (80 over the bubble), no layers |
| Fluid and model | rho 1000 / 100, mu 10 / 1, sigma 24.5, g 0.98 along -y; the bubble is fluid 2 |
| Boundaries | bottom and top: walls; left and right: slip walls |
| Start | region: cylinder radius 0.25 about (0.5, 0.5) |
| Numerics | transient, Courant 0.3; steps also limited by surface tension |
| End | 3 s |

Not possible in the GUI, done by hand: nothing.

## Reference

S. Hysing et al., Quantitative benchmark computations of two-dimensional bubble dynamics, Int. J. Numer. Meth. Fluids 60 (2009) 1259-1288, Tables V, VIII, XI (read 2026-12-29); three codes agree to 0.2 %

Why this tolerance: the three codes agree to 0.2 to 0.5 %; algebraic VOF smears the surface over 2 to 3 cells

Data: [hysing_case1.csv](../../references/data/hysing_case1.csv)

Run with Tessera 84262684, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run rising_bubble`. Set-ups without the mesh: `setup/`.
