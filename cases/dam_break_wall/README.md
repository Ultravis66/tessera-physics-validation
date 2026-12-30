# Dam break against a wall

A block of water 300 mm high is let go at one end of a tank, runs over the dry floor and slams into the wall at the other end. In the laboratory this was repeated a hundred
times, with pressure sensors in the wall: no two hits are the same, so there is a band and not one number.

[All cases](../../README.md)

## Result



| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| front_speed | 1.56 | (g H)^0.5 | 1.642 | +5.27 % | 1.648 | +5.65 % | 10 % |
| peak_s2 | 57.49 | mbar | 61.63 | +7.21 % | 60.02 | +4.40 % | 15 % |
| peak_s3 | 43.76 | mbar | 47.64 | +8.86 % | 47 | +7.41 % | 15 % |
| peak_s4 | 30.15 | mbar | 41.57 | +37.86 % **miss** | 38.19 | +26.68 % **miss** | 20 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | partial pass | 49003 | 0.808 | 3374 | 0.00012 s | 2 cores, 766 s | steady (-0.032 MB per 100 steps) | -0.0056 (liquid) |
| cut | partial pass | 50303 | 2.25 | 3019 | 9.6e-05 s | 4 cores, 437 s | steady (-0.034 MB per 100 steps) | -0.0061 (liquid) |

- snapped, highest pressure at the lowest sensor, 3 mm (mbar; median of the experiment 91, band 75 to 131): 97.079

- snapped, time of the highest pressure at s1 (s): 0.43656

- snapped, time of the highest pressure at s2 (s): 0.44198

- snapped, time of the highest pressure at s3 (s): 1.0809

- snapped, time of the highest pressure at s4 (s): 1.0806

- cut, highest pressure at the lowest sensor, 3 mm (mbar; median of the experiment 91, band 75 to 131): 103.9

- cut, time of the highest pressure at s1 (s): 0.43502

- cut, time of the highest pressure at s2 (s): 0.4412

- cut, time of the highest pressure at s3 (s): 1.0781

- cut, time of the highest pressure at s4 (s): 1.0778

**first attempt**: no turbulence model, and air that cannot be compressed

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| front_speed | 1.56 | (g H)^0.5 | 1.734 | +11.15 % **miss** | 1.73 | +10.89 % **miss** | 10 % |
| peak_s2 | 57.49 | mbar | 54.68 | -4.88 % | 55.92 | -2.73 % | 15 % |
| peak_s3 | 43.76 | mbar | 45.89 | +4.87 % | 40.63 | -7.15 % | 15 % |
| peak_s4 | 30.15 | mbar | 45.37 | +50.48 % **miss** | 31.48 | +4.40 % | 20 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 49003 | 0.808 | 3877 | 9.7e-05 s | 2 cores, 628 s | steady (-0.14 MB per 100 steps) | -0.015 (liquid) |
| cut | **miss** | 50303 | 2.25 | 3637 | 4.9e-05 s | 2 cores, 630 s | steady (-0.15 MB per 100 steps) | -0.014 (liquid) |

- snapped, highest pressure at the lowest sensor, 3 mm (mbar; median of the experiment 91, band 75 to 131): 86.72

- snapped, time of the highest pressure at s1 (s): 0.42093

- snapped, time of the highest pressure at s2 (s): 0.44024

- snapped, time of the highest pressure at s3 (s): 1.0612

- snapped, time of the highest pressure at s4 (s): 1.0612

- cut, highest pressure at the lowest sensor, 3 mm (mbar; median of the experiment 91, band 75 to 131): 98.66

- cut, time of the highest pressure at s1 (s): 0.42105

- cut, time of the highest pressure at s2 (s): 0.44571

- cut, time of the highest pressure at s3 (s): 0.47923

- cut, time of the highest pressure at s4 (s): 1.0625

**finer, with compressible air**: as the result, cells half as big

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| front_speed | 1.56 | (g H)^0.5 | 1.637 | +4.91 % | 1.642 | +5.25 % | 10 % |
| peak_s2 | 57.49 | mbar | 70.86 | +23.26 % **miss** | 66.7 | +16.02 % **miss** | 15 % |
| peak_s3 | 43.76 | mbar | 51.92 | +18.65 % **miss** | 50.4 | +15.17 % **miss** | 15 % |
| peak_s4 | 30.15 | mbar | 42.02 | +39.35 % **miss** | 41.13 | +36.41 % **miss** | 20 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 195579 | 0.743 | 6893 | 5.2e-05 s | 4 cores, 4132 s | steady (-0.029 MB per 100 steps) | -0.0062 (liquid) |
| cut | **miss** | 198173 | 1.54 | 6169 | 3.7e-05 s | 4 cores, 3469 s | steady (+0.025 MB per 100 steps) | -0.0065 (liquid) |

- snapped, highest pressure at the lowest sensor, 3 mm (mbar; median of the experiment 91, band 75 to 131): 169.46

- snapped, time of the highest pressure at s1 (s): 0.43583

- snapped, time of the highest pressure at s2 (s): 0.4394

- snapped, time of the highest pressure at s3 (s): 1.095

- snapped, time of the highest pressure at s4 (s): 1.0949

- cut, highest pressure at the lowest sensor, 3 mm (mbar; median of the experiment 91, band 75 to 131): 173.99

- cut, time of the highest pressure at s1 (s): 0.43502

- cut, time of the highest pressure at s2 (s): 0.43922

- cut, time of the highest pressure at s3 (s): 1.0976

- cut, time of the highest pressure at s4 (s): 1.0976

**finer first attempt**: as the first attempt, cells half as big, until the front has reached the wall (0.45 s); only its speed counts

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| front_speed | 1.56 | (g H)^0.5 | 1.736 | +11.28 % **miss** | 1.732 | +11.02 % **miss** | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 195579 | 0.743 | 2222 | 3.2e-05 s | 4 cores, 934 s | steady (-0.17 MB per 100 steps) | -8.8e-06 (liquid) |
| cut | **miss** | 198173 | 1.54 | 2324 | 4.1e-05 s | 4 cores, 926 s | steady (-0.24 MB per 100 steps) | -5.8e-06 (liquid) |

- snapped, highest pressure at the lowest sensor, 3 mm (mbar; median of the experiment 91, band 75 to 131): 130.35

- snapped, time of the highest pressure at s1 (s): 0.42032

- snapped, time of the highest pressure at s2 (s): 0.44183

- snapped, time of the highest pressure at s3 (s): 0.44999

- snapped, time of the highest pressure at s4 (s): 0.43235

- cut, highest pressure at the lowest sensor, 3 mm (mbar; median of the experiment 91, band 75 to 131): 137.02

- cut, time of the highest pressure at s1 (s): 0.42104

- cut, time of the highest pressure at s2 (s): 0.44103

- cut, time of the highest pressure at s3 (s): 0.44999

- cut, time of the highest pressure at s4 (s): 0.43976

![results against the reference](figure.png)

Pressure at the three upper sensors (15, 30 and 80 mm over the floor). Dotted: median of the highest pressures of 100 repeats.

## What to know

**With the cells laid down for this case, three of the four numbers pass on both meshes: the speed of the front and the pressures at 15 and 30 mm. The top sensor (80 mm) reads 27 to 38 % too high**; the limit is 20 %.

**Two things were changed after the first attempt missed.** The water and the air can now be compressed, so the air cushions the blow when the falling water closes over it, and a turbulence model (k-omega SST) is on. The meshes are the same. Both changes were made with the answer known, so this is a
weaker proof than a run with everything fixed beforehand. What they did:

- The front was 11 % too fast; now it is 5 to 6 % too fast, inside the limit.
- The late blow at the top sensor was a matter of chance at the first attempt: a spike of about 5 milliseconds, 31 mbar with cut cells and 45 snapped, on meshes that hardly differ. The pass with cut cells there meant nothing. Now it is 38 and 42 mbar, and 42 with cells half as big. So it is no longer chance; it is simply too high.

**Finer cells do not bring it closer.** With cells half as big the front stays as it is (+5 %), but the first hit grows. At 15 mm it is 71 mbar snapped and 67 with cut cells (+23 and +16 %), at 30 mm 52 and 50 mbar (+19 and +15.2 %), and 15 % is allowed. There only the front passes, on both meshes. The peak of such a hit lasts a few milliseconds and gets sharper with finer cells.
Take the pressures here as the right size, not as proven to the percent.

**The pass at 30 mm leans on the late blow.** The table shows the highest pressure of the whole run, as was laid down before the first run, and at 30 mm that comes from the falling water (47 mbar). The first hit alone gives 37 mbar, about 15 % below the median of the experiment.

**What is left out.** The gate is not modelled: the water is simply let go. In the experiment the gate needs about 0.07 s to clear the way and holds the water back at first, a possible reason why the front is still a little fast. Other laboratories, listed in the same paper, measured from 1.14 to 1.74 for the same number. The third direction is left out too.

The lowest sensor (3 mm) is shown but not judged: its peak scatters from 75 to 131 mbar from one repeat to the next.

The very first pair of runs ended at 0.9 s, too early for the late blow. The runs now go to 1.3 s. The limits and the way the numbers are taken were not changed.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_air_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_air_cut.png)

The flow, snapped

![flow snapped](flow_air_snapped.png)

The flow, cut cells

![flow cut](flow_air_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | free surface that hits a wall |
| Solver module | compressibleVoF, incompressibleVoF |
| Mesh | slice 1.61 m long and 0.6 m high; cells 5 mm, 2.5 mm along the floor and at the wall that is hit |
| Fluid and model | water 997 kg/m3, 8.9e-7 m2/s, and air, both compressible (perfect gas, water with its compressibility); surface tension 0.072 N/m; k-omega SST, 2D |
| Boundaries | walls without slip; open at the top |
| Start | water at rest, 600 mm long and 300 mm high, let go at time 0 |
| Numerics | transient, MULES with compression |
| End | 1.3 s, after the water has fallen back |

## Reference

L. Lobovsky, E. Botia-Vera, F. Castellana, J. Mas-Soler, A. Souto-Iglesias, Experimental investigation of dynamic pressure loads during dam break, arXiv 1308.0115 (read): median and 95 % band of the peak pressure in 100 repeats, water height 300 mm; front speed.

Why this tolerance: The 95 % band of the 100 repeats is -7 to +10 % at 15 mm, -9 to +13 % at 30 mm and -20 to +20 % at 80 mm. Allowed: 15 %, 15 % and 20 %, a little more than the band for the two lower ones, because the gate and the third direction are left out. Front speed: 10 %.

Run with Tessera a046d173, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run dam_break_wall`. Set-ups without the mesh: `setup/`.
