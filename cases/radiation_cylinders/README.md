# Radiation between two round walls

A gas that neither takes up nor gives off radiation stands still between a small wall at 400 K and a large one at 800 K round it. Both are grey with emissivity 0.5, so part of the radiation is thrown back and forth.
The net heat flow has a closed formula for long cylinders and for spheres (radii 0.1 and 0.5 m).

[All cases](../../README.md)

## Result

**cylinders**: long cylinders, discrete ordinates (fvDOM) with 32 directions round the axis

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| q_rad_cylinders | 6218.7 | W/m | 6203 | -0.25 % | 6196 | -0.37 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 1820 | 0.766 | 400 | - | 2 cores, 3 s | too short | - |
| cut | pass | 1877 | 2.4 | 400 | - | 2 cores, 3 s | too short | - |

- snapped, net heat flow out of the outer wall: 6203.31

- snapped, change over the last 50 steps (%): 0.0000

- cut, net heat flow out of the outer wall: 6195.59

- cut, change over the last 50 steps (%): 0.0000

**spheres**: spheres, view factors between the wall faces

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| q_rad_spheres | 1341.3 | W | 1333 | -0.65 % | 1329 | -0.88 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 7704 | 2.21 | 100 | - | 1 core, 3 s | too short | - |
| cut | pass | 10076 | 3.47 | 100 | - | 1 core, 3 s | too short | - |

- snapped, net heat flow out of the outer wall: 1314.40

- snapped, change over the last 50 steps (%): 0.0000

- cut, net heat flow out of the outer wall: 1280.07

- cut, change over the last 50 steps (%): 0.0000

![results against the reference](figure.png)

Net heat flow into the inner wall over the exact value, while the reflections are worked out.

## What to know

The gas takes no part in the radiation; the temperature in the pictures is that of the still gas, which only conducts heat.
With view factors the two walls do not balance exactly: the outer sphere gives off 1.4 % (snapped) and 3.7 % (cut) less than the inner one takes up. The likely reason (not tested): the page joins wall faces into groups of about ten for this method, and the view factors between such groups need not add up exactly. With discrete ordinates in the
cylinders both walls agree to the last digit.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_cylinders_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_cylinders_cut.png)

The flow, snapped

![flow snapped](flow_cylinders_snapped.png)

The flow, cut cells

![flow cut](flow_cylinders_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | radiation (discrete ordinates; view factors) |
| Solver module | fluid |
| Mesh | cylinders: slab one cell thick, cells 20 mm; spheres: cells 40 mm, 20 mm at the inner sphere; no wall layers |
| Fluid and model | transparent gas at rest, emissivity 0.5; fvDOM with 2 x 32 rays |
| Boundaries | inner wall 400 K, outer wall 800 K, both with emissivity 0.5; gas at rest |
| Start | 600 K |
| Numerics | flow "Buoyant" with the flow switched off (gas at rest), radiation "Discrete ordinates" or "View factors", absorption 0 |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (grey concentric walls; the same number, 6218 W, is in the README of tutorials/fluid/concentricCylinders)

Why this tolerance: ray effect of fvDOM 1 to 3 %

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run radiation_cylinders`. Set-ups without the mesh: `setup/`.
