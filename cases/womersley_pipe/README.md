# Pulsating pipe flow

The pressure at one end of a short pipe swings to and fro as a cosine, the other end stays at 0. The liquid follows late and with a profile that is flat in the middle
(Womersley number 4). Speed on the axis, its delay and the flow rate are known exactly.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| u_centre_amplitude | 0.015401 | m/s | 0.01511 | -1.92 % | 0.01469 | -4.60 % **miss** | 2 % |
| u_centre_phase | -80.948 | deg | -80.85 | +0.13 % | -81.14 | -0.24 % | 2 % |
| Q_amplitude | 2.7732e-06 | m3/s | 2.747e-06 | -0.95 % | 2.683e-06 | -3.24 % **miss** | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 17472 | 0.823 | 1200 | - | 2 cores, 106 s | steady (-0.017 MB per 100 steps) | -9.4e-10 |
| cut | **miss** | 20193 | 3.49 | 1200 | - | 2 cores, 129 s | steady (-0.093 MB per 100 steps) | -1.5e-09 |

- snapped, phase of the flow rate (deg), exact -65.57: -65.61

- cut, phase of the flow rate (deg), exact -65.57: -65.92

**long**: the same with a pipe three times as long, everything read in the middle of it (a check of what the open ends do, not part of the judged case)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| u_centre_amplitude | 0.015401 | m/s | 0.01527 | -0.83 % | 0.01517 | -1.50 % | 2 % |
| u_centre_phase | -80.948 | deg | -80.92 | +0.04 % | -81.16 | -0.27 % | 2 % |
| Q_amplitude | 2.7732e-06 | m3/s | 2.768e-06 | -0.20 % | 2.747e-06 | -0.95 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 53872 | 0.823 | 1200 | - | 3 cores, 238 s | steady (-0.85 MB per 100 steps) | 3.9e-09 |
| cut | pass | 59193 | 3.49 | 1200 | - | 3 cores, 276 s | steady (-0.14 MB per 100 steps) | -1.8e-08 |

- snapped, phase of the flow rate (deg), exact -65.57: -65.58

- cut, phase of the flow rate (deg), exact -65.57: -65.69

![results against the reference](figure.png)

Speed on the axis over the last period, and (on the right) the profile at the end of the run, where the pressure is at its peak again.

## What to know

**Why the cut cells miss.** The liquid moves about 10 mm to and fro, half the length of this pipe, so what leaves at an open end comes back in. OpenFOAM lets it come back with the speed the cells at the end have
at that moment, and small differences there grow from period to period: at the peak of the pressure the speed on the axis is even from the inlet to three quarters of the pipe and then falls from 2.3 to 1.0 mm/s at the outlet (snapped: from 2.4 to 2.1).
In a pipe three times as long, read in its middle, both meshes with the same cells stay within the tolerances (cut cells -1.5 % and -0.9 %, "long" above). So it is the open ends of the short pipe, which the cut cells upset more, not the cells at the wall.

Amplitude and delay come from a sine fitted to the last of three periods. The GUI warns that nothing drives the flow (it looks for an inlet); the run was started all the same.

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
| Physics | laminar, unsteady, time-varying boundary |
| Solver module | incompressibleFluid |
| Mesh | 3D pipe of 20 mm, 20 mm long; cells 0.8 mm (25 across) and 3 wall layers, the first 0.15 mm, growth 1.2 |
| Fluid and model | laminar, rho 1000, nu 1e-5; Womersley number 4 |
| Boundaries | inlet: pressure outlet with p = 0.4 Pa x cos(2 pi t / 3.927 s); outlet: 0 Pa; both let flow in; wall |
| Start | at rest |
| Numerics | transient, backward in time, Courant number at most 0.5, 400 steps a period; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate") |
| End | 3 periods, judged on the last |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (J. R. Womersley, J. Physiol. 127 (1955) 553)

Why this tolerance: second order in time: below 1 %

Data: [womersley_pipe.csv](../../references/data/womersley_pipe.csv)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run womersley_pipe`. Set-ups without the mesh: `setup/`.
