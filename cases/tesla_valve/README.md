# Tesla's valve: a pipe without moving parts that likes one direction

A channel with eleven loops, patented by Nikola Tesla in 1920. One way the water runs through almost straight; the other way every loop turns part of it round
and throws it against the rest, and the channel needs about twice the pressure for the same flow. At slow flow both ways cost the same.

[All cases](../../README.md)

## Result

## What to know

The outline is read off the picture of the channel in the paper (references/tesla_outline.py). Hydraulic diameter 7.9 mm (paper: 8 mm), mean width 10.2 mm (paper: 9 mm).
The flow rate is the one of the paper's Reynolds number, so the flow in the slightly wider drawing is the same in litres per second.

## Set-up

|  |  |
| --- | --- |
| Physics | laminar flow that turns unsteady |
| Solver module | incompressibleFluid |
| Mesh | channel 300 mm long, half of its depth of 19 mm; cells 0.5 mm (6 across the narrow loops), no wall layers |
| Fluid and model | water-like liquid, laminar equations, kinematic viscosity 0.89e-6 m2/s; Re = U D / nu on the mean speed U = Q / (w d) with D 8 mm, w 9 mm, d 19 mm as in the paper |
| Boundaries | flow rate in at one end, pressure at the other, then turned round on the same mesh; symmetry at half depth; walls |
| Start | at rest |
| Numerics | Re 100: steady; Re 500: transient, 2nd order in time, both directions one after the other in one run |
| End | Re 500: about two flow-through times per direction, mean over the second one |

Not possible in the GUI, done by hand: nothing.

## Reference

Q. M. Nguyen, J. Abouezzi, L. Ristroph, Early turbulence and pulsatile flows enhance diodicity of Tesla's macrofluidic valve, Nature Communications 12, 2884 (2021), https://pmc.ncbi.nlm.nih.gov/articles/PMC8128925. Read at the source: diodicity 2.0 at Re 500, about 2 for Re 300 to 1500, close to 1 up to Re of about 100.

Why this tolerance: 20 % at Re 500: the outline is traced from a small picture. The hydraulic diameter of the tracing is 7.9 mm (paper 8 mm), but its mean width is 10.2 mm (paper 9 mm). At Re 100 the paper says "close to unity" without a number: 0.25 either way.
