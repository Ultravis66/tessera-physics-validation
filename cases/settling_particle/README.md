# Small glass ball sinking in water

One glass ball of 0.1 mm falls through a vessel of resting water. After a few milliseconds its weight, less the buoyancy, is balanced by the drag, and it sinks at a
constant speed: 7.21 mm/s with the drag law written into OpenFOAM ("sphereDrag"), 7.29 mm/s with the usual law of Schiller and Naumann.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| u_terminal | 0.0072057 | m/s | 0.007206 | -0.00 % | 0.007206 | -0.00 % | 1 % |
| u_terminal_SN | 0.0072906 | m/s | 0.007206 | -1.16 % | 0.007206 | -1.16 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 1248 | 1.11 | 3000 | - | 1 core, 12 s | steady (+0.011 MB per 100 steps) | - |
| cut | pass | 2292 | 3.49 | 3000 | - | 1 core, 19 s | steady (-0.019 MB per 100 steps) | - |

- snapped, the way over the time from 1 s to 3 s (m/s): 0.0072057

- cut, the way over the time from 1 s to 3 s (m/s): 0.0072057

![results against the reference](figure.png)

Speed of the ball over time; black: the balance of forces with the law of OpenFOAM.

## What to know

The pictures show the water at rest and the place of the ball every 0.1 s (from the top down). The ball does not act on the water here.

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
| Physics | Lagrangian particles |
| Solver module | incompressibleFluid |
| Mesh | 3D vessel of 20 mm, 50 mm high, cells 2 mm, no layers |
| Fluid and model | water at rest; sphere 0.1 mm, 2500 kg/m3; sphereDrag, gravity (with buoyancy) |
| Boundaries | all walls |
| Start | one particle at the top |
| Numerics | transient, 1 ms |
| End | 3 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py with the drag law found in SphereDragForce.C (24 (1 + Re^(2/3)/6)); L. Schiller, A. Naumann 1935

Why this tolerance: one-way coupled: exact for the law

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run settling_particle`. Set-ups without the mesh: `setup/`.
