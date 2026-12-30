# Two sleeves that touch, heated, round a water pipe

Water flows in a pipe of two sleeves, one pushed over the other. Heat is made in the outer sleeve and has to cross the contact between the two, the inner sleeve, and a thin layer of scale before it
reaches the water. Each of these takes its own step of temperature, and in the developed part of the pipe every step is known exactly. Water and sleeves come from one CAD file with three bodies.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| water | 7.2946 | K | 7.207 | -1.20 % | 7.272 | -0.31 % | 3 % |
| layer | 3.1831 | K | 3.228 | +1.39 % | 3.194 | +0.34 % | 3 % |
| inner | 5.3551 | K | 5.317 | -0.70 % | 5.359 | +0.08 % | 3 % |
| contact | 4.5473 | K | 4.576 | +0.64 % | 4.551 | +0.08 % | 3 % |
| heater | 3.173 | K | 3.149 | -0.77 % | 3.152 | -0.65 % | 3 % |
| heat_balance | 1 | - | 1 | +0.04 % | 0.9997 | -0.03 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 84774 | 1.36 | 639 | - | 4 cores, 90 s | steady (+1.1 MB per 100 steps) | 0 |
| cut | pass | 147741 | 3.25 | 794 | - | 4 cores, 136 s | steady (-0.25 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Temperature from the middle of the pipe outwards, 0.15 m from the inlet, over the mean temperature of the water there. Black: exact.

## What to know

**How it goes in the GUI.** Pre-processor: open `pipe.step`, convert mm to m, name the two end faces of the water (inlet, outlet), export as a case. Mesher, "Parts...": the three bodies and the faces they share are found from the file; "Mesh all parts"; "Join the parts".
Simulation: the power of the outer sleeve and what lies in each contact are set at the region.

The limits (3 % for a step of temperature, 1 % for the heat balance) are those of the case "Heat through a pipe wall into the flow", which were set before that one was run.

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
| Physics | conjugate heat transfer |
| Solver module | fluid |
| Mesh | a quarter of the pipe, 3D; three meshes, one for each body, cells 0.5 mm, no wall layers; the meshes need not match where the bodies touch |
| Fluid and model | density 1000 kg/m3, viscosity 0.001 Pa s, heat capacity 1000 J/kgK, conductivity 1 W/mK (chosen so that the flow develops fast); both sleeves 1 W/mK |
| Boundaries | inlet 0.01 m/s, 300 K; heat made in the outer sleeve: 100 W for each metre of the full pipe; its outside, the ends of the sleeves and the two cut planes let no heat through; contact between the sleeves 0.002 m2K/W; layer between water and inner sleeve 0.5 mm of 0.5 W/mK |
| Start | 300 K |
| Numerics | steady SIMPLE (GUI "balanced") |
| End | steady |

## Reference

exact: laminar flow with an even heat flux (Nu 48/11), the logarithm law in the inner sleeve, conduction with even heating in the outer one, and heat flux times resistance at the two contacts

Why this tolerance: as for "Heat through a pipe wall into the flow"

Run with Tessera 6d47145f, mesher 046992eb, OpenFOAM 14. Repeat: `tools/physics.py run heated_sleeves`. Set-ups without the mesh: `setup/`.
