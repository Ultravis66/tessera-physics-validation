# Boiling refrigerant in a heated pipe

Refrigerant R12 at 26 bar flows upwards through a pipe of 19.2 mm that is heated over 3.5 m. It comes in 17 K below its boiling temperature; bubbles form at the hot wall long before the middle boils, drift inwards and condense again in the colder liquid.
At the end of the heated length the share of vapour and the temperature of the liquid were measured across the pipe (DEBORA, Garnier and others 2001). It is the hardest case of this collection: nearly every law in it is an empirical one.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| void_profile_rms | 0 | - | 0.1006 | +0.1  **miss** | 0.07693 | +0.077  | 0.08  |
| T_liquid_rms | 0 | K | 0.6333 | +0.63 K | 1.362 | +1.4 K | 2 K |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | partial pass | 8744 | 0.333 | 14416 | 0.00012 s | 4 cores, 934 s | steady (-0.011 MB per 100 steps) | - |
| cut | pass | 14530 | 2 | 30664 | 0.00011 s | 4 cores, 3775 s | steady (+0 MB per 100 steps) | - |

- snapped, mean difference of the share of vapour, of the temperature (K): -0.008, -0.39

- snapped, largest change of the share over the last second: 0.0749

- cut, mean difference of the share of vapour, of the temperature (K): +0.018, -0.85

- cut, largest change of the share over the last second: 0.0397

![results against the reference](figure.png)

Share of vapour (left axis) and temperature of the liquid (right axis, dashed) across the pipe at the end of the heated length; black: measured.

## What to know

**Cut cells pass, by a small margin; the snapped mesh passes in part: the temperature is right, the share of vapour misses.** The temperature of the liquid is right on both (1.4 K and 0.6 K off, limit 2 K). The share of vapour is 0.077 off with cut cells and 0.101 off on the snapped mesh, limit 0.08. The amount is about right on both, but in the runs the vapour stays too close to the wall, with almost none in the middle, where 4 % was measured. So the pass with cut cells is one of the average, not of the shape of the curve.
The likely reason is the mesh, but that was not proved. OpenFOAM's own example of this pipe has 40 rows of cells across the radius, each 40 times longer than wide. This mesher makes cells about as long as wide; in a run of an hour or less that leaves 7 rows with cut cells and 4 rows on the snapped mesh. So this compares two mesh sizes as much as two kinds of mesh. Finer cells would take hours.
Neither run had fully settled: over the last second the share still changed by up to 0.04 with cut cells and 0.07 on the snapped mesh.
The page's start "Boiling pipe" holds the models of that example, with one difference: the lift force takes the shape of the bubbles from a formula (Wellek), the example takes round ones. What that changes was not tested.
**The first run with cut cells stopped at 0.93 s.** The temperature of the vapour in one cell fell out of the table of the refrigerant (325 K). That cell held next to no vapour (a share of 1e-9) and the liquid in it was a normal 350 K, so the number had no meaning, but the solver stopped all the same. The page now keeps pressure and both temperatures inside the table when this refrigerant is chosen (325 to 425 K, 22 to 32 bar), and the repeated run went through its 4 s. The solver does not print where or how often that limit acted, so it is not known how much of the run it touched. The snapped run was made before that and never needed it.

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
| Physics | wall boiling |
| Solver module | multiphaseEuler |
| Mesh | round slice (wedge) of 2 degrees, 3.5 m long, cells 1.6 mm long; from the axis to the wall 4 rows of 2.4 mm in the snapped mesh, 7 rows of 1.6 mm with cut cells; no wall layers |
| Fluid and model | as tutorials/multiphaseEuler/wallBoilingIATE |
| Boundaries | inlet: liquid at 1.75 m/s and 341.67 K; outlet: pressure 26.2 bar; wall: heated with 73.89 kW/m2 |
| Start | as there |
| Numerics | transient, 4 s, flow "Several phases" with the preset "Boiling pipe" (the models of the OpenFOAM example wallBoilingIATE) |
| End | steady |

## Reference

experiment DEBORA (J. Garnier, E. Manon, G. Cubizolles, Multiphase Sci. Technol. 13 (2001) 1); data shipped with OpenFOAM 14 (validation/exptData)

Why this tolerance: model scatter 20 %

Data: [debora1_expt.csv](../../references/data/debora1_expt.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run wall_boiling`. Set-ups without the mesh: `setup/`.
