# Dye and age of the water in a laminar pipe

Water with a dye (Schmidt number 5) flows through a pipe of 20 mm at Reynolds number 20; the wall takes the dye up, so its concentration there is 0. Far from the inlet the
mean concentration falls evenly on a log scale: the Sherwood number is 3.657, as for heat. The age of the water at the outlet, weighted with the flow, is the volume over the flow rate: 400 s.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sh_developed | 3.6568 | - | 3.662 | +0.13 % | 3.659 | +0.07 % | 2 % |
| mean_age_outlet | 400 | s | 398.7 | -0.32 % | 398.7 | -0.32 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 14364 | 0.333 | 1500 | - | 2 cores, 64 s | steady (-0.23 MB per 100 steps) | 0 |
| cut | pass | 16589 | 3 | 1500 | - | 2 cores, 76 s | steady (-0.08 MB per 100 steps) | -1.1e-09 |

![results against the reference](figure.png)

Mixed mean of the dye along the pipe (log scale), and the mean age of the water passing each section.

## What to know

Dye and age come from "Additional models and settings": the function objects scalarTransport and age. The wall value of the dye is set with "Any OpenFOAM condition..." because the GUI starts the dye
with a wall that lets nothing through. The Monitors do not offer the dye as a quantity, so both are read from the saved fields.

**The age needs its switch "diffusion".** In a first run the age was left as the GUI adds it, without diffusion. Snapped cells gave 399.7 s, cut cells 66 s in place of 400 s: the equation solver for the age ran away
in the smallest cells ("solution singularity" and residuals of 1e17 in the log), and nothing else warned. With "diffusion" on, as here, or with an upwind scheme for the age it settles on both meshes. The mean age at the outlet
is volume / flow rate with or without diffusion.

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
| Physics | passive scalar, residence time |
| Solver module | incompressibleFluid |
| Mesh | wedge of 2 degrees, one cell thick, cells 0.5 mm (20 over the radius), no wall layers |
| Fluid and model | rho 1000, nu 1e-6, 0.001 m/s: Re 20, Schmidt number 5 |
| Boundaries | inlet: 0.001 m/s (parabola), dye 1; wall: dye 0; outlet: pressure |
| Start | 0 |
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"); dye and age as function objects beside the flow |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py

Why this tolerance: as pipe_heat_wall_T

Data: [graetz.csv](../../references/data/graetz.csv)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run pipe_scalar_age`. Set-ups without the mesh: `setup/`.
