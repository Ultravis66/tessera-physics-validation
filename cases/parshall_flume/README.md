# Parshall flume: how farms measure water

A channel gets narrower, its floor drops and rises again. The water has to run through the narrow part as fast as it can, and then one reading of the water level in front
of it gives the flow rate. Thousands of canals are measured this way, with a formula of a standard (ISO 9826).

[All cases](../../README.md)

## Result

**q1**: flow rate 1.0 m3/s

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| flow_by_formula_over_true | 1 | - | 0.9421 | -5.79 % **miss** | 0.9122 | -8.78 % **miss** | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 51893 | 1.82 | 6651 | 0.0022 s | 2 cores, 1547 s | steady (-0.16 MB per 100 steps) | 0.006 |
| cut | **miss** | 69355 | 3.24 | 4761 | 0.0024 s | 2 cores, 1385 s | steady (-0.14 MB per 100 steps) | 0.0068 |

- snapped, water that really came in, over the flow set (last 10 s): 0.98428

- snapped, level at the gauge (m): 0.3154

- snapped, change of the level over the last 10 s (mm): -0.1465

- cut, water that really came in, over the flow set (last 10 s): 0.99096

- cut, level at the gauge (m): 0.30913

- cut, change of the level over the last 10 s (mm): 0.89769

**q2**: flow rate 2.0 m3/s

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| flow_by_formula_over_true | 1 | - | 0.9545 | -4.55 % | 0.9704 | -2.96 % | 5 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 63619 | 2.08 | 18371 | 0.0021 s | 4 cores, 2300 s | steady (-0.012 MB per 100 steps) | 0.004 |
| cut | pass | 81623 | 3.25 | 4964 | 0.0024 s | 4 cores, 830 s | steady (+0.14 MB per 100 steps) | 0.0026 |

- snapped, water that really came in, over the flow set (last 10 s): 0.99105

- snapped, level at the gauge (m): 0.48972

- snapped, change of the level over the last 10 s (mm): -0.1651

- cut, water that really came in, over the flow set (last 10 s): 0.99958

- cut, level at the gauge (m): 0.49479

- cut, change of the level over the last 10 s (mm): 0.0041159

![results against the reference](figure.png)

Water surface along the middle of the flume, with the floor. Black diamonds: level that belongs to the flow rate by the formula of the standard.

## What to know

The mesh is coarse: only 7 to 10 cells over the depth of water in the narrow part. With cells half this size one run would have taken more than 6 hours; it was stopped after 9 minutes, before it gave a result.

**The first pair at 1.0 m3/s let in too little water.** The formula gave 0.907 (cut cells) and 0.878 (snapped) of the flow set, but only 98 and 93 % of that water had come in. At this kind of inlet OpenFOAM spreads the flow over the faces by their share of water;
where the water line runs through coarse cells, part of the flow is air. The cells at the water line of the inlet are now 25 mm instead of 100 mm, and 98 to 100 % comes in. The limit and the way the number is taken are as before. The table shows the second pair.

**The misses at 1.0 m3/s stay.** The water stands 12 to 18 mm too low at the gauge, a fraction of one cell (100 mm there, 50 mm in the narrow part). At 2.0 m3/s, where the water is half as deep again, both meshes pass. All four runs stand too low, never too high; a finer mesh, which would show whether that goes away, was not run.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_q1_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_q1_cut.png)

The flow, snapped

![flow snapped](flow_q1_snapped.png)

The flow, cut cells

![flow cut](flow_q1_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | open channel flow |
| Solver module | incompressibleVoF |
| Mesh | half of the flume (symmetry in the middle), 15.9 m long, throat 2.4 m wide; cells 100 mm in the water, 50 mm in the narrow part, 25 mm at the water line of the inlet, 200 mm in the air |
| Fluid and model | water and air, k-omega SST; flume number 13 of ISO 9826: throat 2.4 m wide |
| Boundaries | given flow rate in, its level free to find itself; water falls out freely at the end; symmetry in the middle; open air above |
| Start | water at the expected level up to the throat, dry behind it |
| Numerics | transient |
| End | 60 s |

Not possible in the GUI, done by hand: nothing.

## Reference

Shape and formula of flume 13 of ISO 9826:1992 as given in OpenFOAM's tutorial incompressibleVoF/parshallFlume (read; the standard itself was not read). Accuracy: USBR Water Measurement Manual, chapter 8 section 10, https://www.usbr.gov/tsc/techreferences/mands/wmm/chap08_10.html (read). Its formula for the nearest US size, 8 ft (2.44 m), Q = 32 h^1.61 in feet, gives 1.01 to 1.02 times the flow of the ISO formula at these levels.

Why this tolerance: a flume built to the standard is good to 3 to 5 % (USBR manual)

Run with Tessera 972f0f11, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run parshall_flume`. Set-ups without the mesh: `setup/`.
