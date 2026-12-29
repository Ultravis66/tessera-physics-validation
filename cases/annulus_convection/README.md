# Natural convection between two horizontal cylinders

A gas fills the gap between a warm inner and a cold outer cylinder, both lying horizontally. It rises over the inner cylinder in a plume, spreads along the outer one and sinks.
The heat that crosses the gap over that of pure conduction is the equivalent conductivity (radius ratio 2.6, Prandtl number 0.7, Rayleigh numbers 10 000 and 50 000 on the width of the gap).

[All cases](../../README.md)

## Result

**Ra1e4**: Rayleigh number 10 000

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| keq(Ra 1e4) | 2.01 | - | 1.969 | -2.02 % | 1.985 | -1.24 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 8844 | 0.481 | 2867 | - | 2 cores, 88 s | steady (-0.002 MB per 100 steps) | - |
| cut | pass | 8720 | 1.92 | 3396 | - | 2 cores, 108 s | steady (+0.012 MB per 100 steps) | - |

- snapped, equivalent conductivity at the outer cylinder: 1.9694

- snapped, highest speed (m/s): 0.0347

- cut, equivalent conductivity at the outer cylinder: 1.9851

- cut, highest speed (m/s): 0.0352

**Ra5e4**: Rayleigh number 50 000

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| keq(Ra 5e4) inner | 3.024 | - | 2.936 | -2.92 % | 2.972 | -1.73 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 8844 | 0.481 | 4878 | - | 2 cores, 145 s | steady (-0.03 MB per 100 steps) | - |
| cut | pass | 8720 | 1.92 | 6900 | - | 2 cores, 247 s | steady (-0.006 MB per 100 steps) | - |

- snapped, equivalent conductivity at the outer cylinder: 2.9358

- snapped, highest speed (m/s): 0.0321

- cut, equivalent conductivity at the outer cylinder: 2.9720

- cut, highest speed (m/s): 0.0325

![results against the reference](figure.png)

Equivalent conductivity of the gap over the Rayleigh number; black: the calculation of Kuehn and Goldstein (1976) at the inner cylinder.

## What to know

The Courant number of the pseudo time step is 0.3 instead of the 0.5 the GUI starts with. With 0.5 the runs stopped with an error in the second step: with cut cells at both Rayleigh numbers.
The density follows the temperature while the volume of the gap is fixed, so a small mismatch of mass is left in each step, and the solver puts all of it into the one cell that holds the pressure level (cell 0). When all the flow of that cell goes outwards, a step at Courant number 0.5 takes out exactly what is in it: its density becomes 0, and the solver divides by it.
Below 0.5 something is always left. Holding the level in another cell is no cure: with a point in the middle of the gap the snapped mesh, which had run before, stopped as well.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_Ra1e4_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_Ra1e4_cut.png)

The flow, snapped

![flow snapped](flow_Ra1e4_snapped.png)

The flow, cut cells

![flow cut](flow_Ra1e4_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | buoyancy |
| Solver module | fluid |
| Mesh | slab one cell thick, cells 1.25 mm (32 across the gap), 3 wall layers with ratio 1.2 |
| Fluid and model | air-like gas, Pr 0.7, small temperature difference (3 K); Ra on the gap 1e4 and 5e4, set through the viscosity |
| Boundaries | inner cylinder: 3 K warmer than the outer one, both at fixed temperatures; no slip; gravity downwards |
| Start | mean temperature |
| Numerics | flow "Buoyant", density linear in the temperature (Boussinesq), laminar; steady by pseudo-time marching, linearUpwind (GUI "balanced"), stop when the heat through the walls is steady (0.005 % over 300 iterations) |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

T. H. Kuehn, R. J. Goldstein, J. Fluid Mech. 74 (1976) 695-719 (numerical solution); numbers read from two later works that quote the table (thesis of X. Yuan, UC Riverside 2014, Table 3; an open article, PMC7512296, Table 1); the original was not read

Why this tolerance: their inner and outer values differ by 0.2 % (1e4) and 1.7 % (5e4); later work is 1.6 to 2.2 % lower

Data: [kuehn_goldstein.csv](../../references/data/kuehn_goldstein.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run annulus_convection`. Set-ups without the mesh: `setup/`.
