# Taylor vortices: doughnuts between two cylinders

Liquid between two cylinders, the inner one turning. Up to a certain speed the liquid just goes round. A little faster and it breaks up by itself into rings stacked like
doughnuts. The speed at which this starts, and how fast the rings grow or die away beside it, are known from exact theory.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| critical_Re | 68.188 | - | 67.16 | -1.51 % | 68.68 | +0.73 % | 3 % |
| growth_rate_Re80 | 4.6792 | nu/d2 | 4.891 | +4.53 % | 4.337 | -7.32 % | 15 % |
| growth_rate_Re60 | -3.1846 | nu/d2 | -2.727 | +14.35 % | -3.327 | -4.49 % | 15 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 133912 | 1.45 | 4500 | - | 4 cores, 1473 s | steady (+0.13 MB per 100 steps) | - |
| cut | pass | 159515 | 2.92 | 4500 | - | 4 cores, 2080 s | steady (+0.17 MB per 100 steps) | - |

![results against the reference](figure.png)

Size of the ring motion over time; black: slopes of the exact theory. The inner cylinder turns at Re 80 for 8 s, then at Re 60.

## What to know

The rates are slopes of a straight line through the logarithm of the ring motion (Re 80: 2 to 8 s; Re 60: 11 to 18 s). On cut cells the growth settles at 4.35 and stays there. On the
snapped mesh it never settles: it falls from 5.6 to 4.4 during the growth, and from 3.1 to 2.4 during the decay, so its mean passes but is no clean measurement of the rate.
The likely reason, not proven: its layers of cells bend near the walls and push a little ring motion of their own, on top of the one that grows and dies.

**The pictures of these runs stand on their head:** their vertical axis is minus z, though it says z. This does not touch the numbers. The view is corrected for the next run; the fields of these runs are deleted, so they could not be drawn again.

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
| Physics | rotating flow, start of an instability |
| Solver module | incompressibleFluid |
| Mesh | full ring, radii 10 and 20 mm, 20 mm high; cells 0.5 mm (20 across the gap), no wall layers |
| Fluid and model | laminar, kinematic viscosity 1e-5 m2/s; radii 10 and 20 mm, height 20 mm = one pair of vortices; Re = U_i d / nu |
| Boundaries | inner wall turning, outer wall at rest, top and bottom symmetry planes |
| Start | exact flow without vortices plus an up and down velocity of a thousandth of the wall speed |
| Numerics | transient, 2nd order in time and space |
| End | Re 80 first for 8 s (vortices grow); a second run starts from its result and goes on at Re 60 for 10 s (they die away) |

Not possible in the GUI, done by hand: nothing.

## Reference

Own calculation: exact linear theory with a spectral method (references/taylor_couette.py), wave length 2 gaps. Checked against the table of Recktenwald, Luecke, Mueller as quoted in a master thesis of HAW Hamburg (Table 1, https://reposit.haw-hamburg.de/bitstream/20.500.12738/5324/1/Masterthesis_Office_2003.pdf, read): critical Re 68.2 at wave number 3.16 for a radius ratio of 0.5. Growth rates: own calculation only.

Why this tolerance: 20 cells across the gap: the rates are small differences of large terms, so they are allowed 15 %; the critical speed 3 %

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run taylor_vortices`. Set-ups without the mesh: `setup/`.
