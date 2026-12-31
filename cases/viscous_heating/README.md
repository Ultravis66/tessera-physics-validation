# Oil film warmed by its own shear

Thick oil (1 Pa s) fills the 2 mm gap between a shaft that turns at 200 rad/s and a fixed bush. Both walls are kept at 300 K. The friction inside the oil turns the whole shaft power into heat,
which leaves through the two walls; the temperature in the gap has a closed solution.

[All cases](../../README.md)

## Result

Oil: heat capacity 2000 J/(kg K), Prandtl number 13 000; cut cells 0.05 mm (40 across the gap), snapped cells 0.025 mm (80 across the gap).

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dT_max | 3.9706 | K | 3.861 | -2.76 % | 3.961 | -0.24 % | 3 % |
| heat_out | 164.51 | W/m | 166.9 | +1.48 % | 166.2 | +1.05 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 219592 | 0.943 | 19493 | - | 16 cores, 1034 s | steady (-0.001 MB per 100 steps) | - |
| cut | pass | 55193 | 2.66 | 15000 | - | 5 cores, 830 s | steady (-0.048 MB per 100 steps) | - |

- snapped, share of the heat that leaves through the shaft: 0.5422

- snapped, change of the heat over the last 200 steps (%): -0.003

- cut, share of the heat that leaves through the shaft: 0.5259

- cut, change of the heat over the last 200 steps (%): -0.010

**coarse mesh**: the same oil, cells 0.1 mm (20 across the gap)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dT_max | 3.9706 | K | 2.986 | -24.79 % | 3.669 | -7.59 % | 3 % |
| heat_out | 164.51 | W/m | 167.2 | +1.64 % | 165.5 | +0.58 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | too coarse | 13440 | 0.889 | 15000 | - | 2 cores, 367 s | steady (-0.015 MB per 100 steps) | - |
| cut | too coarse | 13760 | 2.51 | 15000 | - | 2 cores, 397 s | steady (-0.011 MB per 100 steps) | - |

- snapped, share of the heat that leaves through the shaft: 0.5275

- snapped, change of the heat over the last 200 steps (%): -0.010

- cut, share of the heat that leaves through the shaft: 0.5061

- cut, change of the heat over the last 200 steps (%): -0.008

**40 cells across the gap**: the same oil, cells 0.05 mm (40 across the gap)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dT_max | 3.9706 | K | 3.641 | -8.29 % | - | - | 3 % |
| heat_out | 164.51 | W/m | 167 | +1.52 % | - | - | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | too coarse | 54548 | 0.922 | 15000 | - | 5 cores, 728 s | steady (+0.023 MB per 100 steps) | - |

- snapped, share of the heat that leaves through the shaft: 0.5452

- snapped, change of the heat over the last 200 steps (%): -0.008

**coarse mesh, no limiter**: the coarse mesh with the gradient limiter switched off

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dT_max | 3.9706 | K | 3.411 | -14.10 % | 4.21 | +6.04 % | 3 % |
| heat_out | 164.51 | W/m | 167.4 | +1.76 % | 165.5 | +0.59 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | too coarse | 13440 | 0.889 | 5639 | - | 2 cores, 96 s | steady (-0 MB per 100 steps) | - |
| cut | too coarse | 13760 | 2.51 | 6482 | - | 2 cores, 157 s | steady (-0.031 MB per 100 steps) | - |

- snapped, share of the heat that leaves through the shaft: 0.5387

- snapped, change of the heat over the last 200 steps (%): -0.002

- cut, share of the heat that leaves through the shaft: 0.5016

- cut, change of the heat over the last 200 steps (%): -0.003

**lighter liquid, coarse mesh**: heat capacity 300 J/(kg K) (the smallest the GUI takes), Prandtl number 1950; the exact answer is the same

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dT_max | 3.9706 | K | 3.546 | -10.70 % | 3.918 | -1.32 % | 3 % |
| heat_out | 164.51 | W/m | 167.2 | +1.64 % | 165.3 | +0.49 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | too coarse | 13440 | 0.889 | 1810 | - | 2 cores, 68 s | steady (-0.082 MB per 100 steps) | - |
| cut | pass | 13760 | 2.51 | 1462 | - | 2 cores, 74 s | steady (+0.039 MB per 100 steps) | - |

- snapped, share of the heat that leaves through the shaft: 0.5503

- snapped, change of the heat over the last 200 steps (%): -0.000

- cut, share of the heat that leaves through the shaft: 0.5256

- cut, change of the heat over the last 200 steps (%): -0.001

**lighter liquid, fine mesh**: the lighter liquid with cells of half the size

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dT_max | 3.9706 | K | 3.858 | -2.84 % | 3.976 | +0.14 % | 3 % |
| heat_out | 164.51 | W/m | 166.7 | +1.33 % | 165.7 | +0.73 % | 2 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 54548 | 0.922 | 3837 | - | 5 cores, 164 s | steady (-0.17 MB per 100 steps) | - |
| cut | pass | 55193 | 2.66 | 3606 | - | 5 cores, 179 s | steady (-0.044 MB per 100 steps) | - |

- snapped, share of the heat that leaves through the shaft: 0.5414

- snapped, change of the heat over the last 200 steps (%): -0.000

- cut, share of the heat that leaves through the shaft: 0.5322

- cut, change of the heat over the last 200 steps (%): -0.002

![results against the reference](figure.png)

Temperature above that of the walls across the gap; every point is a cell.

## What to know

**Cut cells need 40 cells across the gap here, snapped cells 80.** With those both are inside the limits for the highest temperature (3 %) and the heat (2 %), the snapped mesh only narrowly. The tolerance was fixed before any run and was not changed; the coarse runs stay below as a mesh study.

| mesh | cells | highest temperature | heat given off | |
|---|---|---|---|---|
| cut cells, 20 across the gap | 13,760 | -7.6 % | +0.6 % | too coarse |
| cut cells, 40 across the gap | 55,193 | -0.2 % | +1.1 % | **pass** |
| snapped, 20 across the gap | 13,440 | -24.8 % | +1.6 % | too coarse |
| snapped, 40 across the gap | 54,548 | -8.3 % | +1.5 % | too coarse |
| snapped, 80 across the gap | 219,592 | -2.8 % | +1.5 % | **pass**, narrowly |

**The heat is right on every mesh, the temperature is not.** What was looked at, on the coarse meshes:
- Had the run come to rest? Yes: the heat through the walls no longer changes over the last 2500 iterations, and the two runs with the gradient limiter off went down to residuals of 1e-7. They miss as well (+6.0 and -14.1 %).
- Are the cells at the wall too large? No: there are 20 cells across the gap, and the same meshes do much better with the lighter liquid below.
- The likely reason: the exact flow only goes round. On a mesh of squares a small false flow across the gap is left, 4 to 5 mm/s against 2 m/s of the shaft. This oil flows fast and conducts badly (Prandtl number 13 000): even that false flow carries heat about 100 times better across the gap than conduction does, and it evens out the temperature.
- The test of it: a liquid with a smaller heat capacity (Prandtl number 1950) has the same exact answer and the same false flow, but the flow carries 6.7 times less heat. The errors fall to -1.3 % (cut cells) and -10.7 % (snapped).

- The proof: the same runs with cells of half the size (40 across the gap, and 80 for the snapped mesh). Every error shrinks: this oil from -7.6 to -0.2 % with cut cells and from -24.8 to -8.3 and -2.8 % snapped, the lighter liquid from -1.3 to +0.1 % and from -10.7 to -2.8 %. So it is
the size of the cells, not a fault in the solver or the set-up. Why the snapped mesh does worse than cut cells of the same size was not looked into. The heat stays 1.5 % too high on every snapped mesh; that was not looked into either.

Oil films like this one need a mesh whose lines follow the film, or finer cells; do not trust the temperature of a thick oil on such a mesh because the heat is right.
**Relaxation of the energy.** With the usual 0.7 the run was far from its end after 6000 iterations: 1.42 K (snapped) and 1.37 K (cut) instead of 3.97 K, although the residuals were small and the heat through the walls changed by less than 0.1 % in 200 iterations.
One iteration then stands for about 0.1 ms, and the heat needs seconds to cross the gap. With 0.99, used here, one iteration stands for some 30 times as much.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_refined_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_refined_cut.png)

The flow, snapped

![flow snapped](flow_refined_snapped.png)

The flow, cut cells

![flow cut](flow_refined_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | viscous heating |
| Solver module | fluid |
| Mesh | slab one cell thick, no wall layers; cut cells 0.05 mm (40 across the gap), snapped cells 0.025 mm (80 across the gap); coarse mesh of the study: 0.1 mm (20 across the gap) |
| Fluid and model | mu 1 Pa s, kappa 0.15, constant density |
| Boundaries | inner cylinder: wall turning at 200 rad/s, 300 K; outer cylinder: wall at rest, 300 K |
| Start | 300 K |
| Numerics | flow "Compressible gas (with energy)" with the density set to constant, laminar, heat of friction switched on; steady SIMPLE, linearUpwind (GUI "balanced"), relaxation of the energy 0.99 |
| End | steady |

## Reference

own calculation, refs/references.py

Why this tolerance: 20 cells across the gap

Data: [viscous_heating.csv](../../references/data/viscous_heating.csv)

Run with Tessera 112dc35f, mesher 112dc35f, OpenFOAM 14. Repeat: `tools/physics.py run viscous_heating`. Set-ups without the mesh: `setup/`.
