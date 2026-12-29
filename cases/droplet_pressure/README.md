# Drop at rest: the pressure inside

A water drop of 4 mm floats in air without gravity. Surface tension raises the pressure inside by 2 sigma / R = 70 Pa. The curvature of the surface comes from the
phase fraction, so the solver also makes small false currents; their speed is reported.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dp | 70 | Pa | 59.23 | -15.39 % **miss** | 59.07 | -15.61 % **miss** | 5 % |
| spurious_speed | 0 | m/s | 0.2442 | +0.24 m/s **miss** | 0.4722 | +0.47 m/s **miss** | 0.1 m/s |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 54872 | 0.128 | 317 | 1.2e-06 s | 4 cores, 76 s | steady (+0.8 MB per 100 steps) | 3e-09 (liquid) |
| cut | **miss** | 68828 | 2.25 | 542 | 1.2e-06 s | 4 cores, 137 s | steady (-2.8 MB per 100 steps) | 9e-09 (liquid) |

- snapped, pressure jump at the saved times (Pa): [59.6, 58.96, 59.12]

- cut, pressure jump at the saved times (Pa): [59.26, 58.81, 59.15]

![results against the reference](figure.png)

Pressure against the distance from the middle of the drop.

## What to know

Both runs miss by about the same amount, 15 to 16 % too low, so the kind of mesh is not the reason. It is not the mesher either: an eighth of the drop on a plain mesh of
cubes made with OpenFOAM's own blockMesh gives the same (59.0 Pa with 0.25 mm cells; a side calculation, not part of the results). Tried there as well:
finer cells: 57.9 Pa with 0.5 mm, 59.0 with 0.25 mm, 61.2 with 0.17 mm, 61.5 with 0.125 mm (16 cells over the radius), still 12 % low, with false currents of about 0.27 m/s;
other schemes for the surface at 0.25 mm: PLIC 58.4, MPLIC 58.5, less compression (0.25 instead of 1) 62.3 Pa. None of them comes within the tolerance of 5 %.
The time step is not the reason: steps left to the Courant number, a fixed 0.02 ms and the GUI's own limit for surface tension (used here) all give 59 Pa. The place where the pressure is taken is not
the reason either: the figure shows it even inside and outside the drop, and this is a full ball in 3D, so 2 sigma / R holds. The cause is not proved. What is left, and likely, is the way the solver gets the curvature from the phase fraction.
For a small drop like this one, count on a pressure that is 10 to 15 % too low.
A smoother start does not help either: Tessera now gives the cells that the drop cuts at the start their true share of water, instead of all or nothing. The pressure went from 58.7 to 59.2 Pa (snapped) and from 59.2 to 59.1 Pa (cut cells). The runs shown have the new start.
The evaluation was corrected on 2026-12-29: it now takes the centres of the cells as OpenFOAM works them out (before, they were up to 0.03 mm off in 74 cells of the cut mesh, less in the snapped one). No number moved by that.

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
| Physics | surface tension |
| Solver module | incompressibleVoF |
| Mesh | 3D box of 10 mm, cells 0.25 mm (8 over the radius), no layers; the drop touches no wall, so the two kinds differ only at the outside |
| Fluid and model | water drop in air, sigma 0.07, no gravity |
| Boundaries | all six sides open to the air |
| Start | region: sphere radius 2 mm |
| Numerics | transient, capillary time step |
| End | 0.02 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (Young-Laplace)

Why this tolerance: interFoam-type curvature is known to give the jump some percent low; spurious currents are expected

Run with Tessera 84262684, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run droplet_pressure`. Set-ups without the mesh: `setup/`.
