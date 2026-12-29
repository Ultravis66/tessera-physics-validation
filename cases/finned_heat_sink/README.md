# Cooling fins: warm air rising between plates

Three upright aluminium fins at 60 C stand in still air of 30 C. The air between them warms up, rises and carries the heat away. Close fins choke the flow, wide gaps waste
space: that is why heat sinks have the gaps they have. The heat of the gaps is known from measurements on rows of plates.

[All cases](../../README.md)

## Result

**gap8**: gaps of 8 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| nusselt | 1.6279 | - | 1.69 | +3.84 % | 1.68 | +3.17 % | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 21615 | 0.796 | 6000 | - | 4 cores, 281 s | steady (-0.015 MB per 100 steps) | -1 |
| cut | pass | 22167 | 1.48 | 6000 | - | 4 cores, 260 s | steady (-0.031 MB per 100 steps) | -1 |

- snapped, the same from the heat of the flat sides alone (first evaluation): 1.4521

- snapped, Elenbaas number: 88.871

- snapped, heat of the gap walls still changes by (last fifth of the run, %): 0.00075989

- cut, the same from the heat of the flat sides alone (first evaluation): 1.4306

- cut, Elenbaas number: 88.871

- cut, heat of the gap walls still changes by (last fifth of the run, %): 0.00046172

**gap5**: gaps of 5 mm

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| nusselt | 0.5056 | - | 0.5002 | -1.07 % | 0.4937 | -2.35 % | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 18052 | 0.847 | 6000 | - | 4 cores, 208 s | steady (-0.011 MB per 100 steps) | -1 |
| cut | pass | 19221 | 1.48 | 6000 | - | 4 cores, 250 s | steady (-0.06 MB per 100 steps) | - |

- snapped, the same from the heat of the flat sides alone (first evaluation): 0.38197

- snapped, Elenbaas number: 13.561

- snapped, heat of the gap walls still changes by (last fifth of the run, %): 0.00077017

- cut, the same from the heat of the flat sides alone (first evaluation): 0.36722

- cut, Elenbaas number: 13.561

- cut, heat of the gap walls still changes by (last fifth of the run, %): 0.00083917

**gap8fine**: gaps of 8 mm, cells half as big

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| nusselt | 1.6279 | - | 1.677 | +3.00 % | 1.676 | +2.94 % | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 80675 | 0.763 | 6000 | - | 4 cores, 838 s | steady (-0.23 MB per 100 steps) | -1 |
| cut | pass | 81811 | 1.79 | 6000 | - | 4 cores, 812 s | steady (-0.067 MB per 100 steps) | -1 |

- snapped, the same from the heat of the flat sides alone (first evaluation): 1.4456

- snapped, Elenbaas number: 88.871

- snapped, heat of the gap walls still changes by (last fifth of the run, %): 0.11977

- cut, the same from the heat of the flat sides alone (first evaluation): 1.4349

- cut, Elenbaas number: 88.871

- cut, heat of the gap walls still changes by (last fifth of the run, %): 0.041156

![results against the reference](figure.png)

Heat transfer (Nusselt number on the gap) against the Elenbaas number. Black: law of Bar-Cohen and Rohsenow.

## What to know

The metal is a second mesh joined face to face with the air (Set-up tab, "Add a solid behind walls"). It is a skin of 0.2 mm under the surface of each fin, held at 60 C on its inner side.
Only the two gaps are judged, because the law is for a long row of plates. No radiation.
**The set-up and the evaluation were changed after the first results.** In the very first run the air fell down through the fins (Nusselt number 5.1), because of the pressure at the open sides; see below. With that mended, the
first evaluation counted only the heat of the flat sides of a gap: 1.43 (cut cells) and 1.45 (snapped) at 8 mm, 0.37 (cut cells) and 0.38 (snapped) at 5 mm, all below the law by more than the 10 % allowed. That left out the heat of the round ends of the
fins, which the air has already taken up when it enters between the flat sides, while the law is about all the heat a gap takes up. The result above is the heat the air carries through the upper end of the gaps, over the full height of the fins.
With this evaluation the runs were done twice. First with a pressure for still air put together by hand (entrainmentPressure for p_rgh, heights counted from the top opening): 1.680 (cut cells) and 1.691 (snapped) at 8 mm, 0.494 and 0.501 at 5 mm.
Then again, for the result above, with the choice Tessera has for it since. The numbers stayed the same to the second or third digit.
A finer mesh at 8 mm (four times the cells) gives 1.676 and 1.677: the cells are fine enough, and the 3 % above the law are not an effect of the mesh.
The pressure at the open sides falls with height as in still air ("Outside: still fluid", new in Tessera 1ce57e65). Before that the GUI gave the same pressure at every height, and the air outside fell through the domain.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_gap8_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_gap8_cut.png)

The flow, snapped

![flow snapped](flow_gap8_snapped.png)

The flow, cut cells

![flow cut](flow_gap8_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | heat in metal and air together, air moved by its warmth |
| Solver module | fluid |
| Mesh | slice through three fins 100 mm high and 2 mm thick with round ends, 80 mm of air below and beside, 150 mm above; cells 0.5 mm in and near the gaps, 4 mm far away; the metal is a mesh of its own, 0.2 mm deep under every surface |
| Fluid and model | air as a perfect gas with the viscosity, conductivity and heat capacity of 45 C; fins of aluminium held at 60 C inside; laminar |
| Boundaries | all sides open to still air of 30 C |
| Start | still air |
| Numerics | steady (pseudo-time) |
| End | until the heat stands still |

Not possible in the GUI, done by hand: nothing.

## Reference

A. Bar-Cohen and W. M. Rohsenow, Journal of Heat Transfer 106, 116-123 (1984): Nu = (576/El^2 + 2.87/El^0.5)^-0.5, El = g beta dT S^4 / (nu alpha L). The 1984 article was not read; the formula with its constants (576 and 2.873) was read as eq. 12 of an open article that credits it to them, https://www.mdpi.com/2673-7264/5/4/57. Its limit for narrow gaps, Nu = El/24, is exact.

Why this tolerance: a law fitted between two limits for an endless row of plates; here two gaps with open air beside them

Run with Tessera 1ce57e65, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run finned_heat_sink`. Set-ups without the mesh: `setup/`.
