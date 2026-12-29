# Shock diamonds: the Mach disk of a jet

Air leaves a round nozzle at the speed of sound with much more pressure than the air outside. It overshoots, gets very thin and fast, and is stopped by a flat round
shock across the jet: the Mach disk, the bright spot in rocket and jet exhausts. Its distance from the nozzle follows a simple measured law.

[All cases](../../README.md)

## Result

**npr10**: total pressure 10 times the outer pressure

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| x_disk_over_D | 2.0412 | - | 2.084 | +2.07 % | 2.089 | +2.33 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 27196 | 0.573 | 32000 | - | 4 cores, 1311 s | steady (+0.022 MB per 100 steps) | 0.0085 |
| cut | pass | 27597 | 1.6 | 32000 | - | 4 cores, 1307 s | steady (-0.011 MB per 100 steps) | -0.0015 |

- snapped, the disk moves to and fro by (standard deviation, in D): 0.11494

- snapped, moments in the mean: 17.0

- snapped, mean of the first and of the second half of them (in D): 2.063 and 2.102

- cut, the disk moves to and fro by (standard deviation, in D): 0.10878

- cut, moments in the mean: 17.0

- cut, mean of the first and of the second half of them (in D): 2.069 and 2.107

**npr6**: total pressure 6 times the outer pressure

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| x_disk_over_D | 1.5811 | - | 1.526 | -3.49 % | 1.536 | -2.83 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 27196 | 0.573 | 32000 | - | 4 cores, 1101 s | steady (+0.029 MB per 100 steps) | -0.0092 |
| cut | pass | 27597 | 1.6 | 32000 | - | 4 cores, 1109 s | steady (+0.018 MB per 100 steps) | -0.0026 |

- snapped, the disk moves to and fro by (standard deviation, in D): 0.075073

- snapped, moments in the mean: 17.0

- snapped, mean of the first and of the second half of them (in D): 1.518 and 1.533

- cut, the disk moves to and fro by (standard deviation, in D): 0.076153

- cut, moments in the mean: 17.0

- cut, mean of the first and of the second half of them (in D): 1.523 and 1.549

![results against the reference](figure.png)

Mean pressure along the axis of the jet. Dotted: place of the Mach disk by the measured law.

## What to know

The time step is fixed (0.05 microseconds, Courant number about 0.3 in the jet). The automatic step of the solver came out 20 to 60 times shorter: OpenFOAM's shockFluid counts
the two side faces of the wedge as if sound crossed them, and at the axis these are a few micrometres apart.
A first set-up had the plane beside the nozzle open at a fixed pressure. The jet draws air in there, and with a fixed static pressure this inflow ran away after 0.3 ms (cut cells). The plane is now a wall
(a flange, 5 mm behind the mouth). A fixed static pressure at the far end failed too, when the first swirl of the jet passed it after 0.4 ms. The outer side and the far end now let still air in at its total pressure.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_npr10_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_npr10_cut.png)

The flow, snapped

![flow snapped](flow_npr10_snapped.png)

The flow, cut cells

![flow cut](flow_npr10_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | supersonic free jet with shocks |
| Solver module | shockFluid |
| Mesh | wedge one cell thick; nozzle radius 5 mm; cells 0.2 mm in the jet up to 35 mm from the mouth, 0.8 mm outside |
| Fluid and model | air as a perfect gas, gamma 1.4, no viscosity |
| Boundaries | nozzle mouth: sonic flow, total pressure 10 (6) times the outer pressure of 1 bar, total temperature 300 K; a flange 5 mm behind the mouth; outer side and far end open: air drawn in has a total pressure of 1 bar |
| Start | air at rest, 1 bar, 300 K |
| Numerics | transient, central-upwind (Kurganov), van Leer |
| End | mean over the second half of the run |

Not possible in the GUI, done by hand: nothing.

## Reference

x/D = sqrt(p0 / (2.4 p)), Crist, Sherman, Glass (AIAA Journal 1966) as eq. 5.2 in arXiv 2404.07329 (read there; the 1966 paper was not read). That paper compares it with its own runs and six sets of measurements and calls it less good below a pressure ratio of 5.

Why this tolerance: the paper that was read gives no error band ("good agreement"); 5 % is about the spread between this constant and the other common form 0.67 sqrt(p0/p), 4 % higher

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run mach_disk_jet`. Set-ups without the mesh: `setup/`.
