# Flat plate T3A: laminar to turbulent

Air with 3 % turbulence flows along a plate at 5.4 m/s. The boundary layer starts laminar and becomes turbulent along the plate; the wall friction was measured
(ERCOFTAC case T3A). The two transition models of the GUI are run for 3,000 iterations each, which also is their check for memory leaks.

[All cases](../../README.md)

## Result

**kOmegaSSTLM**: k-omega SST with transition (gamma-Re-theta)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| x_onset | 0.4 | m | 0.46 | +15.00 % | 0.39 | -2.50 % | 30 % |
| Cf(1.095 m) | 0.004553 | - | 0.004546 | -0.14 % | 0.004368 | -4.07 % | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 23840 | 2.08 | 3000 | - | 2 cores, 181 s | steady (-0.23 MB per 100 steps) | 0 |
| cut | pass | 21445 | 1.15 | 3000 | - | 2 cores, 173 s | steady (-0.029 MB per 100 steps) | 0 |

**kkLOmega**: k-kL-omega

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| x_onset | 0.4 | m | 0.36 | -10.00 % | 0.28 | -30.00 % | 30 % |
| Cf(1.095 m) | 0.004553 | - | 0.00475 | +4.32 % | 0.004619 | +1.44 % | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 23840 | 2.08 | 3000 | - | 2 cores, 163 s | steady (+0.033 MB per 100 steps) | 0 |
| cut | pass | 21445 | 1.15 | 3000 | - | 2 cores, 133 s | steady (-0.16 MB per 100 steps) | 0 |

![results against the reference](figure.png)

Friction coefficient along the plate: measured (black dots) and computed.

## What to know

The transition models are sensitive to the mesh at the front edge of the plate. A first mesh had 2.5 mm cells there. With it k-kL-omega on cut cells turned turbulent at 0.25 m
(-37.5 %, a miss) and the other three runs passed (k-kL-omega snapped 0.35 m; SST with transition 0.38 m cut, 0.48 m snapped). The runs here have 0.6 mm cells round the edge, for both mesh kinds.
k-kL-omega on cut cells now gives 0.28 m, which is -30.0 %: a pass exactly on the limit, not a comfortable one. The onset is the place of the lowest friction, read in steps of 0.01 m (2.5 %).
k-kL-omega also overshoots the largest measured friction after the transition by 16 to 18 %.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_kOmegaSSTLM_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_kOmegaSSTLM_cut.png)

The flow, snapped

![flow snapped](flow_kOmegaSSTLM_snapped.png)

The flow, cut cells

![flow cut](flow_kOmegaSSTLM_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | laminar-turbulent transition (k-omega SST LM, k-kL-omega) |
| Solver module | incompressibleFluid |
| Mesh | one cell thick; cells 20 mm, 2.5 mm on the plate, 0.6 mm round its front edge, 18 wall layers, the first 0.05 mm (y+ below 1), growth 1.15 |
| Fluid and model | nu 1.5e-5 m2/s, 5.4 m/s; k 0.047633 m2/s2 and omega 264.63 1/s at the inlet (values of the OpenFOAM tutorial: 3.3 % at the inlet, falling along the plate) |
| Boundaries | inlet: 5.4 m/s, intensity 3.3 %, eddy viscosity ratio 12; plate: wall; floor before the plate and top: symmetry; outlet: pressure |
| Start | SST settled, then the transition model |
| Numerics | steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.05 % over 300 iterations) or residual 1e-6 |
| End | steady |

Not possible in the GUI, done by hand: one cell thick mesh from the slab: tools/solver/flatten.py (flat), no button in the GUI

## Reference

ERCOFTAC test case T3A (experiment of Rolls-Royce, J. Coupland); numbers as shipped with OpenFOAM 14 in tutorials/incompressibleFluid/T3A/validation/exptData; A. M. Savill 1993, 1996

Why this tolerance: measured at Tu 3 %; the onset hangs on how the turbulence decays; models scatter 25 %

Data: [t3a_expt.csv](../../references/data/t3a_expt.csv)

Run with Tessera 66e8578e, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run t3a_plate`. Set-ups without the mesh: `setup/`.
