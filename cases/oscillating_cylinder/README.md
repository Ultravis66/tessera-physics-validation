# Cylinder swinging in a filled vessel

A cylinder of radius 50 mm swings to and fro (2 mm, 1 Hz) in the middle of a round vessel of radius 100 mm full of liquid. The force of the liquid has a part in
step with the acceleration (added mass) and a part in step with the speed (damping); both are known from the linear theory. The mesh moves with the cylinder.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| added_mass_coefficient | 2.4241 | - | 2.434 | +0.42 % | 2.416 | -0.32 % | 3 % |
| damping | 65.844 | N s/m2 | 66.71 | +1.31 % | 66.12 | +0.42 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 14852 | 0.889 | 1600 | - | 2 cores, 545 s | steady (-0.037 MB per 100 steps) | - |
| cut | pass | 15033 | 2.78 | 1600 | - | 4 cores, 583 s | steady (-0.073 MB per 100 steps) | - |

![results against the reference](figure.png)

Force of the liquid on the cylinder, per metre, over the last period.

## What to know

The first run with cut cells blew up within 5 steps (velocities of 60 m/s instead of 0.013 m/s), also when the mesh stood still and only the wall turned. Where the wall
runs along the grid, the flat mesh had a few cells that met in one point like slices of a cake (non-orthogonality 78 degrees). The tool that makes the flat mesh now puts such slices together
again; the run here is on a mesh made anew, with the same numerics as the snapped one.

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
| Physics | moving mesh, prescribed motion |
| Solver module | incompressibleFluid |
| Mesh | one cell thick, cells 1.25 mm (40 across the gap), no layers; the cells between cylinder and vessel stretch |
| Fluid and model | laminar, rho 1000, nu 4e-4 |
| Boundaries | vessel: wall; cylinder: "a body given by its walls", travel to and fro 2 mm along x, 1 Hz |
| Start | at rest |
| Numerics | transient, backward in time, linear (GUI "accurate"), Courant number at most 0.5; 400 steps a period |
| End | 4 periods, judged on the last |

Not possible in the GUI, done by hand: one cell thick mesh from the slab: tools/solver/flatten.py (flat), no button in the GUI

## Reference

own calculation, refs/references.py (linearised Navier-Stokes in the annulus; limits checked against Stokes 1851 and the inviscid added mass); problem of S. S. Chen, M. W. Wambsganss, J. A. Jendrzejczyk, J. Appl. Mech. 43 (1976) 325

Why this tolerance: amplitude 4 % of the radius: nonlinear part about 1 %

Run with Tessera 66e8578e, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run oscillating_cylinder`. Set-ups without the mesh: `setup/`.
