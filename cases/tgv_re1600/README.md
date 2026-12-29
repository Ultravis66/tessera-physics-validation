# Taylor-Green vortex, Re 1600

Large even vortices stretch each other, break up into turbulence and die away. How fast the energy goes, and when it goes fastest (after about 9 s), is a standard test for large-eddy simulation (LES).
One eighth of the periodic box is enough: its sides are planes of symmetry.

[All cases](../../README.md)

## Result

**WALE**: the LES model WALE, 64 cells each way

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| peak_dissipation | 0.01293 | - | 0.01338 | +3.52 % | 0.01335 | +3.26 % | 10 % |
| t_peak | 8.85 | s | 8.4 | -5.08 % | 8.4 | -5.08 % | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 262144 | 7.7e-06 | 1200 | - | 8 cores, 1366 s | steady (-0.4 MB per 100 steps) | - |
| cut | pass | 274480 | 3 | 1200 | - | 8 cores, 880 s | steady (-1.6 MB per 100 steps) | - |

- snapped, energy at the start (exact 0.125): 0.125

- snapped, energy left at the end (all eddies resolved: 0.0537): 0.051235

- cut, energy at the start (exact 0.125): 0.125

- cut, energy left at the end (all eddies resolved: 0.0537): 0.051185

**WALE_linear**: WALE, 64 cells each way, plain linear scheme for the velocity (cut cells only)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| peak_dissipation | 0.01293 | - | - | - | 0.01368 | +5.83 % | 10 % |
| t_peak | 8.85 | s | - | - | 8.48 | -4.18 % | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cut | pass | 274480 | 3 | 1200 | - | 8 cores, 1255 s | steady (-1.3 MB per 100 steps) | - |

- cut, energy at the start (exact 0.125): 0.125

- cut, energy left at the end (all eddies resolved: 0.0537): 0.050455

**WALE_32**: the LES model WALE, 32 cells each way

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| peak_dissipation | 0.01293 | - | 0.01029 | -20.45 % **miss** | 0.01042 | -19.44 % **miss** | 10 % |
| t_peak | 8.85 | s | 5.38 | -39.21 % **miss** | 5.44 | -38.53 % **miss** | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 32768 | 7.82e-06 | 1200 | - | 4 cores, 244 s | steady (-1.4 MB per 100 steps) | - |
| cut | **miss** | 35863 | 2.33 | 1200 | - | 4 cores, 270 s | steady (-1.3 MB per 100 steps) | - |

- snapped, energy at the start (exact 0.125): 0.125

- snapped, energy left at the end (all eddies resolved: 0.0537): 0.058302

- cut, energy at the start (exact 0.125): 0.125

- cut, energy left at the end (all eddies resolved: 0.0537): 0.054258

**Smagorinsky_32**: the LES model of Smagorinsky, 32 cells each way

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| peak_dissipation | 0.01293 | - | 0.01112 | -13.97 % **miss** | 0.01123 | -13.17 % **miss** | 10 % |
| t_peak | 8.85 | s | 5.48 | -38.08 % **miss** | 5.5 | -37.85 % **miss** | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 32768 | 7.82e-06 | 1200 | - | 4 cores, 232 s | steady (-0.075 MB per 100 steps) | - |
| cut | **miss** | 35863 | 2.33 | 1200 | - | 4 cores, 270 s | steady (-1.1 MB per 100 steps) | - |

- snapped, energy at the start (exact 0.125): 0.125

- snapped, energy left at the end (all eddies resolved: 0.0537): 0.050751

- cut, energy at the start (exact 0.125): 0.125

- cut, energy left at the end (all eddies resolved: 0.0537): 0.049381

**kEqn_32**: the LES model with an equation for the energy of the small eddies, 32 cells each way

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| peak_dissipation | 0.01293 | - | 0.01085 | -16.08 % **miss** | 0.01098 | -15.10 % **miss** | 10 % |
| t_peak | 8.85 | s | 5.44 | -38.53 % **miss** | 5.5 | -37.85 % **miss** | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 32768 | 7.82e-06 | 1200 | - | 4 cores, 227 s | steady (-0.22 MB per 100 steps) | - |
| cut | **miss** | 35863 | 2.33 | 1200 | - | 4 cores, 246 s | steady (-0.23 MB per 100 steps) | - |

- snapped, energy at the start (exact 0.125): 0.125

- snapped, energy left at the end (all eddies resolved: 0.0537): 0.051783

- cut, energy at the start (exact 0.125): 0.125

- cut, energy left at the end (all eddies resolved: 0.0537): 0.049803

**laminar_32**: no model, 32 cells each way: what the cells and the scheme do alone

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| peak_dissipation | 0.01293 | - | 0.009738 | -24.69 % **miss** | 0.00991 | -23.35 % **miss** | 10 % |
| t_peak | 8.85 | s | 5.3 | -40.11 % **miss** | 5.36 | -39.44 % **miss** | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 32768 | 7.82e-06 | 1200 | - | 4 cores, 224 s | steady (-0.67 MB per 100 steps) | - |
| cut | **miss** | 35863 | 2.33 | 1200 | - | 4 cores, 248 s | steady (-0.79 MB per 100 steps) | - |

- snapped, energy at the start (exact 0.125): 0.125

- snapped, energy left at the end (all eddies resolved: 0.0537): 0.060415

- cut, energy at the start (exact 0.125): 0.125

- cut, energy left at the end (all eddies resolved: 0.0537): 0.055978

**WALE_32_linear**: WALE, 32 cells each way, plain linear scheme

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| peak_dissipation | 0.01293 | - | 0.01014 | -21.60 % **miss** | 0.01013 | -21.68 % **miss** | 10 % |
| t_peak | 8.85 | s | 5.62 | -36.50 % **miss** | 5.54 | -37.40 % **miss** | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 32768 | 7.82e-06 | 1200 | - | 4 cores, 219 s | steady (+0.012 MB per 100 steps) | - |
| cut | **miss** | 35863 | 2.33 | 1200 | - | 4 cores, 290 s | steady (-0.052 MB per 100 steps) | - |

- snapped, energy at the start (exact 0.125): 0.125

- snapped, energy left at the end (all eddies resolved: 0.0537): 0.055131

- cut, energy at the start (exact 0.125): 0.125

- cut, energy left at the end (all eddies resolved: 0.0537): 0.051641

**laminar_32_linear**: no model, 32 cells each way, plain linear scheme

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| peak_dissipation | 0.01293 | - | 0.009801 | -24.20 % **miss** | 0.01025 | -20.72 % **miss** | 10 % |
| t_peak | 8.85 | s | 7.68 | -13.22 % **miss** | 8.9 | +0.56 % | 6 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 32768 | 7.82e-06 | 1200 | - | 4 cores, 205 s | steady (-0.24 MB per 100 steps) | - |
| cut | **miss** | 35863 | 2.33 | 1200 | - | 4 cores, 233 s | steady (-0.3 MB per 100 steps) | - |

- snapped, energy at the start (exact 0.125): 0.125

- snapped, energy left at the end (all eddies resolved: 0.0537): 0.056579

- cut, energy at the start (exact 0.125): 0.125

- cut, energy left at the end (all eddies resolved: 0.0537): 0.052548

![results against the reference](figure.png)

Loss of energy over time: minus the slope of the mean kinetic energy, from fields saved every 0.2 s.

## What to know

Both meshes pass, with nearly the same curve: the kind of mesh does not matter here, because the box has only flat sides.
**The energy goes a little too early.** Between 3 and 7 s the runs lose up to about half as much again as the calculation that resolves all eddies, and the peak comes 0.45 s too soon (5.1 %, the limit is 6 %). The later loss is then too small.
**That comes from the size of the cells, not from the LES model.** The extra runs have half the cells each way. At 5.4 s all of them lose about twice as much energy as they should, and each misses at least one of the two limits: with WALE, with Smagorinsky, with the equation for the energy of the small eddies, and also without any model. The models add 5 to 15 % to the loss at that time. Do not use this flow with 32 cells each way.
**The scheme.** The plan of the case says linear for the velocity. The GUI writes LUST for LES (one quarter upwind), and the first runs used that; they are the ones that count. A run with plain linear (chosen in the GUI's list of schemes) passes as well: the peak is 5.8 % too high and 4.2 % too early.
**Time.** The run with cut cells took 15 minutes on 8 cores, the snapped one 23 minutes on a PC that was busy with other runs. The memory was steady in all runs, with every model.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_WALE_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_WALE_cut.png)

The flow, snapped

![flow snapped](flow_WALE_snapped.png)

The flow, cut cells

![flow cut](flow_WALE_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | LES (WALE, Smagorinsky, k equation; no model as a control) |
| Solver module | incompressibleFluid |
| Mesh | 3D box of 3.1416 m, cells 0.0491 m (64 each way), no layers; the extra runs that compare the models: 0.0982 m (32 each way) |
| Fluid and model | nu 1/1600 |
| Boundaries | all six sides: symmetry |
| Start | u = sin x cos y cos z, v = -cos x sin y cos z, w = 0 |
| Numerics | transient, backward in time, step 0.01 s, 2 outer loops in each step; velocity: LUST, three quarters linear and one quarter upwind of second order (what the GUI writes for LES with "accurate"); extra runs: plain linear, chosen in its list of schemes |
| End | 12 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own pseudo-spectral calculation with the symmetries of the flow (refs/tgv_spectral.py, equal to 192^3 and 256^3 periodic boxes); literature puts the peak at about t = 9: M. E. Brachet et al., J. Fluid Mech. 130 (1983) 411; W. M. van Rees et al., J. Comput. Phys. 230 (2011) 2794

Why this tolerance: 64^3 per eighth resolves most of the flow; LES models are known to dissipate too early

Data: [tgv_re1600_n128.csv](../../references/data/tgv_re1600_n128.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run tgv_re1600`. Set-ups without the mesh: `setup/`.
