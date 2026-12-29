# Thermal comfort numbers

How warm people feel in a room is rated from -3 (cold) to +3 (hot) with the equations of ISO 7730 (predicted mean vote, PMV). Air of 22 C moves evenly through a small box at 0.1 m/s; the function
object "comfort" of OpenFOAM rates it for a person who sits (1.2 met) in summer clothes (0.5 clo) at 60 % humidity.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PMV(22 C) | -0.753 | - | -0.7535 | -0.07 % | -0.7535 | -0.07 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 512 | 0.0653 | 20 | - | 1 core, 2 s | too short | 4.8e-07 |
| cut | pass | 1305 | 2.25 | 20 | - | 1 core, 2 s | too short | -1.8e-05 |

- snapped, share of dissatisfied people, PPD (%), exact 16.9: 16.959

- snapped, spread of PMV over the box: 1.4848e-07

- cut, share of dissatisfied people, PPD (%), exact 16.9: 16.959

- cut, spread of PMV over the box: 1.3818e-07

![results against the reference](figure.png)

Predicted mean vote of the two runs against the equations of the standard.

## What to know

The reference comes from an own program with the equations of the standard. Its table was not at hand, but the validation data of the open pythermalcomfort project, which cite ISO 7730:2005, give for the same
state PMV -0.8 and PPD 16.9 %, and for 1.6 met PMV 0.1 and PPD 5.0 % (rounded to one digit).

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
| Physics | function object comfort (ISO 7730) |
| Solver module | fluid |
| Mesh | 3D box of 1 m, cells 0.1 m: the state is the same everywhere, so the mesh does not matter |
| Fluid and model | even state: 22 C, 0.1 m/s, 60 %, 1.2 met, 0.5 clo; five states |
| Boundaries | inlet: 0.1 m/s, 22 C; outlet: pressure; the four sides slip and let no heat through |
| Start | even |
| Numerics | - |
| End | - |

Not possible in the GUI, done by hand: nothing.

## Reference

ISO 7730 equations, own program refs/references.py; the table of the standard was not read

Why this tolerance: the same equations: 0.01 in PMV

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run comfort_index`. Set-ups without the mesh: `setup/`.
