# Ball in a very thin gas

Argon so thin that its atoms fly 100 ball diameters between two hits streams past a ball of 0.4 m at five times the thermal speed. No flow equations hold there; dsmcFoam follows a sample of the atoms.
Each atom that hits the ball leaves it with the temperature of the wall. The drag of such a "free molecular" flow is known exactly: drag coefficient 2.316.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cd | 2.3155 | - | 2.281 | -1.48 % | 2.277 | -1.65 % | 3 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 6520 | 2.04 | 1500 | - | 1 core, 322 s | steady (+0.54 MB per 100 steps) | - |
| cut | pass | 10046 | 3.38 | 1500 | - | 1 core, 308 s | steady (-0 MB per 100 steps) | - |

- snapped, force across the stream over the drag: 0.0011769

- snapped, change of the mean over the second half of the run (%): 0.070633

- cut, force across the stream over the drag: 0.000694

- cut, change of the mean over the second half of the run (%): -0.42906

![results against the reference](figure.png)

Drag coefficient of the ball, averaged from 3 ms on to the time shown.

## What to know

Both runs come out 1.5 % low. Part of that is the shape: with cells of 0.05 m the ball is a body of 300 to 400 flat faces, and its frontal area is 1.7 % (cut) and 0.6 % (snapped) smaller than that of the true ball,
which the drag coefficient is worked out with.

dsmcFoam has no form in the GUI: its files (those of OpenFOAM's tutorial, with the patches, the gas and the walls of this case) are typed into the file editor; dsmcInitialise and dsmcFoam are started with
"Run a program..." (Mesh tab). The drag is the force dsmcFoam's own field gives, added up by the function object "forces".
Its entry for the averaged force is "fD" in OpenFOAM 14; the tutorial still writes "fDName", which is passed over without a word: the forces are then those of single time steps and jump by 30 %.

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
| Physics | molecular gas (DSMC) |
| Solver module | dsmcFoam |
| Mesh | 3D box of 2 m round the ball, cells 0.1 m, 0.05 m at the ball (8 across), no layers |
| Fluid and model | argon, speed ratio 5, mean free path 100 ball diameters |
| Boundaries | the six sides of the box: free stream (1767 m/s, 300 K); ball: diffuse wall of 300 K |
| Start | free stream |
| Numerics | dsmcInitialise, then dsmcFoam: about 160 000 particles, steps of 10 microseconds to 15 ms (13 passages of the box), averaged from 3 ms on |
| End | - |

Not possible in the GUI, done by hand: the case files of dsmcFoam, written in the file editor (stand-alone solvers have no form)

## Reference

own calculation, refs/references.py (G. A. Bird, Molecular Gas Dynamics: free-molecule sphere)

Why this tolerance: statistical noise 1 %

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run dsmc_sphere`. Set-ups without the mesh: `setup/`.
