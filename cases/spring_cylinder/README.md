# Cylinder on a spring, moved by the liquid

The same cylinder and vessel, but now the cylinder hangs on a spring and is free to move along x. It gets a push of 0.02 m/s; the liquid slows the swing
(from 1.5 Hz in a vacuum to 0.99 Hz) and damps it. The liquid that moves along weighs more than the cylinder, which is a hard test for the coupling.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f_damped | 0.99004 | Hz | 0.9889 | -0.11 % | 0.9908 | +0.08 % | 2 % |
| log_decrement | 0.96786 | - | 0.979 | +1.15 % | 0.9724 | +0.47 % | 8 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 14852 | 0.889 | 1600 | - | 4 cores, 409 s | steady (-0.093 MB per 100 steps) | - |
| cut | pass | 15041 | 2.53 | 1600 | - | 4 cores, 394 s | steady (-0.2 MB per 100 steps) | - |

![results against the reference](figure.png)

Place of the cylinder over time; black: decay and frequency of the theory, drawn through the second peak of the snapped run.

## What to know

The liquid pushes back on every correction of the cylinder's acceleration, so the corrections inside a time step have to be relaxed. The GUI does this by itself for a light body
(factor 0.71 here). Earlier runs with the usual 0.9 gave the same on cut cells (frequency +0.1 %, decrement +0.4 %), and with 0.5 set by hand on the snapped mesh (-0.1 %, +1.1 %).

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
| Physics | body moved by the flow (rigid body motion) |
| Solver module | incompressibleFluid |
| Mesh | one cell thick, cells 1.25 mm (40 across the gap), no layers; the cells between cylinder and vessel stretch |
| Fluid and model | as above; body 15.708 kg/m, spring 1395.3 N/m (times 0.02 m), free along x only |
| Boundaries | vessel: wall; cylinder: moved by the flow, 15.708 kg and spring 1395.3 N/m per metre of length |
| Start | body starts at the spring's rest point with 0.02 m/s |
| Numerics | transient, backward in time, Courant number at most 0.5; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate") |
| End | 4 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (same force law with a complex frequency)

Why this tolerance: the added mass equals the body mass: strong coupling, a hard test of the mover

Run with Tessera 7dd1d240, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run spring_cylinder`. Set-ups without the mesh: `setup/`.
