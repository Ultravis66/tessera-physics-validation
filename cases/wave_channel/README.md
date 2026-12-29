# Regular wave in a channel

A wave maker sends waves of 1.2 s and 40 mm height into 0.4 m of still water. At the far end a beach takes them out. Linear theory gives their length for this period and depth; the height should stay what the wave maker made.
Six gauges between 3 and 5 m measure both.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| wavelength | 1.9362 | m | 1.947 | +0.53 % | 1.949 | +0.64 % | 2 % |
| height_at_4m | 0.04 | m | 0.03913 | -2.17 % | 0.03874 | -3.16 % | 10 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 37672 | 0.809 | 1652 | 0.0012 s | 3 cores, 187 s | steady (-0.35 MB per 100 steps) | 0.0046 (liquid) |
| cut | pass | 33832 | 1.12 | 1529 | 0.0012 s | 3 cores, 166 s | steady (-0.14 MB per 100 steps) | 0.0047 (liquid) |

- snapped, height at the gauges from 3 to 4.8 m (mm): 39.0, 37.9, 38.3, 39.1, 37.8, 38.7

- snapped, fitted over (s): 8.4 to 12.0

- cut, height at the gauges from 3 to 4.8 m (mm): 38.6, 37.6, 37.8, 38.7, 37.5, 38.2

- cut, fitted over (s): 8.4 to 12.0

![results against the reference](figure.png)

Height of the surface over still water at the gauge 4 m from the inlet; black: linear theory with the same height, shifted to the same phase.

## What to know

The length comes from the phase between six gauges from 3 to 4.8 m, fitted over the last three periods (8.4 to 12 s), and the height from the gauge at 4 m over the same time.
There are only 6.4 cells over the height of the wave; the GUI warns of it and asks for 10 or more. The wave is 2 to 3 % lower than it was sent in. From gauge to gauge the height goes up and down by 1 to 1.4 mm; a weak wave thrown back by the beach would do that, but it was not measured apart.
The length is 0.5 to 0.6 % longer than linear theory. A wave of this height is a little longer than linear theory says, so not all of that is an error of the run; how much was not worked out.
**The water stands higher than the still level in the figure.** Waves carry a little water with them, and this channel is closed at the far end: theory (g a^2 / 2c) gives a rise of 1.8 mm in 12 s, the runs give 1.9 (cut cells) and 1.8 mm (snapped).
**A fault of Tessera that this case brought up, mended since.** In the first run with cut cells the water started 2.1 mm too high: the start level was filled in whole cells, and there the level of 0.4 m runs through a row of cells. Now a cell that the level cuts takes its share of the water, and both meshes start at 0.4000 m. The runs shown are the repeated ones; the wave with cut cells changed a little (height -3.2 % instead of -3.7 %, length +0.6 % instead of +0.7 %).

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
| Physics | water waves |
| Solver module | incompressibleVoF |
| Mesh | slice one cell thick, 8 m long and 0.6 m high, cells 25 mm, 6.25 mm round the surface |
| Fluid and model | Airy/Stokes wave, period 1.2 s, height 0.04 m, depth 0.4 m |
| Boundaries | inlet: wave inlet (Stokes 2nd order, 1.2 s, 40 mm); far end: wall behind a beach of 2 m; bottom: wall; top: open to the air |
| Start | level |
| Numerics | transient, water and air (GUI "Free surface"), laminar |
| End | 12 s |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (linear dispersion)

Why this tolerance: height decays numerically

Run with Tessera 84262684, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run wave_channel`. Set-ups without the mesh: `setup/`.
