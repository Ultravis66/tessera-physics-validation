# Puffing helium plume

Helium flows slowly out of a long slot in the floor and rises through still air. It does not rise evenly: at a steady beat a swirl rolls up at both sides, pinches the stream and
runs up with it, just like the flicker of a camp fire.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| puffs_per_second | 5.4017 | 1/s | 4.312 | -20.16 % **miss** | - | - | 15 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 265273 | 0.471 | 10306 | 0.00012 s | 16 cores, 33834 s | steady (-0.93 MB per 100 steps) | -0.24 |

**first attempt, a thin slice**: a slice one cell thick through an endless slot, 20 mm wide, 0.20 m/s, cells down to 0.5 mm, two passes per time step

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| puffs_per_second | 10.522 | 1/s | 5.575 | -47.02 % **miss** | 6.025 | -42.74 % **miss** | 15 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 32710 | 0.819 | 16140 | 0.00012 s | 4 cores, 2295 s | steady (-0.032 MB per 100 steps) | 1.4 |
| cut | **miss** | 31988 | 1.37 | 13973 | 0.00012 s | 4 cores, 2007 s | steady (+0.022 MB per 100 steps) | 1.4 |

**half a slice**: a control for the slice: its right half only, with a mirror plane in the middle, so that both sides must roll up together

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| puffs_per_second | 10.522 | 1/s | 8.7 | -17.32 % **miss** | 8.65 | -17.79 % **miss** | 15 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 16261 | 0.827 | 29556 | 9.6e-05 s | 2 cores, 2790 s | steady (-0.004 MB per 100 steps) | 0.064 |
| cut | **miss** | 15940 | 1.37 | 13465 | 0.00012 s | 2 cores, 1395 s | steady (-0.015 MB per 100 steps) | 0.076 |

![results against the reference](figure.png)

Left: speed upwards 70 mm above the middle of the slot; the grey part is the start and does not count. Right: how strong each beat is in the rest; the band is the tolerance round the law.

## What to know

**This case misses, and the miss stays.** The strongest beat of the plume is 4.31 puffs per second. The law gives 5.40, so ours is 20 % too slow, and 15 % are allowed.

**The number is not sharp.** The plume puffs unevenly, and only about ten puffs fall into the two seconds that count. In so short a record beats closer than about 0.5 per second (10 %) cannot be told apart. While the run went on, the same measure gave 5.09 (up to 2.2 s), 4.75 (up to 2.75 s) and 4.31 (at the end).
A second look, which is not judged: the signal is most like itself after 0.203 s, and that is 4.93 per second, 9 % below the law. The spectrum was chosen before the run, so the spectrum decides. A longer run would give a sharper number; one second of flow takes three hours on 16 cores.

**What was changed after the first result.** The first attempt was a slice one cell thick through an endless slot 20 mm wide. It missed by 43 % (cut cells) and 47 % (snapped): after one second the flat plume leaned against one lip and snaked from side to side, and it no longer passed the point where the speed is taken.
Half a slice with a mirror plane in the middle cannot lean. It puffs evenly, 17 to 18 % too slowly, and its beat dies away. Air can flow in at the ends of a real slot and the swirls can break up along it, and a slice has neither. So the case now has the whole slot, 70 mm wide (the experiments had 20 to 70 mm), with a mesh that follows the plume and three passes per time step.
The expected value comes from the same law, and the tolerance was not changed.

**What we did not find out.** The whole slot was run on the snapped mesh only, and with one cell size: 2.5 mm in the plume, 28 cells across the slot. A finer mesh or a turbulence model may change the beat. We did not find how long the slot of the experiments was; 200 mm is our choice.
Wimer et al. give a second law, built on the area and the edge of the slot, which would ask for 5.86 per second here.

The "mass balance" in the table is a momentary value: the room breathes much more air in and out than the little helium that comes from the slot, which is what the difference is divided by.

The pressure at the open sides falls with height as in still air ("Outside: still fluid", new in Tessera 1ce57e65). Before that the GUI gave the same pressure at every height, and the air outside fell through the domain.

## Pictures

In motion, snapped

![movie](movie_snapped.gif)

Cells near the body, snapped

![mesh snapped](mesh_snapped.png)

The flow, snapped

![flow snapped](flow_snapped.png)

## Set-up

|  |  |
| --- | --- |
| Physics | two gases that mix, driven by their weight |
| Solver module | multicomponentFluid |
| Mesh | the whole slot, 70 mm wide and 200 mm long, 20 mm deep, in a floor; room 0.56 x 0.62 m, 0.80 m high; cells 10 mm, split twice (to 2.5 mm) where weight or speed change, and joined again behind the plume: about 0.8 million cells, up to 0.35 m above the floor. The slices: 0.4 m wide, 0.6 m high, slot 20 mm wide |
| Fluid and model | helium into still air, 293 K, 1 atm, laminar (no turbulence model); diffusion coefficient of helium in air 6.9e-5 m2/s; slot 70 mm wide, 0.25 m/s; Richardson number (1 - rho_he/rho_air) g W / V2 = 9.47 |
| Boundaries | helium at an even speed 20 mm down in the slot; sides and top open to still air; floor a wall |
| Start | still air |
| Numerics | transient, 2nd order in space, three passes per time step, Courant number 0.5, cells refined and joined every 5 steps |
| End | 3.5 s, the first 1.5 s not used (slices: 4 s and 1.5 s) |

## Reference

Cetegen, Dong, Soteriou, Physics of Fluids 10, 1658 (1998): Strouhal number f W / V = 0.55 Ri^0.45 for flat plumes of helium from nozzles 20 to 70 mm wide, Richardson numbers 1 to 100. Read: the abstract; the law is quoted in Wimer et al. 2019, https://arxiv.org/abs/1904.01580 (read). The length of their slot was not found; 200 mm is our choice.

Why this tolerance: a power law fitted to measurements that scatter. Set before the first run and not changed for the whole slot

Run with Tessera 4ddde569, mesher aef6b73e, OpenFOAM 14. Repeat: `tools/physics.py run helium_plume`. Set-ups without the mesh: `setup/`.
