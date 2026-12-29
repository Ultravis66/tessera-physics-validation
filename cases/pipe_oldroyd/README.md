# Elastic liquid set in motion in a pipe

A liquid with elasticity (a thin solvent with dissolved polymer, relaxation time 0.1 s) stands still in a pipe when a pressure difference is switched on. The polymer needs time to build up its stress,
so the liquid first shoots past its final speed by a factor of 2.5, swings back and then settles. The exact solution is a series.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| overshoot | 2.5052 | - | 2.499 | -0.26 % | 2.489 | -0.65 % | 3 % |
| t_overshoot | 0.08 | s | 0.07753 | -3.09 % | 0.07792 | -2.60 % | 5 % |
| u_centre_steady | 0.02 | m/s | 0.01978 | -1.10 % | 0.02 | +0.01 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 10560 | 1.32 | 7500 | - | 3 cores, 382 s | steady (-0.028 MB per 100 steps) | -3.5e-09 |
| cut | pass | 12761 | 3.45 | 7500 | - | 3 cores, 559 s | steady (-0.021 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Speed on the axis after the pressure is switched on; black: exact.

## What to know

The GUI has no field of its own for elastic liquids. The model comes from its list "Any OpenFOAM model" (Laminar stress model, Maxwell).
**The stress at the open ends had to be set by hand in that list.** The first runs took the condition the solver set-up writes by itself (inletOutlet with the value 0): liquid that comes in then carries no stress and needs a while to build it up again.
It moves about 2 mm in one relaxation time, a tenth of this short pipe, so the resistance was too small. Those runs missed: overshoot -10.5 / -10.2 %, final speed +12.8 / +11.8 % (cut cells / snapped).
With zeroGradient at both ends, and nothing else changed, the results above come out. The exact solution is for an endless pipe, where the stress is the same all along, and that is what zeroGradient says; so the change makes the case fit its reference, it does not tune the result.
The time of the overshoot is 2.6 to 3.1 % early in both meshes (tolerance 5 %). No finer mesh or step was run to find out why.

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
| Physics | viscoelastic (Maxwell with solvent = Oldroyd-B) |
| Solver module | incompressibleFluid |
| Mesh | pipe of 20 mm diameter and 20 mm length, cells 0.8 mm (25 across), no wall layers |
| Fluid and model | solvent nu 1e-4, nuM 9e-4, lambda 0.1 s |
| Boundaries | both ends: pressure outlet with backflow "Allow backflow", pressure difference 0.016 m2/s2 times the density from time 0 on; wall: no slip |
| Start | at rest, sigma 0 |
| Numerics | transient, step 0.2 ms, second order in time (backward), laminar stress model "Maxwell" with the solvent as the ordinary viscosity |
| End | 1.5 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (series, checked by a second numerical method; problem of N. D. Waters, M. J. King, Rheol. Acta 9 (1970) 345 for the channel)

Why this tolerance: the stress has no diffusion of its own

Data: [pipe_oldroyd.csv](../../references/data/pipe_oldroyd.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run pipe_oldroyd`. Set-ups without the mesh: `setup/`.
