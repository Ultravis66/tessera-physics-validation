# Water film running down a rod

Water runs down the outside of a rod of 40 mm, 0.02 kg/s over each metre of the rim. A laminar film with a smooth surface is 0.183 mm thick (Nusselt 1916). The rod is meshed
first; the mesh of the film is one layer of cells drawn out of its wall, so it takes over the cut or snapped faces of that wall.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| thickness | 0.00018322 | m | 0.0001832 | +0.00 % | - | - | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 10656 | 0.12 | 900 | 0.00012 s | 2 cores, 34 s | steady (+0.064 MB per 100 steps) | -0.00019 |
| cut | **failed** | 9966 | 4.41 | 24811 | 3.5e-07 s | 2 cores, 746 s | steady (+0.012 MB per 100 steps) | -1 |

- snapped, thinnest and thickest cell away from the rims (mm): 0.1828, 0.1836

- snapped, change of the mean thickness over the last second (%): -0.0029414

- cut: FAILED: the solver stopped with an error.

- cut, thinnest and thickest cell away from the rims (mm): 0.0963, 0.2665

- cut, change of the mean thickness over the last second (%): 296.72

**coarse**: cells of 4 mm on the rod

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| thickness | 0.00018322 | m | 0.0001832 | -0.00 % | 0.0001832 | +0.00 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 2368 | 0.248 | 445 | 0.00012 s | 2 cores, 6 s | too short | -3.7e-05 |
| cut | **bad mesh** | 2697 | 4.13 | 2103 | 0.00012 s | 2 cores, 18 s | steady (+0.093 MB per 100 steps) | 3.9e-06 |

- snapped, thinnest and thickest cell away from the rims (mm): 0.1831, 0.1834

- snapped, change of the mean thickness over the last second (%): -0.0043265

- cut: the mesh fails its check: FAIL(1) cells=2697 maxSkew=4.13388830911 skewFaces=1 maxNonOrtho=40.1287118127 severe70=0 time=0.0

- cut, thinnest and thickest cell away from the rims (mm): 0.1824, 0.1844

- cut, change of the mean thickness over the last second (%): 0.0084749

![results against the reference](figure.png)

Thickness of the film along the rod: mean round the rod (lines) and every cell (dots) at the end. The run on cut cells of 2 mm did not get there (its picture below is from 1 s).

## What to know

OpenFOAM's own wall friction for a film makes it 12.6 % too thin on any mesh; the GUI puts that right with a viscosity written 1.5 times as large ("Friction on the wall: laminar film (put right)",
the default). The result here tests that together with the mesh.

**Why the run on cut cells breaks off.** With cells of 4 mm both mesh kinds give the exact thickness ("coarse" above). With 2 mm the film on the cut mesh gets waves (0.1 to 0.35 mm thick) as soon as its front runs down; when it reaches the
lower rim at 1.4 s, spikes grow in the thin sliced cells there, the time step falls below a microsecond and the solver stops at 1.94 s. What was tried on copies of the case:

- One core in place of two: stops at the same time. Five outer loops with relaxation, as the GUI advises for this mesh, or a quarter of the Courant number: the same waves.
- Without surface tension the run goes on to the end, but the waves stay (0.02 to 0.56 mm). So surface tension in the smallest cells is part of the breakdown, not the cause of the waves.
- The snapped mesh, started with a film that is uneven by 30 % at random: the unevenness grows while it runs down (0.11 to 0.31 mm), leaves at the lower rim, and the smooth film of 0.183 mm is left.

So this film makes waves out of any disturbance, as real films on upright walls do; even snapped cells do not disturb it, coarse cells damp it, but fine cut cells of uneven size disturb it all the time. The exact value holds for the smooth film only.
For a film take snapped cells, or cut cells not finer than needed. The film's cut mesh also fails one mesh check (skewness 4.4, one layer drawn out of thin wall faces); the GUI warns of its slanted faces.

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
| Physics | liquid film |
| Solver module | isothermalFilm |
| Mesh | rod of 40 mm, 300 mm long, cells 2 mm, no layers; the film: one layer of cells 0.5 mm deep on its wall |
| Fluid and model | water, 0.02 kg/s per metre of rim, laminar |
| Boundaries | upper rim: 0.02 kg/(s m) comes in; lower rim: runs off; wall under the film |
| Start | thin film |
| Numerics | transient |
| End | steady |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (W. Nusselt 1916)

Why this tolerance: laminar and smooth by assumption

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run falling_film`. Set-ups without the mesh: `setup/`.
