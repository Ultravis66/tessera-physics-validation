# Hot ball cooling in air

A steel ball of 100 mm at 400 K is cooled by air of 300 K with a heat transfer coefficient that makes the Biot number 1: the inside is then clearly warmer than the
surface. The exact solution is a series (Heisler chart).

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| theta_centre(Fo 1) | 0.10798 | - | 0.1069 | -0.0011  | 0.1076 | -0.00042  | 0.01  |
| theta_surface(Fo 1) | 0.06874 | - | 0.0685 | -0.00024  | 0.06852 | -0.00022  | 0.01  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 3280 | 1.49 | 600 | - | 1 core, 6 s | too short | - |
| cut | pass | 4527 | 2.93 | 600 | - | 1 core, 7 s | too short | - |

![results against the reference](figure.png)

Share of the starting temperature difference that is left in the middle and on the surface, over the Fourier number (time x diffusivity / radius squared).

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
| Physics | heat conduction in a solid, unsteady |
| Solver module | solid |
| Mesh | 3D ball, cells 5 mm (20 across), no layers |
| Fluid and model | steel: kappa 16.2, rho 8000, Cp 500 |
| Boundaries | surface: convection h 324 W/(m2 K) (Biot number 1), air 300 K |
| Start | 400 K |
| Numerics | transient, backward, 2 s steps |
| End | 1200 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (series solution; Heisler chart)

Why this tolerance: conduction: below 1 %

Data: [sphere_cooling.csv](../../references/data/sphere_cooling.csv)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run sphere_cooling`. Set-ups without the mesh: `setup/`.
