# Ringing gas bubble

An air bubble of 20 mm diameter sits in the middle of a ball of water. It starts with 5 % too much pressure, swells, overshoots and swings: the gas is the spring, the water round it the mass.
Minnaert worked out the note in 1933. The reference includes that the water ends at 50 mm, where the pressure is held.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f | 367.08 | Hz | 346.8 | -5.51 % **miss** | 346.8 | -5.53 % **miss** | 4 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 69744 | 1.49 | 1500 | - | 3 cores, 527 s | steady (-0.13 MB per 100 steps) | -0.00027 (liquid) |
| cut | **miss** | 77598 | 3.45 | 1500 | - | 3 cores, 617 s | steady (-0.15 MB per 100 steps) | -0.00027 (liquid) |

- snapped, whole swings counted: 4.0

- snapped, height of the swing, first and last period (% of 1 atm): 4.18, 2.75

- cut, whole swings counted: 4.0

- cut, height of the swing, first and last period (% of 1 atm): 4.10, 2.65

**refined**: refined mesh: whole ball, 0.3 mm cells round the bubble

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f | 367.08 | Hz | 357 | -2.75 % | - | - | 4 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 3955736 | 1.1 | 712 | - | 16 cores, 5800 s | - | -0.00054 (liquid) |

- snapped: meshed and run by hand in the GUI, stopped at 7.12 of 15 ms after two and a half swings

- snapped, whole swings counted: 1.0

- snapped, height of the swing, first and last period (% of 1 atm): 4.48, 4.10

**slice1**: round slice, 1 mm cells round the bubble

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f | 367.08 | Hz | 346.6 | -5.57 % **miss** | 347.9 | -5.22 % **miss** | 4 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 1288 | 0.804 | 1500 | - | 1 core, 16 s | steady (-0.009 MB per 100 steps) | -0.0003 (liquid) |
| cut | **miss** | 1310 | 2.36 | 1500 | - | 1 core, 21 s | steady (-0.023 MB per 100 steps) | -0.00032 (liquid) |

- snapped, whole swings counted: 4.0

- snapped, height of the swing, first and last period (% of 1 atm): 3.81, 2.61

- cut, whole swings counted: 4.0

- cut, height of the swing, first and last period (% of 1 atm): 3.82, 2.63

**slice05**: round slice, 0.5 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f | 367.08 | Hz | 352.5 | -3.96 % | 353.5 | -3.69 % | 4 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 2554 | 0.804 | 3000 | - | 1 core, 68 s | steady (-0.022 MB per 100 steps) | -0.00038 (liquid) |
| cut | pass | 2487 | 2.36 | 3000 | - | 1 core, 66 s | steady (-0.004 MB per 100 steps) | -0.0004 (liquid) |

- snapped, whole swings counted: 4.0

- snapped, height of the swing, first and last period (% of 1 atm): 4.41, 3.41

- cut, whole swings counted: 4.0

- cut, height of the swing, first and last period (% of 1 atm): 4.40, 3.40

**slice025**: round slice, 0.25 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f | 367.08 | Hz | 357.4 | -2.65 % | 357.6 | -2.59 % | 4 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 6984 | 0.804 | 6000 | - | 1 core, 339 s | steady (-0.018 MB per 100 steps) | -0.00046 (liquid) |
| cut | pass | 6715 | 2.36 | 6000 | - | 1 core, 346 s | steady (+0.02 MB per 100 steps) | -0.00047 (liquid) |

- snapped, whole swings counted: 4.0

- snapped, height of the swing, first and last period (% of 1 atm): 4.71, 3.92

- cut, whole swings counted: 4.0

- cut, height of the swing, first and last period (% of 1 atm): 4.71, 3.91

![results against the reference](figure.png)

Pressure in the middle of the bubble, first attempt (whole run) and refined mesh (stopped at 7.12 ms); black: a swing of 367.1 Hz from the same start without losses.

## What to know

**The first attempt missed, a finer mesh made it pass.** The tolerance of 4 % was fixed before any run and was not changed; physics, start and time step are the same in all runs of the whole ball.
| mesh | cells round the bubble | cells in all | frequency | error | |
|---|---|---|---|---|---|
| first attempt, cut cells | 1 mm | 77,598 | 346.8 Hz | -5.5 % | **miss** |
| first attempt, snapped | 1 mm | 69,744 | 346.8 Hz | -5.5 % | **miss** |
| refined, cut cells | 0.5 mm | 815,014 | 354.0 Hz | -3.6 % | pass, two swings |
| refined further, snapped | 0.3 mm | 3,955,736 | 357.0 Hz | -2.8 % | **pass** |

![cells round the bubble, first attempt and refined](by_hand/mesh_compare.png)

A quarter of the bubble in the same cut through both snapped meshes. Dashed: the surface of the bubble at the start.

![refined mesh, a larger piece](mesh_refined_snapped.png)

The refined mesh out to 20.5 mm: 0.3 mm cells inside a radius of 20 mm, 0.6 mm outside it.

![pressure in the cut through the middle, refined run](by_hand/pressure.gif)

Pressure in the refined run: the bubble starts with 5 % too much pressure, swells, overshoots and is pressed together again.

**The refined run was made by hand in the GUI and stopped after 7.12 of 15 ms**, two and a half swings, because the number no longer moved: 357.0 Hz over one swing (pressure rising through 1 atm at 2.108 and 4.909 ms), 356.9 Hz over one and over two (falling at 0.690, 3.492 and 6.295 ms). On the first mesh, which ran to the end, the frequency from one to four swings changed by less than 0.1 %. How fast the swing dies away was not followed to the end.

**Why the cell size matters.** The reference takes the gas as adiabatic: pressed together, it warms up and gets stiffer. OpenFOAM holds one temperature per cell. In a cell that gas and water share, the water holds it at 293.15 K, so the gas there is softer (isothermal). The surface is smeared over two or three cells, and a quarter of the gas lies in such cells here.
Checked with finer cells, in round slices of 2 degrees (cut cells / snapped):
| cells | share of the gas in mixed cells | error expected from that alone | error of the run |
|---|---|---|---|
| 1 mm | 26 / 25 % | -4.9 / -4.7 % | -5.2 / -5.6 % |
| 0.5 mm | 14 / 14 % | -2.7 / -2.6 % | -3.7 / -4.0 % |
| 0.25 mm | 7 / 7 % | -1.4 / -1.4 % | -2.6 / -2.7 % |

The whole ball confirms it: it passes from 0.5 mm on. About 1 % of the error stays in the finest slices; its reason is not known.
The slices were run after the result of the whole ball was seen, to find the reason. The first attempt was run again with a newer Tessera that gives the cells the bubble cuts at the start their true share of gas, instead of all or nothing: 5.5 % too low on both meshes (before 5.8 % snapped, 5.5 % cut cells). The slices are from the older version.

**The step in between: cut cells, by hand in the GUI (2026-12-29).** 1 mm, 0.5 mm inside a radius of 15 mm, six layers at the outside, 815,014 cells, step 0.01 ms, 3 cores.
The run was stopped at 6.95 of 15 ms, so only the first two swings count:
| measured from | swings | f (Hz) | error |
|---|---|---|---|
| pressure rising through 1 atm (2.120, 4.945 ms) | 1 | 353.9 | -3.6 % |
| pressure falling through 1 atm (0.693, 3.515, 6.343 ms) | 2 | 354.0 | -3.6 % |

That is inside the tolerance of 4 % and agrees with the slice of 0.5 mm (-3.7 %). The pressure curve of this run was not kept, only these times. In the full run on the coarse snapped mesh, the first swings gave the final value within 0.5 %. Mesh settings: `by_hand/meshDict`.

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
| Physics | compressible two-phase |
| Solver module | compressibleVoF |
| Mesh | ball of water of 100 mm diameter; first attempt: cells 2 mm, 1 mm inside a radius of 14 mm; refined: 0.6 mm, 0.3 mm inside a radius of 20 mm, four thin layers at the outside |
| Fluid and model | air bubble 10 mm in water, no viscosity needed, sigma 0 |
| Boundaries | outside: pressure held at 1 atm, water can go in and out |
| Start | bubble with 5 % more pressure |
| Numerics | transient, step 0.01 ms, flow "Free surface, compressible", no surface tension, no gravity |
| End | 15 ms |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (M. Minnaert 1933 with the outer sphere of the domain included)

Why this tolerance: water nearly incompressible: heat exchange small

Run with Tessera 84262684, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run bubble_minnaert`. Set-ups without the mesh: `setup/`.
