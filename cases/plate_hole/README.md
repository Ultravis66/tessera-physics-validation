# Plate with a hole under tension

A steel plate, ten hole diameters wide, is pulled with 10 kPa. At the edge of the hole, square to the pull, the stress is three times as high (Kirsch), 3.03 times for this
width (Heywood). One quarter is meshed, with symmetry on the two cuts.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sigma_xx_max/load | 3.0322 | - | 3.063 | +1.01 % | 3.07 | +1.25 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 5514 | 1 | 2068 | - | 1 core, 7 s | too short | - |
| cut | pass | 6246 | 3 | 2665 | - | 1 core, 7 s | too short | - |

- snapped, largest value in a cell / load: 3.0275

- cut, largest value in a cell / load: 3.0822

![results against the reference](figure.png)

Stress along the pull above the hole, over the load; black: Kirsch for an endless plate, with its peak of 3.

## What to know

The formula for the finite width, (2 + (1 - d/W)^3) / (1 - d/W), was checked on a teaching page of the Hong Kong Polytechnic University (stress concentration, with Heywood 1952 as its source); the book itself was not at hand.

The value at the edge is carried on to the wall from the cells next to it (a curve of second order through the first 0.1 m).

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
| Physics | elastic stress |
| Solver module | solidDisplacement |
| Mesh | one cell thick (a slab first, then flattened); cells 0.1 m, 0.02 m at the hole of 1 m diameter (39 round the quarter) |
| Fluid and model | steel, load 10 kPa; plate 10 hole diameters wide |
| Boundaries | the two cuts: symmetry; right: stress 10 kPa along x; top and hole: free; plane strain |
| Start | 0 |
| Numerics | steady |
| End | residual 1e-6 |

Not possible in the GUI, done by hand: nothing.

## Reference

G. Kirsch 1898; S. Timoshenko, J. N. Goodier, Theory of Elasticity: factor 3 for an endless plate; W. D. Pilkey, Peterson's Stress Concentration Factors for the finite width

Why this tolerance: Heywood's fit for the finite width is good to about 1 %; steep stress gradient at the hole

Data: [plate_hole.csv](../../references/data/plate_hole.csv)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run plate_hole`. Set-ups without the mesh: `setup/`.
