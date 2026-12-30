# Air through a resting bed of beads

A bed of glass beads (0.5 mm, 0.1 m high) lies in a tube. Air comes up through it at half the speed that would lift the beads, so the bed stays at rest and holds the air back.
The pressure drop follows from the formula of Ergun (1952).

[All cases](../../README.md)

## Result

Beads "Stationary (fixed bed)", a switch of the page

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dp_half | 660.12 | Pa | 638.1 | -3.34 % | 654.2 | -0.90 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 3016 | 1.11 | 380 | 0.00024 s | 4 cores, 12 s | steady (+0 MB per 100 steps) | - |
| cut | pass | 5549 | 3.49 | 1101 | 0.00024 s | 4 cores, 47 s | steady (+0.067 MB per 100 steps) | - |

![results against the reference](figure.png)

Pressure along the axis of the tube at the end; black: Ergun.

## What to know

**Why the beads are held fixed.** The first attempt used the page's start "Fluidised bed" as it is, which lets the beads move and holds them up by the friction between them. Both meshes missed: -18.9 % (snapped) and -14.9 % (cut cells), limit 5 %.
That friction carries the weight of the bed at a share of 0.57 at the bottom and less above (0.53 near the top), so the bed set to 0.58 loosens within the first half second and stays so. The air then finds more room, and Ergun's formula reacts strongly to it.
The drag itself was right: Ergun's formula for the bed as it lay in that run gives 544 Pa over the measured height, the run gave 536 Pa (-1.5 %).
The bed of this case rests by definition, and the page has a switch for that: beads "Stationary (fixed bed)". With it and nothing else changed both meshes are inside the limit. The switch was set after the first result was seen.

The measuring line starts 2 mm above the bottom, which alone takes 2 % off. Ergun's formula is also the drag law inside the solver, so this case tests the set-up and the numbers, not the formula.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_still_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_still_cut.png)

The flow, snapped

![flow snapped](flow_still_snapped.png)

The flow, cut cells

![flow cut](flow_still_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | gas-solid Euler-Euler, packed bed |
| Solver module | multiphaseEuler |
| Mesh | tube of 50 mm diameter and 300 mm height, cells 5 mm, no wall layers |
| Fluid and model | beads 0.5 mm, 2500 kg/m3, bed 0.1 m, void 0.42 |
| Boundaries | bottom: air at 0.1242 m/s (superficial), a plate holds the beads in; top: open; wall: no slip |
| Start | bed at rest |
| Numerics | transient, flow "Several phases" (two fluids) from the page's start "Fluidised bed", beads 0.5 mm, share 0.58, drag "Gidaspow (Ergun, Wen-Yu)" |
| End | 3 s |

## Reference

own calculation, refs/references.py (S. Ergun 1952)

Why this tolerance: Ergun is the drag model itself: tests the set-up and the numbers

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run packed_bed_dp`. Set-ups without the mesh: `setup/`.
