# Air through a resting bed of beads

A bed of glass beads (0.5 mm, 0.1 m high) lies in a tube. Air comes up through it at half the speed that would lift the beads, so the bed stays at rest and holds the air back.
The pressure drop follows from the formula of Ergun (1952).

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dp_half | 660.12 | Pa | 535.6 | -18.86 % **miss** | 561.5 | -14.93 % **miss** | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 3016 | 1.11 | 409 | 0.00024 s | 4 cores, 20 s | steady (-0.087 MB per 100 steps) | - |
| cut | **miss** | 5549 | 3.49 | 3882 | 0.00024 s | 4 cores, 257 s | steady (-0.076 MB per 100 steps) | - |

**still**: the beads "Stationary (fixed bed)", a switch of the page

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

Both meshes miss: the pressure drop is 14.9 % (cut cells) and 18.9 % (snapped) too small, the tolerance is 5 %. **The drag is right, the bed does not stay as it was set.**
The page's start "Fluidised bed" lets the beads move and holds them up by the friction between them. That friction carries the weight of the bed at a share of 0.57 at the bottom and less above (0.53 near the top), so the bed set to 0.58 loosens within the first half second and stays so. The air then finds more room: Ergun's formula reacts strongly to it.
Checked on the snapped mesh: Ergun's formula for the bed as it lies in the run gives 544 Pa over the measured height, the run gives 536 Pa (-1.5 %).
Checked with a second set-up ("still"): with the beads "Stationary (fixed bed)", a switch of the page, and nothing else changed, the errors are -0.9 % (cut cells) and -3.3 % (snapped), within the tolerance. The measuring line starts 2 mm above the bottom, which alone takes 2 % off.
The second set-up was made after the first result was seen. The result that counts is the first one. For a bed that is known to rest, use the switch.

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
| Physics | gas-solid Euler-Euler, packed bed |
| Solver module | multiphaseEuler |
| Mesh | tube of 50 mm diameter and 300 mm height, cells 5 mm, no wall layers |
| Fluid and model | beads 0.5 mm, 2500 kg/m3, bed 0.1 m, void 0.42 |
| Boundaries | bottom: air at 0.1242 m/s (superficial), a plate holds the beads in; top: open; wall: no slip |
| Start | bed at rest |
| Numerics | transient, flow "Several phases" (two fluids) from the page's start "Fluidised bed", beads 0.5 mm, share 0.58, drag "Gidaspow (Ergun, Wen-Yu)" |
| End | 3 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (S. Ergun 1952)

Why this tolerance: Ergun is the drag model itself: tests the set-up and the numbers

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run packed_bed_dp`. Set-ups without the mesh: `setup/`.
