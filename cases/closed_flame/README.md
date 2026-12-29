# Flame ball in a closed vessel

A ball of 200 mm is full of a burnable mixture. It is lit in the middle; the flame eats into the mixture at 0.4 m/s and the burnt gas takes seven times the room, so the pressure in the closed vessel climbs to 9.4 times the start value.
The reference is the two-zone theory of Lewis and von Elbe: fresh and burnt gas, each pressed together without losses.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| p_end/p0 | 9.4 | - | 9.272 | -1.36 % | 9.339 | -0.65 % | 5 % |
| p(t)_rms | 0 | - | 0.05438 | +0.054  | 0.0621 | +0.062  | 0.08  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 59440 | 1.49 | 179 | 2.4e-05 s | 3 cores, 57 s | too short | - |
| cut | pass | 67547 | 3.45 | 174 | 2.4e-05 s | 3 cores, 68 s | too short | - |

- snapped, burnt share of the volume at the end: 0.9841

- snapped, time at half the rise (ms), theory 46.5: 43.7

- snapped, the same difference in units of p0: 0.457

- cut, burnt share of the volume at the end: 0.9905

- cut, time at half the rise (ms), theory 46.5: 43.3

- cut, the same difference in units of p0: 0.522

![results against the reference](figure.png)

Mean pressure in the vessel over its start value; black: two-zone theory.

## What to know

The comparison starts the theory with the same burnt mass as the burnt ball at the start. "p(t)_rms" is the root mean square of the difference of the pressure over the whole rise of the pressure (8.4 bar), from the start until the theory has burnt everything.
The theory has a flame without thickness. Here it is some 15 mm thick (four cells), as the picture at 30 ms shows. The pressure climbs earlier than in the theory (half the rise after 43 to 44 ms instead of 46.5), and at the end the last of the mixture burns more slowly, so the curves bend where the theory runs up to its end.
After 60 ms 98 to 99 % of the vessel is burnt; the end pressure is taken there. On the snapped mesh the flame is slightly square: it runs a little faster along the diagonals of the grid.
No finer mesh was run, so how much of the difference the cells make is not known. The runs are too short (under 200 steps) to judge the memory.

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
| Physics | premixed combustion |
| Solver module | XiFluid |
| Mesh | ball of 200 mm diameter, cells 4 mm, no wall layers |
| Fluid and model | burning speed constant 0.4 m/s, expansion 7, gamma 1.4 |
| Boundaries | closed wall, no heat through it |
| Start | ignition in the middle |
| Numerics | transient, flow "Premixed flame", gases of own values (ratio of heat capacities 1.4, expansion 7), flame speed 0.4 m/s, smooth flame, lit as a burnt ball of 10 mm radius |
| End | 0.06 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (B. Lewis, G. von Elbe; equal gamma)

Why this tolerance: two-zone theory, wrinkling off

Data: [closed_flame.csv](../../references/data/closed_flame.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run closed_flame`. Set-ups without the mesh: `setup/`.
