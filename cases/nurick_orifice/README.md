# Cavitating orifice

Water is pushed from a wide pipe through a hole of 8 mm. At the sharp edge the flow comes off the wall, the pressure there falls to the vapour pressure and a pocket of vapour narrows the hole: the harder it is pushed, the smaller the share of the ideal flow that gets through.
Nurick measured this in 1976 and put it into one formula, Cd = 0.62 sqrt((p1 - pv) / (p1 - p2)).

[All cases](../../README.md)

## Result

**p2.5**: pushed with 2.5 bar

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cd(2.5 bar) | 0.78181 | - | 0.7849 | +0.39 % | 0.7958 | +1.79 % | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 7381 | 1.02 | 13659 | 1.2e-07 s | 3 cores, 566 s | steady (-0.034 MB per 100 steps) | 0.04 |
| cut | pass | 8214 | 2.63 | 10052 | 1.2e-07 s | 3 cores, 410 s | steady (-0.005 MB per 100 steps) | 0.031 |

- snapped, lowest and highest over the last third: 0.771, 0.793

- snapped, largest share of vapour in a cell at the end: 1.000

- cut, lowest and highest over the last third: 0.786, 0.803

- cut, largest share of vapour in a cell at the end: 1.000

**p5**: pushed with 5 bar

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cd(5 bar) | 0.68645 | - | 0.667 | -2.84 % | 0.6763 | -1.48 % | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 7381 | 1.02 | 14152 | 1.2e-07 s | 3 cores, 496 s | steady (+0.019 MB per 100 steps) | 0.029 |
| cut | pass | 8214 | 2.63 | 10335 | 1.2e-07 s | 3 cores, 345 s | steady (+0.009 MB per 100 steps) | -0.0055 |

- snapped, lowest and highest over the last third: 0.609, 0.691

- snapped, largest share of vapour in a cell at the end: 1.000

- cut, lowest and highest over the last third: 0.610, 0.719

- cut, largest share of vapour in a cell at the end: 1.000

![results against the reference](figure.png)

Share of the ideal flow over the driving pressure; black: formula of Nurick.

## What to know

The flow rate is the mean over the last third of the run. The paper itself could not be read; the formula and the sizes are as in a published verification case (Ansys VMFL022).
At 5 bar the flow is not steady: over the last third of the run the share of the ideal flow swings between 0.61 and 0.72 (cut cells) and between 0.61 and 0.69 (snapped), and the pocket of vapour reaches almost to the outlet, where the pressure is held. A longer hole or a longer run could move the mean a little; neither was tried. At 2.5 bar it stays within 0.77 and 0.80.
On the cut mesh the sharp edge is bevelled by less than one cell of 0.1 mm, on the snapped mesh it is exact. The flow still comes off at the edge in both.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_p2.5_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_p2.5_cut.png)

The flow, snapped

![flow snapped](flow_p2.5_snapped.png)

The flow, cut cells

![flow cut](flow_p2.5_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | cavitation |
| Solver module | incompressibleVoF |
| Mesh | round slice (wedge) of 2 degrees, pipe of 23 mm diameter and 16 mm length, hole of 8 mm diameter and 32 mm length, cells 0.8 mm, 0.1 mm at the hole, no wall layers |
| Fluid and model | water 1000 / vapour 0.02558 kg/m3, pv 3540 Pa, Schnerr-Sauer, k-omega SST |
| Boundaries | inlet: total pressure 2.5 or 5 bar (absolute); outlet: 0.95 bar; walls: no slip |
| Start | water |
| Numerics | transient, flow "Free surface" with "Cavitation" (Schnerr-Sauer, vapour pressure 3540 Pa), k-omega SST with wall functions, water 1000 and vapour 0.02558 kg/m3 |
| End | flow rate steady |

Not possible in the GUI, done by hand: nothing.

## Reference

W. H. Nurick, J. Fluids Eng. 98 (1976) 681: Cd = 0.62 sqrt((P1-Pv)/(P1-P2)); sizes and the value 0.78 at 2.5 bar as in the Ansys verification case VMFL022 (read 2026-12-29); the paper itself was not read

Why this tolerance: the correlation scatters about 5 %

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run nurick_orifice`. Set-ups without the mesh: `setup/`.
