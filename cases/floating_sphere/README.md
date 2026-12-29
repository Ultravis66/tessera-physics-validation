# A ball bobbing on water

A ball that floats half under water is lifted 30 mm and let go. It bobs up and down, makes rings of waves and comes to rest. Exactly this was measured with great care as a
test for wave energy machines.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| period | 0.76 | s | 0.7636 | +0.47 % | 0.7669 | +0.91 % | 3 % |
| decay_rate | 0.695 | 1/s | 0.7263 | +4.50 % | 0.7344 | +5.67 % | 15 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 222294 | 1.91 | 769 | 0.0012 s | 4 cores, 3133 s | steady (+4.2 MB per 100 steps) | -1.2e-06 (liquid) |
| cut | pass | 235164 | 3.25 | 751 | 0.0012 s | 4 cores, 4312 s | steady (+0.19 MB per 100 steps) | -2.6e-07 (liquid) |

- snapped, turning points used: 4.0

- cut, turning points used: 4.0

![results against the reference](figure.png)

Height of the ball over its rest place. Black: linear theory of the paper (period 0.76 s, decay rate 0.695 1/s).

## What to know

**A first pair of runs was thrown away.** The start fills whole cells with water, and far from the ball a row of 40 mm cells lay across the water line: the water there began 10 mm too high (snapped) or up to 25 mm too low (cut cells). The wave
from this trough reached the ball after 0.2 s and pushed it to and fro around a place 18 mm too low. Now a plane of the grid lies at the water line everywhere.
The runs cover 1.5 s, two periods, and not the 2 s first planned, because 2 s would have taken more than 90 minutes on this mesh.
On the snapped mesh a wind of up to 4 m/s builds up in the air just above the water, which is an artefact of the calculation (the ball never moves faster than 0.3 m/s). With the limit first set for the time step (Courant number 0.5) the step had shrunk to a fifth
at 0.5 s, so that run was stopped and started again with a limit of 2. The limit for the water line itself is separate (1) and was not changed. The run with cut cells was started with the limit of 0.5, but never came above 0.35. Up to 0.5 s the ball's height on the two meshes differed by less than 0.5 mm.
There are such false currents in the water too, at the water line far from the ball, where the cells are 40 mm. With cut cells the moving water holds 0.21 J at the end, more than the 0.08 J the quarter of the ball had to give (snapped: 0.07 J).
They stay far away and do not show in the ball's motion, which is nearly the same on both meshes; but do not read the waves far from the ball off these runs.

## Pictures

In motion, cut cells: water and air in a cut through the ball, two seconds, about half as fast as real.

![movie](movie_cut.gif)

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
| Physics | free surface with a floating body |
| Solver module | incompressibleVoF |
| Mesh | quarter of the ball, water 1.5 x 1.5 m and 0.9 m deep, 0.6 m of air (0.58 m snapped, 0.633 m cut cells, so that the water line falls between two rows of cells); cells 5 mm at the ball and at the water line up to 0.3 m from the middle, 10 mm at the water line up to 0.9 m from the middle, 40 mm elsewhere |
| Fluid and model | ball of 300 mm, 7.056 kg, centre of gravity 34.8 mm below the middle, floats half under water; water 998.2 kg/m3, 0.9 m deep; g 9.82 m/s2; only up and down is free |
| Boundaries | quarter of the ball with two symmetry planes; far sides walls; open to the air above |
| Start | ball held 30 mm above its rest place and let go, water at rest |
| Numerics | transient, free surface kept sharp by interface compression |
| End | 1.5 s (2 periods) |

Not possible in the GUI, done by hand: nothing.

## Reference

M. B. Kramer et al., Highly Accurate Experimental Heave Decay Tests with a Floating Sphere, Energies 14(2) 269 (2021), https://www.mdpi.com/1996-1073/14/2/269. Read at the source: diameter, mass, centre of gravity, density, g; the period 0.76 s and the decay rate 0.695 1/s are those of the linear theory the authors compare the smallest drop (30 mm) with (their Table A2).

Why this tolerance: the period follows from stiffness and added water mass; the decay depends on waves only a few cells high

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run floating_sphere`. Set-ups without the mesh: `setup/`.
