# Ringing gas bubble

An air bubble of 20 mm diameter sits in the middle of a ball of water. It starts with 5 % too much pressure, swells, overshoots and swings: the gas is the spring, the water round it the mass.
Minnaert worked out the note in 1933. The reference includes that the water ends at 50 mm, where the pressure is held.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f | 367.08 | Hz | 345.8 | -5.80 % **miss** | 347 | -5.48 % **miss** | 4 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 69744 | 1.49 | 1500 | - | 3 cores, 433 s | steady (-0.099 MB per 100 steps) | -0.00029 (liquid) |
| cut | **miss** | 77598 | 3.45 | 1500 | - | 3 cores, 501 s | steady (-0.69 MB per 100 steps) | -0.0003 (liquid) |

- snapped, whole swings counted: 4.0

- snapped, height of the swing, first and last period (% of 1 atm): 3.90, 2.67

- cut, whole swings counted: 4.0

- cut, height of the swing, first and last period (% of 1 atm): 3.87, 2.63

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

Pressure in the middle of the bubble; black: a swing of 367.1 Hz from the same start without losses.

## What to know

Both meshes miss: the bubble rings 5.5 and 5.8 % too low, the tolerance is 4 %. The kind of mesh is not the reason, the solver's way with mixed cells is, for the larger part.
The reference takes the gas as adiabatic: pressed together, it warms up and gets stiffer. OpenFOAM holds one temperature per cell. In a cell that gas and water share, the water holds it at 293.15 K, so the gas there is softer (isothermal). The surface is smeared over two or three cells, and a quarter of the gas lies in such cells here.
Checked with finer cells, in round slices of 2 degrees (cut cells / snapped):
| cells | share of the gas in mixed cells | error expected from that alone | error of the run |
|---|---|---|---|
| 1 mm | 26 / 25 % | -4.9 / -4.7 % | -5.2 / -5.6 % |
| 0.5 mm | 14 / 14 % | -2.7 / -2.6 % | -3.7 / -4.0 % |
| 0.25 mm | 7 / 7 % | -1.4 / -1.4 % | -2.6 / -2.7 % |

With 0.5 mm and finer the case would pass. About 1 % of the error stays in the finest slices; its reason is not known.
The slices were run after the result of the whole ball was seen, to find the reason. The result that counts is the one of the whole ball.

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
| Mesh | ball of water of 100 mm diameter, cells 2 mm, 1 mm inside a radius of 14 mm |
| Fluid and model | air bubble 10 mm in water, no viscosity needed, sigma 0 |
| Boundaries | outside: pressure held at 1 atm, water can go in and out |
| Start | bubble with 5 % more pressure |
| Numerics | transient, step 0.01 ms, flow "Free surface, compressible", no surface tension, no gravity |
| End | 15 ms |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (M. Minnaert 1933 with the outer sphere of the domain included)

Why this tolerance: water nearly incompressible: heat exchange small

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run bubble_minnaert`. Set-ups without the mesh: `setup/`.
