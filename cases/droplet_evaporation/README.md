# Water drop drying in warm air

One drop of water of 0.1 mm hangs still in dry air of 350 K. Its evaporation cools it until the heat that reaches it from the air is just what the evaporation takes; from then on its temperature stays and the square of its diameter falls at an even rate.
The reference solves that balance by hand for a drop at rest (Ranz and Marshall with Nu = Sh = 2) with constant properties.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T_drop | 297.77 | K | 296.9 | -0.28 % | 296.9 | -0.28 % | 0.5 % |
| K_d2 | 4.8746e-09 | m2/s | 4.763e-09 | -2.30 % | 4.752e-09 | -2.52 % | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 304 | 1.08 | 2500 | - | 1 core, 20 s | steady (-0 MB per 100 steps) | - |
| cut | pass | 604 | 3.47 | 2500 | - | 1 core, 37 s | steady (-0 MB per 100 steps) | - |

- snapped, last saved time with a drop (s): 2.1

- snapped, temperature of the drop over the fit (K): 296.93 to 296.94

- cut, last saved time with a drop (s): 2.1

- cut, temperature of the drop over the fit (K): 296.93 to 296.95

![results against the reference](figure.png)

Square of the diameter over its start value (left axis) and temperature of the drop (right axis, dashed); black: balance by hand.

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
| Physics | evaporating particles (spray physics) |
| Solver module | multicomponentFluid |
| Mesh | ball of 100 mm diameter, cells 10 mm, no wall layers |
| Fluid and model | dry air 350 K, 1 bar; drop 0.1 mm |
| Boundaries | closed wall, no heat through it |
| Start | one drop |
| Numerics | transient, step 1 ms, one gas (air) that takes up the vapour, drops "that evaporate" (water of OpenFOAM's library), no gravity |
| End | 2.5 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (W. E. Ranz, W. R. Marshall 1952, constant properties)

Why this tolerance: property data at film temperature: 5 to 10 % on K

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run droplet_evaporation`. Set-ups without the mesh: `setup/`.
