# Cold plate with fins as a porous block

The fins of a water cooler are too fine to mesh one by one, so they are taken as a porous block: it slows the water down, and its metal carries heat up from the plate below. With enough resistance the
water moves through the block like a plug, and then the temperatures in the block and in the plate, and the pressure drop, are known exactly. Four parts from one CAD file: water before, fins, water after, plate.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fins | 1.6181 | K | 1.615 | -0.16 % | 1.625 | +0.42 % | 3 % |
| fins_top | 2.4272 | K | 2.419 | -0.32 % | 2.424 | -0.13 % | 3 % |
| solder | 2 | K | 2.013 | +0.63 % | 2.001 | +0.07 % | 3 % |
| plate | 3 | K | 3 | -0.02 % | 2.999 | -0.04 % | 3 % |
| pressure_gradient | 20000 | Pa/m | 2.001e+04 | +0.06 % | 2.003e+04 | +0.14 % | 3 % |
| heat_balance | 1 | - | 1 | +0.01 % | 1 | +0.01 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 15024 | 0.1 | 704 | - | 2 cores, 39 s | steady (-0.11 MB per 100 steps) | -4e-08 |
| cut | pass | 33850 | 3 | 630 | - | 2 cores, 74 s | steady (+0.019 MB per 100 steps) | -3e-06 |

![results against the reference](figure.png)

Temperature from the bottom of the plate up through the fins, 60 mm into the block, over the mean temperature of the water there. Black: exact.

## What to know

**How it goes in the GUI.** Pre-processor: open `cold_plate.step`, convert mm to m, name the inlet, the outlet and the heated bottom, export as a case. Mesher, "Parts...": the four bodies are found from the file; "Mesh all parts"; "Join the parts".
Simulation: a porous region on the cell zone "fins" with "Solid conducts heat"; the flux and the paste at the plate.

"Solid conducts heat" is new in Tessera, and this case was made to test it: OpenFOAM itself has no model for it. Metal and water have one temperature in it, so it needs no heat transfer coefficient between them. That holds for fine fins.

**One thing was changed after the first run.** The paste was first thinner, with a step of only 0.4 K. That came out 0.413 K, 3.3 % off, while everything else was within 0.4 %. With cells of 0.5 mm the temperature of a wall is only known to about 0.01 K here, too coarse to judge so small a step. It is 2 K now.

The limits (3 % for a step of temperature, 1 % for the heat balance) are those of the case "Heat through a pipe wall into the flow".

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
| Physics | conjugate heat transfer; porous medium |
| Solver module | fluid |
| Mesh | 3D; four meshes, one for each body, cells 0.5 mm (10 over the height of the fins, 6 through the plate), no wall layers |
| Fluid and model | density 1000 kg/m3, viscosity 0.001 Pa s, heat capacity 4180 J/kgK, conductivity 0.6 W/mK; plate 20 W/mK; fins: Darcy coefficient 1e9 1/m2, their metal conducts 5 W/mK along the flow, 20 upwards, 0 across |
| Boundaries | inlet 0.02 m/s, 300 K; heat flux 20,000 W/m2 into the bottom of the plate; layer of paste between plate and fins 0.2 mm of 2 W/mK; all other outer faces let no heat through and the water slips along them |
| Start | 300 K |
| Numerics | steady SIMPLE (GUI "balanced") |
| End | steady |

## Reference

exact: plug flow between a heated and an insulated wall, q H / (3 k) from the wall to the mean of the fluid (k: fluid and metal together, upwards), q t / k in the plate and the paste, Darcy law for the pressure

Why this tolerance: as for "Heat through a pipe wall into the flow"

Run with Tessera 6d47145f, mesher 046992eb, OpenFOAM 14. Repeat: `tools/physics.py run finned_cold_plate`. Set-ups without the mesh: `setup/`.
