# Self-ignition in a closed ball

A closed ball without heat loss holds a gas at 900 K that slowly turns into another one and gives off heat. The warmer it gets the faster it reacts, until after 46 ms everything is burnt within a moment.
The mesh plays no part: the case tests the chemistry, the energy balance and the time steps.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ignition_delay | 0.0461 | s | 0.04625 | +0.33 % | 0.04625 | +0.33 % | 1 % |
| T_end | 2100 | K | 2100 | +0.00 % | 2100 | +0.00 % | 0.5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 32 | 0.883 | 2000 | - | 1 core, 5 s | too short | - |
| cut | pass | 59 | 3.48 | 2000 | - | 1 core, 7 s | steady (-0 MB per 100 steps) | - |

- snapped, pressure at the end, exact 236425 Pa (Pa): 236425

- cut, pressure at the end, exact 236425 Pa (Pa): 236425

![results against the reference](figure.png)

Highest temperature in the ball; black: exact (ordinary differential equation).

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
| Physics | chemistry |
| Solver module | multicomponentFluid |
| Mesh | ball of 20 mm diameter, cells 4 mm |
| Fluid and model | one-step reaction A -> B, k = 1e6 exp(-12000/T), heat 1.2 MJ/kg, cv 1000 |
| Boundaries | closed wall, no heat through it |
| Start | 900 K |
| Numerics | transient, step 0.05 ms, one-step reaction A to B with the rate 1e6 exp(-12000 K/T) per second, 1.2 MJ/kg, heat capacity at constant volume 1000 J/(kg K) |
| End | 0.1 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (ordinary differential equation, checked by quadrature)

Why this tolerance: no space, only chemistry

Data: [reactor_0d.csv](../../references/data/reactor_0d.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run reactor_0d`. Set-ups without the mesh: `setup/`.
