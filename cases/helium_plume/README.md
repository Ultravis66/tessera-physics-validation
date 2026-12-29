# Puffing helium plume

Helium flows slowly out of a long slot in the floor and rises through still air. It does not rise evenly: at a steady beat a swirl rolls up at both sides, pinches the stream and
runs up with it, just like the flicker of a camp fire.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| puffs_per_second | 10.522 | 1/s | 5.575 | -47.02 % **miss** | 6.025 | -42.74 % **miss** | 15 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 32710 | 0.819 | 16140 | 0.00012 s | 4 cores, 2295 s | steady (-0.032 MB per 100 steps) | 1.4 |
| cut | **miss** | 31988 | 1.37 | 13973 | 0.00012 s | 4 cores, 2007 s | steady (+0.022 MB per 100 steps) | 1.4 |

**half**: a control: the right half only, with a mirror plane in the middle, so that both sides must roll up together

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| puffs_per_second | 10.522 | 1/s | 8.7 | -17.32 % **miss** | 8.65 | -17.79 % **miss** | 15 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 16261 | 0.827 | 29556 | 9.6e-05 s | 2 cores, 2790 s | steady (-0.004 MB per 100 steps) | 0.064 |
| cut | **miss** | 15940 | 1.37 | 13465 | 0.00012 s | 2 cores, 1395 s | steady (-0.015 MB per 100 steps) | 0.076 |

![results against the reference](figure.png)

Speed upwards 20 mm above the middle of the slot. Half: the control with a mirror plane.

## What to know

**This case misses, and the misses stay.** The law was measured on plumes that puff evenly: both sides roll up together. Ours does that only for the first second, at 8.7 puffs per second (18 % below the law). Then it leans against one lip of the slot and snakes from side to side.
It no longer passes the point where the speed is taken, and what is left there is an uneven beat of 5.6 to 6 per second. This happens on both meshes.

**The control** (half the slot with a mirror plane in the middle; planned after the first result, limit unchanged) cannot lean. It puffs cleanly at 8.65 (cut cells) and 8.70 (snapped) per second, but its beat dies away slowly: at 4 s the speed swings by only 1 % (cut cells) and 3 % (snapped). So in our slice the even puffing has a beat 18 % too slow, and does not keep itself going.

What we did not find out: whether finer cells, a slice with depth, or the limited length of the real slot closes the gap of 18 %. Nor could we read the article of the measurements itself, so how well this slot (20 mm, 0.2 m/s) lies inside its range is not known.

The "mass balance" of 1.4 in the table is a momentary value: the box breathes much more air in and out than the little helium that comes from the slot, which is what the difference is divided by.

The pressure at the open sides falls with height as in still air ("Outside: still fluid", new in Tessera 1ce57e65). Before that the GUI gave the same pressure at every height, and the air outside fell through the domain.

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
| Physics | two gases that mix, driven by their weight |
| Solver module | multicomponentFluid |
| Mesh | slice 0.4 m wide, 0.6 m high; slot 20 mm wide with rounded edges; cells 0.5 mm at the mouth, 1 mm in the plume, 2 mm around it, 8 mm far away |
| Fluid and model | helium into still air, 293 K, 1 atm, laminar; diffusion coefficient of helium in air 6.9e-5 m2/s; slot 20 mm wide, 0.20 m/s; Richardson number (1 - rho_he/rho_air) g W / V2 = 4.23 |
| Boundaries | helium at an even speed 10 mm down in the slot; sides and top open to still air; floor a wall |
| Start | still air |
| Numerics | transient, 2nd order in space |
| End | 4 s, the first 1.5 s not used |

Not possible in the GUI, done by hand: nothing.

## Reference

Cetegen, Dong, Soteriou, Physics of Fluids 10, 1658 (1998): Strouhal number f W / V = 0.55 Ri^0.45 for long slots. The article itself was not read; the law is quoted in Wimer et al. 2019, https://arxiv.org/abs/1904.01580 (read).

Why this tolerance: a power law fitted to measurements that scatter; the experiment had a slot of limited length, this is a slice

Run with Tessera 972f0f11, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run helium_plume`. Set-ups without the mesh: `setup/`.
