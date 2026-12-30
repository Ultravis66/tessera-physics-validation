# Water climbing in a narrow tube

The lower end of a tube of 2 mm stands in water. Surface tension with a contact angle of 45 degrees pulls the water up until its weight balances the pull
(10.12 mm). The calculation starts with 8 mm; the column swings past the rest height and settles.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mean_height | 0.010122 | m | 0.009308 | -8.04 % **miss** | 0.009201 | -9.09 % **miss** | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 1584 | 0.333 | 30011 | 1.2e-06 s | 1 core, 387 s | steady (+0.001 MB per 100 steps) | 0.24 (liquid) |
| cut | **miss** | 2133 | 3 | 81087 | 1.2e-06 s | 1 core, 1370 s | steady (+0.002 MB per 100 steps) | 0.13 (liquid) |

- snapped, taken from: the last three turning points

- snapped, turning points (mm): [10.2, 8.52, 9.98, 8.66, 9.94]

- cut, taken from: the last three turning points

- cut, turning points (mm): [9.8, 8.82, 9.46, 8.99, 9.37]

**fine**: cells half as large (0.05 mm), for information

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mean_height | 0.010122 | m | 0.009287 | -8.25 % **miss** | 0.009241 | -8.70 % **miss** | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | info | 7164 | 0.333 | 40008 | 1.2e-06 s | 1 core, 2438 s | steady (-0.003 MB per 100 steps) | 0.2 (liquid) |
| cut | info | 8290 | 3 | 40085 | 1.2e-06 s | 1 core, 2773 s | steady (-0.006 MB per 100 steps) | 0.17 (liquid) |

- snapped, taken from: the last three turning points

- snapped, turning points (mm): [8.0, 10.19, 8.5, 9.96]

- cut, taken from: the last three turning points

- cut, turning points (mm): [8.02, 9.71, 8.9, 9.37, 9.33]

![results against the reference](figure.png)

Mean height of the water (volume over cross-section) over time; dotted: cells half as large, for information.

## What to know

Both meshes miss: the column settles 8 % (snapped) and 9 % (cut) too low. Finer cells do not help. What helps is a softer setting for keeping the surface sharp (interface compression): 1 is the usual value and
what the GUI fills in, and with 0.25 the finest mesh is inside the limit of 5 %. Snapped meshes, rest height against the exact 10.12 mm:

| Cells | Compression 1 (usual) | Compression 0.25 |
|---|---|---|
| 0.1 mm | -8.0 % | -4.7 % |
| 0.05 mm | -8.3 % | -5.3 % |
| 0.02 mm | -9.1 % | -4.1 % |

The verdict stays with the usual setting: a miss. For a thin tube or a small drop at rest, set the compression lower. The other 4 % are not explained.
The drop at rest shows the same: the solver's pull of the surface is too weak on small shapes. The results here keep the usual value.

The column still swings at the end. Its rest height is taken from the last three turning points. This replaced the mean of the last quarter after the first results were seen; it changed little
(snapped -7.99 to -8.04 %, cut -8.91 to -9.09 %).
With cut cells the time step the GUI picks for surface tension is set by the small sliced cells: 81,000 steps against 30,000 on the snapped mesh. The runs with cells half as large used a step limit of 0.01 ms given in the GUI.
The first run was set up wrongly: the start velocity was left at what the GUI filled in then (1 m/s along x). The water shot up and filled the whole tube. It starts at rest now.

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
| Physics | surface tension with a contact angle |
| Solver module | incompressibleVoF |
| Mesh | wedge of 2 degrees, one cell thick, cells 0.1 mm (10 over the radius), no layers |
| Fluid and model | water and air, sigma 0.07, contact angle 45 degrees at the wall, laminar |
| Boundaries | lower end: pressure 0 at the free level of the water outside, water may flow in; upper end: open to the air; wall: contact angle 45 degrees |
| Start | region: water up to 8 mm |
| Numerics | transient |
| End | 0.3 s or until the height rests |

## Reference

own calculation, refs/references.py (Jurin, force balance on the tube)

Why this tolerance: the balance is exact for the mean height; the contact line on cut faces is the open question

Run with Tessera 7dd1d240, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run capillary_rise`. Set-ups without the mesh: `setup/`.
