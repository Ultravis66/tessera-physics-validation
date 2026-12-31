# Decaying vortex in a turned box

One vortex fills a square box of 1 m and slips along its sides. It dies away by viscosity only, keeping its shape: an exact solution of the Navier-Stokes equations. After 2.5 s 37.3 % of its
energy is left. The box is turned by 20 degrees against the grid, so the sides cut the cells at every place, and what the numerical scheme adds or takes away shows directly.

[All cases](../../README.md)

## Result

**h20**: cells 0.02 m (50 across), time step 2 ms, 3 passes per time step

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E_end_over_E_start | 0.37271 | - | 0.3715 | -0.32 % | 0.3737 | +0.26 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 2436 | 0.855 | 1250 | - | 1 core, 45 s | steady (+0.073 MB per 100 steps) | - |
| cut | pass | 2559 | 2.53 | 1250 | - | 1 core, 44 s | steady (+0.039 MB per 100 steps) | - |

- snapped, energy at the start (exact 0.25): 0.25

- snapped, rate of decay, error (%): 0.32782

- cut, energy at the start (exact 0.25): 0.25

- cut, rate of decay, error (%): -0.25893

**h10**: cells 0.01 m, time step 1 ms, 3 passes per time step

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E_end_over_E_start | 0.37271 | - | 0.3727 | +0.00 % | 0.374 | +0.35 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 9888 | 0.762 | 2500 | - | 2 cores, 124 s | steady (-0.001 MB per 100 steps) | - |
| cut | pass | 10124 | 1.78 | 2500 | - | 2 cores, 136 s | steady (-0.007 MB per 100 steps) | - |

- snapped, energy at the start (exact 0.25): 0.25

- snapped, rate of decay, error (%): -0.0036214

- cut, energy at the start (exact 0.25): 0.25

- cut, rate of decay, error (%): -0.35124

![results against the reference](figure.png)

Energy that is left over time (left), and how much more that is than the exact solution keeps (right).

## What to know

**Why 3 passes per time step.** The first attempt had 1 pass per time step, which the GUI starts with. The vortex then died too slowly: +1.2 % (snapped) and +2.1 % (cut cells) at 0.02 m, limit 2 %.
Half the cells and half the time step brought nothing. Trials on the coarse cut mesh show where it comes from: a quarter of the time step gives -0.6 %, two passes -0.6 %, three -0.3 % in the rate of decay; eight pressure corrections,
purely linear convection, no slope limiter or Euler in time change nothing (-1.8 to -2.1 %). With one pass the flow is carried along with the flux of the step before. That error is of first order in time, whatever the time scheme,
and it adds energy; it goes with the time step over the cell size, so finer cells with the same Courant number do not help.
With 3 passes and nothing else changed all four runs are well inside the limit:

| cells | mesh | 1 pass | 3 passes |
|---|---|---|---|
| 0.02 m | snapped | +1.2 % | -0.3 % |
| 0.02 m | cut cells | +2.1 %, a miss | +0.3 % |
| 0.01 m | snapped | +1.5 % | 0.0 % |
| 0.01 m | cut cells | +2.1 %, a miss | +0.4 % |

The 3 passes were chosen after the first result was seen. What is left with cut cells does not shrink with the finer mesh; why was not looked into.

For a run that must keep its energy (decaying or oscillating flow, LES) set 2 or 3 passes, also at small Courant numbers.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_loops_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_loops_cut.png)

The flow, snapped

![flow snapped](flow_loops_snapped.png)

The flow, cut cells

![flow cut](flow_loops_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | laminar, unsteady; order of accuracy without walls |
| Solver module | incompressibleFluid |
| Mesh | one cell thick (a slab first, then flattened), no layers |
| Fluid and model | laminar, nu 0.01 |
| Boundaries | all four sides: symmetry (slip) |
| Start | u = sin(pi x') cos(pi y'), v = -cos(pi x') sin(pi y') in the turned axes |
| Numerics | transient, backward in time, Courant number 0.1; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate") |
| End | 2.5 s |

## Reference

own calculation, refs/references.py (exact solution of Navier-Stokes)

Why this tolerance: numerical dissipation shows directly

Data: [taylor_green_2d.csv](../../references/data/taylor_green_2d.csv)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run taylor_green_2d`. Set-ups without the mesh: `setup/`.
