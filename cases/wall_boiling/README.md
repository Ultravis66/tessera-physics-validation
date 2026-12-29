# Boiling refrigerant in a heated pipe

Refrigerant R12 at 26 bar flows upwards through a pipe of 19.2 mm that is heated over 3.5 m. It comes in 17 K below its boiling temperature; bubbles form at the hot wall long before the middle boils, drift inwards and condense again in the colder liquid.
At the end of the heated length the share of vapour and the temperature of the liquid were measured across the pipe (DEBORA, Garnier and others 2001). It is the hardest case of this collection: nearly every law in it is an empirical one.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| void_profile_rms | 0 | - | 0.1006 | +0.1  **miss** | - | - | 0.08  |
| T_liquid_rms | 0 | K | 0.6333 | +0.63 K | - | - | 2 K |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 8744 | 0.333 | 14416 | 0.00012 s | 4 cores, 934 s | steady (-0.011 MB per 100 steps) | - |
| cut | **failed** | 14530 | 2 | 6326 | 0.00012 s | 4 cores, 589 s | steady (+0.002 MB per 100 steps) | - |

- snapped, mean difference of the share of vapour, of the temperature (K): -0.008, -0.39

- snapped, largest change of the share over the last second: 0.0749

- cut: evaluation: IndexError: list index out of range

![results against the reference](figure.png)

Share of vapour (left axis) and temperature of the liquid (right axis, dashed) across the pipe at the end of the heated length; black: measured.

## What to know

**A miss on the snapped mesh, and no result with cut cells.** The temperature of the liquid is right (0.6 K off, limit 2 K). The share of vapour is not: 0.101 off, limit 0.08. The amount is about right (0.27 on average over the pipe, measured 0.23), but in the run the vapour stays at the wall, with almost none in the middle, where 4 % was measured.
The likely reason is the mesh, but that was not proved. OpenFOAM's own example of this pipe has 40 rows of cells across the radius, each 40 times longer than wide. This mesher makes cells about as long as wide; in a run of minutes that leaves 4 rows here. Finer cells would take hours.
The run had also not settled: the profile still changed by up to 0.07 in the last second.
The page's start "Boiling pipe" holds the models of that example, with one difference: the lift force takes the shape of the bubbles from a formula (Wellek), the example takes round ones. What that changes was not tested.
**Why the run with cut cells stopped.** At 0.93 s the temperature of the vapour in one cell fell out of the table of the refrigerant (325 K). That cell held next to no vapour (a share of 1e-9) and the liquid in it was a normal 350 K, so the number has no meaning, but the solver stops all the same.
Such cold spells come and go in every run: less than 1 K below the coldest inflow on the snapped mesh, 6 to 10 K with cut cells before the one that ended the run. A tighter solver for the energy, as in OpenFOAM's example, did not help: it stopped at the same moment. With a larger grid shift (two thirds of a cell instead of one, so larger cells on the axis) the run got past that moment, but it had such a spell too (9 K, at 0.33 to 0.45 s). It needs steps half as long, over an hour for the 4 s, so it was stopped at 0.99 s and is not shown as a result. The cause inside the solver is not known.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_snapped.png)

The flow, snapped

![flow snapped](flow_snapped.png)

## Set-up

|  |  |
| --- | --- |
| Physics | wall boiling |
| Solver module | multiphaseEuler |
| Mesh | round slice (wedge) of 2 degrees, 3.5 m long, cells 1.6 mm long; from the axis to the wall 4 rows of 2.4 mm in the snapped mesh, 7 rows of 1.6 mm with cut cells; no wall layers |
| Fluid and model | as tutorials/multiphaseEuler/wallBoilingIATE |
| Boundaries | inlet: liquid at 1.75 m/s and 341.67 K; outlet: pressure 26.2 bar; wall: heated with 73.89 kW/m2 |
| Start | as there |
| Numerics | transient, 4 s, flow "Several phases" with the preset "Boiling pipe" (the models of the OpenFOAM example wallBoilingIATE) |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

experiment DEBORA (J. Garnier, E. Manon, G. Cubizolles, Multiphase Sci. Technol. 13 (2001) 1); data shipped with OpenFOAM 14 (validation/exptData)

Why this tolerance: model scatter 20 %

Data: [debora1_expt.csv](../../references/data/debora1_expt.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run wall_boiling`. Set-ups without the mesh: `setup/`.
