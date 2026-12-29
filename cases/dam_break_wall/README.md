# Dam break against a wall

A block of water 300 mm high is let go at one end of a tank, runs over the dry floor and slams into the wall at the other end. In the laboratory this was repeated a hundred
times, with pressure sensors in the wall: no two hits are the same, so there is a band and not one number.

[All cases](../../README.md)

## Result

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

**fine**: cells half as big, until the front has reached the wall (0.45 s); only its speed counts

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

The gate is not modelled: the water is simply let go. In the experiment the gate needs about 0.07 s to clear the way. The lowest sensor (3 mm) is shown but not judged: its peak scatters from 75 to 131 mbar
from one repeat to the next. No turbulence model.

**The first pair of runs was too short.** It ended at 0.9 s. The highest pressure at the uppermost sensor (80 mm) comes later, when the water that has run up the wall falls back (at about 1 s, as the paper says). That pair gave 19.4 mbar (cut cells) and 15.0 mbar (snapped) there, against 30.15 measured.
The runs now go to 1.3 s. The limits and the way the numbers are taken are as before.

**Do not count the pass at the top sensor.** Both runs put its highest pressure at 1.06 s, as the paper does. But in the runs this is a spike of about 5 milliseconds, at the same moment on all sensors, when the falling water closes over the air. Both fluids are
incompressible here, so nothing cushions that blow. Its height is chance: 31 mbar with cut cells (a pass) and 45 snapped (a miss), on meshes that hardly differ. Without the spike the sensor would show 20 and 23 mbar, both too low (30 measured).

**The first hit is right.** The two lower sensors peak within 3 and 7 % of the median with cut cells, and within 5 and 11 % snapped. (At 30 mm on the snapped mesh the spike is a little higher than the first hit: 45.9 against 38.7 mbar. The table shows the higher one, as was laid down.)

**The front is 11 % too fast on both meshes**, just outside the limit. It is not the cells: with cells half as big the speed is the same (1.732 and 1.736). The gate that is left out is a possible reason: in the laboratory it is pulled up in finite time and holds the water back at first. Other laboratories, listed in the same paper, measured from 1.14 to 1.74 for the same number.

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
| Physics | free surface that hits a wall |
| Solver module | incompressibleVoF |
| Mesh | slice 1.61 m long and 0.6 m high; cells 5 mm, 2.5 mm along the floor and at the wall that is hit |
| Fluid and model | water 997 kg/m3, 8.9e-7 m2/s, and air; surface tension 0.072 N/m; laminar equations, 2D |
| Boundaries | walls without slip; open at the top |
| Start | water at rest, 600 mm long and 300 mm high, let go at time 0 |
| Numerics | transient, MULES with compression |
| End | 1.3 s, after the water has fallen back |

Not possible in the GUI, done by hand: nothing.

## Reference

L. Lobovsky, E. Botia-Vera, F. Castellana, J. Mas-Soler, A. Souto-Iglesias, Experimental investigation of dynamic pressure loads during dam break, arXiv 1308.0115 (read): median and 95 % band of the peak pressure in 100 repeats, water height 300 mm; front speed.

Why this tolerance: The 95 % band of the 100 repeats is -7 to +10 % at 15 mm, -9 to +13 % at 30 mm and -20 to +20 % at 80 mm. Allowed: 15 %, 15 % and 20 %, a little more than the band for the two lower ones, because the gate and the third direction are left out. Front speed: 10 %.

Run with Tessera 972f0f11, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run dam_break_wall`. Set-ups without the mesh: `setup/`.
