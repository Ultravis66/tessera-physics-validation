# Tesla's valve: a pipe without moving parts that likes one direction

A channel with eleven loops, patented by Nikola Tesla in 1920. One way the water runs through almost straight; the other way every loop turns part of it round
and throws it against the rest, and the channel needs about twice the pressure for the same flow. At slow flow both ways cost the same.

[All cases](../../README.md)

## Result

**re500**: Reynolds number 500, unsteady

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| diodicity | 2 | - | 3.608 | +80.39 % **miss** | 4.122 | +106.09 % **miss** | 20 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 62156 | 3.48 | 5229 | 0.0012 s | 4 cores, 925 s | steady (-0.074 MB per 100 steps) | -1.3e-10 |
| cut | **miss** | 150848 | 3.49 | 10467 | 0.00049 s | 4 cores, 4483 s | steady (-0.017 MB per 100 steps) | 1.1e-12 |

- snapped, pressure drop the easy way (Pa): 22.653

- snapped, pressure drop backward (Pa): 81.73

- cut: stopped at the time limit of 45 minutes

- cut, pressure drop the easy way (Pa): 23.971

- cut, pressure drop backward (Pa): 98.803

**re500narrow**: Reynolds number 500, every wall moved 0.36 mm into the channel (mean width 9 mm as in the paper), 4 s per direction, snapped only

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| diodicity | 2 | - | 2.483 | +24.15 % **miss** | - | - | 20 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 63062 | 3.5 | 3243 | 0.0006 s | 4 cores, 564 s | steady (-0.099 MB per 100 steps) | -3.7e-10 |

- snapped, pressure drop the easy way (Pa): 28.815

- snapped, pressure drop backward (Pa): 71.549

**re500fine**: Reynolds number 500, finer mesh, 4 s per direction, snapped only

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| diodicity | 2 | - | 4.137 | +106.83 % **miss** | - | - | 20 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 193090 | 3.49 | 3413 | 0.0012 s | 4 cores, 1893 s | steady (-0.39 MB per 100 steps) | 2.8e-10 |

- snapped, pressure drop the easy way (Pa): 23.868

- snapped, pressure drop backward (Pa): 98.73

**re100**: Reynolds number 100, steady

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| diodicity | 1 | - | 1.283 | +0.28  **miss** | 1.184 | +0.18  | 0.25  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 62156 | 3.48 | 513 | - | 4 cores, 82 s | steady (+0.092 MB per 100 steps) | 4.8e-09 |
| cut | pass | 150848 | 3.49 | 668 | - | 4 cores, 239 s | steady (-1.8 MB per 100 steps) | 1.1e-09 |

- snapped, pressure drop the easy way (Pa): 2.3392

- snapped, pressure drop backward (Pa): 3.0004

- cut, pressure drop the easy way (Pa): 2.3713

- cut, pressure drop backward (Pa): 2.8069

![results against the reference](figure.png)

Pressure needed to push the flow through, the easy way and backward (Reynolds number 500), each started from rest.

## What to know

**This case is no proof either way, neither its misses nor its pass.** The outline was traced from a small picture in the paper, and the result depends strongly on it.

The traced channel has a hydraulic diameter of 7.9 mm (paper: 8 mm) but a mean width of 10.2 mm (paper: 9 mm). Both cannot be right at once, so the tracing is off by some tenths of a millimetre.
The flow rate is the one of the paper's Reynolds number, in litres per second.

The published result is the first one (re500). Two side runs, both snapped, looked for the reason of the miss:

- Finer mesh (re500fine): 4.14 instead of 3.61, further from the paper and level with the cut cells (4.12). So the cells do not explain the miss; this drawing gives about 4.1, and the first snapped mesh was too coarse for it.
- Every wall moved 0.36 mm into the channel, which makes the mean width 9 mm (re500narrow): 2.48 on the coarser mesh, still a miss. A third of a millimetre changes the result by a third. The hydraulic diameter is then 7.0 mm, so this is not the paper's channel either.

The shape is therefore the most likely reason, but this is not proven. A test would need the drawing of the channel itself.

The backward run on cut cells was stopped by the time limit at 7.1 of 10 s; its pressure had been steady since about 2 s.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_re500_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_re500_cut.png)

The flow, snapped

![flow snapped](flow_re500_snapped.png)

The flow, cut cells

![flow cut](flow_re500_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | laminar flow that turns unsteady |
| Solver module | incompressibleFluid |
| Mesh | channel 300 mm long, half of its depth of 19 mm; cells 0.7 mm (4 to 5 across the narrow loops), 0.5 mm in the finer mesh, no wall layers |
| Fluid and model | water-like liquid, laminar equations, kinematic viscosity 0.89e-6 m2/s; Re = U D / nu on the mean speed U = Q / (w d) with D 8 mm, w 9 mm, d 19 mm as in the paper |
| Boundaries | flow rate in at one end, pressure at the other, and the other way round in a second run; symmetry at half depth; walls |
| Start | at rest |
| Numerics | Re 100: steady; Re 500: transient, 2nd order in time; the two directions are two runs on the same mesh |
| End | Re 500: 10 s per direction, about two flow-through times, mean over the second half; finer mesh: 4 s per direction, mean over the last 2 s (the pressure is steady from 2 s on) |

Not possible in the GUI, done by hand: nothing.

## Reference

Q. M. Nguyen, J. Abouezzi, L. Ristroph, Early turbulence and pulsatile flows enhance diodicity of Tesla's macrofluidic valve, Nature Communications 12, 2884 (2021), https://pmc.ncbi.nlm.nih.gov/articles/PMC8128925. Read at the source: diodicity 2.0 at Re 500, about 2 for Re 300 to 1500, close to 1 up to Re of about 100.

Why this tolerance: 20 % at Re 500: the outline is traced from a small picture. The hydraulic diameter of the tracing is 7.9 mm (paper 8 mm), but its mean width is 10.2 mm (paper 9 mm). At Re 100 the paper says "close to unity" without a number: 0.25 either way.

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run tesla_valve`. Set-ups without the mesh: `setup/`.
