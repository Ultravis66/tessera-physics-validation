# Height of a small gas flame

Methane streams out of a thin tube into air and burns where the two meet. How long the flame gets follows a simple measured law: the length over the tube width grows in proportion
to the Reynolds number of the gas. Without gravity the flame is half as long again.

[All cases](../../README.md)

## Result

**nogravity**: no gravity

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| length_over_dRe | 0.192 | - | 0.1621 | -15.57 % | 0.1621 | -15.58 % | 20 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 10892 | 0.777 | 21291 | 2.4e-06 s | 4 cores, 2717 s | steady (+0.005 MB per 100 steps) | 0.66 |
| cut | pass | 10994 | 2.4 | 22015 | 2.3e-07 s | 4 cores, 3088 s | steady (-0.001 MB per 100 steps) | 0.67 |

- snapped, flame length (mm): 16.211

- snapped, change of the length in the last third of the run (%): 0.62188

- snapped, hottest point on the axis (K): 2293.1

- cut, flame length (mm): 16.21

- cut, change of the length in the last third of the run (%): 0.53377

- cut, hottest point on the axis (K): 2292.6

**gravity**: normal gravity, flame upwards

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| length_over_dRe | 0.129 | - | 0.1593 | +23.46 % **miss** | 0.1592 | +23.44 % **miss** | 20 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 10892 | 0.777 | 21978 | 2.4e-06 s | 4 cores, 2481 s | steady (-0.006 MB per 100 steps) | -0.0038 |
| cut | **miss** | 10994 | 2.4 | 21998 | 2.1e-07 s | 4 cores, 2788 s | steady (-0.001 MB per 100 steps) | -0.0039 |

- snapped, flame length (mm): 15.927

- snapped, change of the length in the last third of the run (%): 0.082262

- snapped, hottest point on the axis (K): 2302.6

- cut, flame length (mm): 15.924

- cut, change of the length in the last third of the run (%): 0.048694

- cut, hottest point on the axis (K): 2302.4

**gravityfine**: a control: normal gravity, cells in and around the flame half as big, 0.35 s, cut cells only

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| length_over_dRe | 0.129 | - | - | - | 0.1323 | +2.53 % | 20 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cut | info | 39188 | 2.4 | 18513 | 2.2e-07 s | 12 cores, 4502 s | steady (-0.018 MB per 100 steps) | -0.075 |

- cut: for information: a control that flickers and was stopped by its time limit of 75 minutes; its height is a single moment

- cut, flame length (mm): 13.227

- cut, change of the length in the last third of the run (%): -5.8522

- cut, hottest point on the axis (K): 2297.5

![results against the reference](figure.png)

Mixture fraction along the axis. Where it falls to 0.055 the flame ends. Dotted: measured lengths.

## What to know

**What fits and what does not.** The burning is in balance: the heat released settles at 0.243 W in the wedge, exactly what the methane that flows in can give. The shapes are as expected: a wide bell without gravity, a slim flame with it, where the gas rises at up to 1.6 m/s.
But in our runs the two flames are almost equally high, while the measured one is half as long again without gravity. So the flame without gravity comes out 16 % too short (within the limit of 20 %) and the one with gravity 23 % too long (a miss).

**The finer mesh does not settle it; it is listed for information, not as a pass.** With cells half as big (cut cells, gravity) the flame does not come to rest: it flickers steadily, 37 times per second, until the end. At the three saved moments it was 14.5, 14.0 and 13.2 mm high (measured: 12.9; the coarser meshes: 15.9).
That is closer, but these are single moments, all in the lower part of the beat, and not a mean. So the result depends on the cells, and we do not know whether the flicker is real or made by the calculation. A first try ended at 0.15 s with 14.0 mm; this run was stopped by its time limit at 0.31 s instead of 0.35 s.

Two more things differ from the measurement and could matter; we did not test either. The experiment took the height from the light of the flame, and soot can make that longer; we take the point where there is just enough air. And our gas burns in one step, with heat and gases spreading equally fast.

**The first runs were thrown away: my mistake in the set-up.** The open sides had the role "total pressure inlet". Without gravity that held the gas at 298 K at the opening even where hot gas left. Heat piled up there to 3500 K. The flame on cut cells also pulsed, and gave 0.024 instead of 0.192; that began before hot gas reached the opening, so the finer cells of that run may have had a part in it, as in the control above.
The sides are now "pressure outlet, let it in". The runs also became longer (0.6 s instead of 0.3 s), with cells of 0.2 mm instead of 0.125 mm. The limits are as before. On snapped cells the Courant number is 0.8 instead of 0.4, because a few small cells at the lip of the tube halved the time step.

**The mass balance of 0.66 without gravity is no error.** The heat of the flame stays in the domain there: 0.243 W warm the gas, it expands, and about 6e-7 kg/s more flow out than in, what one expects from heating air near room temperature at that rate. The flame height had settled (0.5 % change in the last third of the run), the warm region round it had not.

With gravity: the pressure at the open sides falls with height as in still air ("Outside: still fluid", new in Tessera 1ce57e65). Before that the GUI gave the same pressure at every height, and the air outside fell through the domain.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_nogravity_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_nogravity_cut.png)

The flow, snapped

![flow snapped](flow_nogravity_snapped.png)

The flow, cut cells

![flow cut](flow_nogravity_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | fire: fuel and air burn where they meet |
| Solver module | multicomponentFluid |
| Mesh | wedge one cell thick; tube 2 mm wide inside, 0.3 mm wall, sticking up 5 mm; domain 30 mm in radius, 60 mm above the tube; cells 0.2 mm around the flame, 0.1 mm at the lip of the tube, 1.6 mm far away |
| Fluid and model | methane from a tube 2 mm wide into air at 298 K and 1 atm; Reynolds number of the cold gas 50 (0.425 m/s); laminar; one-step reaction with its finite rate; no radiation, species spread as fast as heat (Lewis number 1) |
| Boundaries | methane with a laminar profile 5 mm down in the tube; slow air (0.05 m/s) beside it; side and top open |
| Start | air moving up at 0.05 m/s, a hot spot of 2000 K just above the tube lights the gas |
| Numerics | transient, laminar |
| End | 0.6 s |

Not possible in the GUI, done by hand: nothing.

## Reference

P. B. Sunderland, B. J. Mendelson, Z.-G. Yuan, D. L. Urban, Combustion and Flame 116, 376-386 (1999), Table 2 (read): length / (tube width x Reynolds number) 0.192 +- 0.018 without gravity, 0.129 +- 0.006 with gravity.

Why this tolerance: scatter of the measured fit 9 % (no gravity); the one-step reaction and equal spreading of heat and species are rough

Run with Tessera 972f0f11, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run methane_flame`. Set-ups without the mesh: `setup/`.
