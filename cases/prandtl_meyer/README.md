# Mach 2 round a corner of 15 degrees

Air at Mach 2 flows along a wall that falls away by 15 degrees. The flow turns through a fan of expansion waves, gets faster and thinner;
pressure and Mach number behind the fan follow exactly from the Prandtl-Meyer function.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| p2_over_p1 | 0.39307 | - | 0.3931 | +0.02 % | 0.3932 | +0.02 % | 1.5 % |
| M2 | 2.5984 | - | 2.598 | -0.03 % | 2.597 | -0.05 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 23221 | 0.782 | 4575 | - | 2 cores, 88 s | steady (-0.094 MB per 100 steps) | 2.6e-05 |
| cut | pass | 23412 | 2.71 | 2345 | - | 2 cores, 48 s | steady (-0.059 MB per 100 steps) | 4.6e-06 |

- snapped, Mach number 10 mm above the wall: 2.5676

- cut, Mach number 10 mm above the wall: 2.5615

![results against the reference](figure.png)

Pressure on the wall over the pressure of the stream; the corner is at x = 0.

## What to know

The Mach number is taken as the mean over the even flow between the wall and the fan (20 to 70 % of the height). In a layer of a few cells on the
wall it is about 1.5 % lower on both meshes, although the pressure there is right: the corner makes a little heat in the first cells, and the flow carries it along the wall.
This is the numerics of the corner, the same for both mesh kinds. A first try with the probes 20 mm above the wall sat inside that layer and missed by 1.5 %.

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
| Physics | supersonic expansion |
| Solver module | shockFluid |
| Mesh | one cell thick, cells 6.3 mm, no layers (no friction) |
| Fluid and model | air, inviscid |
| Boundaries | inlet: supersonic, M 2; outlet, top: supersonic outlet; ramp, solid: slip |
| Start | the inflow |
| Numerics | as wedge_mach5 |
| End | steady |

Not possible in the GUI, done by hand: one cell thick mesh from the slab: tools/solver/flatten.py (flat), no button in the GUI

## Reference

own calculation, refs/references.py (Prandtl-Meyer function, NACA Report 1135)

Why this tolerance: smooth flow: below 1 %

Run with Tessera 66e8578e, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run prandtl_meyer`. Set-ups without the mesh: `setup/`.
