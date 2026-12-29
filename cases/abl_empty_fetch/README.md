# Wind profile over open ground

Wind blows over a kilometre of flat, open country. It comes in with the usual logarithmic profile and the turbulence that belongs to it. Nothing stands in its way, so it has to leave with the same profile (Richards and Hoxey 1993).
Every wind study of a building starts from this: if the empty country already changes the wind, the building stands in the wrong wind.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U(10 m) at the outlet | 5.6704 | m/s | 5.626 | -0.79 % | 5.675 | +0.09 % | 3 % |
| k(10 m) at the outlet | 0.53333 | m2/s2 | 0.5448 | +2.15 % | 0.5218 | -2.16 % | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 10196 | 0.684 | 668 | - | 2 cores, 12 s | steady (+0.23 MB per 100 steps) | 0 |
| cut | pass | 10148 | 2.25 | 605 | - | 2 cores, 12 s | steady (-0.15 MB per 100 steps) | 0 |

- snapped, largest k over the height at the outlet (exact 0.533): 0.560

- snapped, height of the lowest cell centre (m): 1.23

- cut, largest k over the height at the outlet (exact 0.533): 0.571

- cut, height of the lowest cell centre (m): 0.33

**capped**: as the GUI sets it up: nutMaxCoeff at OpenFOAM's own value, 1e5

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U(10 m) at the outlet | 5.6704 | m/s | 5.214 | -8.05 % **miss** | 5.267 | -7.11 % **miss** | 3 % |
| k(10 m) at the outlet | 0.53333 | m2/s2 | 0.3769 | -29.33 % **miss** | 0.3575 | -32.97 % **miss** | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 10196 | 0.684 | 3000 | - | 2 cores, 38 s | steady (-0.14 MB per 100 steps) | 0 |
| cut | **miss** | 10148 | 2.25 | 3000 | - | 2 cores, 45 s | steady (+0.009 MB per 100 steps) | 0 |

- snapped, largest k over the height at the outlet (exact 0.533): 0.459

- snapped, height of the lowest cell centre (m): 1.23

- cut, largest k over the height at the outlet (exact 0.533): 0.466

- cut, height of the lowest cell centre (m): 0.33

![results against the reference](figure.png)

Wind speed (marks, lower axis) and energy of the turbulence k (thin lines, upper axis) over the height at the outlet; black: the profile that came in.

## What to know

Two runs are shown: with OpenFOAM's cap on the turbulent viscosity as it stands ("capped"), and with the cap raised (the result above). OpenFOAM holds the turbulent viscosity of its RAS models below 100 000 times that of the fluid ("nutMaxCoeff"). In real wind it is over a million times that of air from 100 m up, so with the cap as it stands the dissipation is raised and the turbulence dies away over the fetch. That was the first result here.
OpenFOAM's own wind example (turbineSiting) sets 1e8, and so does this case, through the GUI's list of models. The version of the GUI used here has no field for it and does not point it out; the newer one has the setting ("Maximum turbulent viscosity ratio" under Numerics) and warns in cases of this size.
The GUI has no wind profile of its own: inlet, rough ground and the values at the top come from the list of models, and the numbers of the wind (constant/atmosphericBoundaryLayerProperties) from its "own file" entry.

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
| Physics | atmospheric boundary layer |
| Solver module | incompressibleFluid |
| Mesh | slice one cell thick, 1000 m long and 200 m high, cells 8 m, 2 m near the ground |
| Fluid and model | k-epsilon with kappa 0.41, z0 0.03 m, u* 0.4 |
| Boundaries | inlet: logarithmic profile, 5.67 m/s at 10 m, roughness length 0.03 m; ground: wall function for rough ground; top: speed and turbulence of the profile held; outlet: pressure |
| Start | inlet profile |
| Numerics | steady SIMPLE, k-epsilon, linearUpwind (GUI "balanced") |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (P. J. Richards, R. P. Hoxey, J. Wind Eng. Ind. Aerodyn. 46-47 (1993) 145: the profile must come out as it went in)

Why this tolerance: the known fault is a rise of k near the ground

Data: [abl_empty_fetch.csv](../../references/data/abl_empty_fetch.csv)

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run abl_empty_fetch`. Set-ups without the mesh: `setup/`.
