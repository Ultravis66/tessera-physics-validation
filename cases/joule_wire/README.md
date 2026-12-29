# Wire warmed by a current

A piece of wire (4 mm thick, 10 mm long) has 0.02 V between its ends. The current heats it evenly by 4 MW/m3; its surface is held at 300 K. The axis is then warmer by
q R^2 / (4 kappa) = 0.2 K, and the current is conductivity x field x section = 25.1 A.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dT_axis | 0.2 | K | 0.1982 | -0.88 % | 0.1998 | -0.11 % | 2 % |
| current | 25.133 | A | 25.06 | -0.29 % | 25.1 | -0.14 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 12864 | 1.2 | 6 | - | 1 core, 3 s | too short | - |
| cut | pass | 17076 | 2.34 | 10 | - | 1 core, 3 s | too short | - |

- snapped, current out of the other end (A): 25.061

- cut, current out of the other end (A): 25.098

![results against the reference](figure.png)

Warming over the radius in the middle of the wire.

## What to know

The current is added up over the faces of one end (conductivity x voltage difference to the cell / distance x area); that is the sum of the solver's own current field too.
The solver works the voltage out once, in the first step, with two passes. A run with eleven passes changed the current by 0.01 %. The solver has this model from OpenFOAM 14 on.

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
| Physics | electric conduction with heating |
| Solver module | solid |
| Mesh | 3D wire, cells 0.2 mm (20 across), no layers |
| Fluid and model | sigma 1e6 S/m, kappa 20 |
| Boundaries | ends: 0.02 V and 0 V, no heat through them; wall: 300 K, insulated for the current |
| Start | 300 K |
| Numerics | steady |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py

Why this tolerance: conduction only

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run joule_wire`. Set-ups without the mesh: `setup/`.
