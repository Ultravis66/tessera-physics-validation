# Ringing of a round air-filled can

A flat round can (radius 0.1 m) is filled with air; in the middle the pressure is 100 Pa higher at the start. The bump sets off ring waves that run to and fro. The lowest tone follows from the
speed of sound and the first zero of the Bessel function J1: 2075 Hz.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f01 | 2075.4 | Hz | 2075 | +0.00 % | 2076 | +0.01 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 4948 | 0.821 | 6667 | - | 2 cores, 127 s | steady (+0.021 MB per 100 steps) | - |
| cut | pass | 5010 | 3.12 | 6667 | - | 2 cores, 133 s | steady (+0.016 MB per 100 steps) | - |

- snapped, second tone (Hz), exact 3799.9: 3791.7

- cut, second tone (Hz), exact 3799.9: 3792.3

![results against the reference](figure.png)

Spectrum of the pressure in the middle. The two black lines are the exact first and second tone.

## What to know

The tone is read from the peak of the spectrum of 10 ms (Hann window, parabola through the peak).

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
| Physics | acoustics |
| Solver module | fluid |
| Mesh | one cell thick (a slab first, then flattened), cells 2.5 mm (80 across), no layers |
| Fluid and model | air 288.15 K, laminar |
| Boundaries | wall: slips, no heat |
| Start | region: cylinder of radius 30 mm on the axis with 100 Pa more |
| Numerics | transient, backward in time, fixed step of 1.5e-6 s (sound crosses 0.2 of a cell); velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate") |
| End | 10 ms (20 periods) |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py (Bessel function J1 zero 3.8317)

Why this tolerance: 80 cells a wavelength: 0.2 %

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run acoustic_cavity`. Set-ups without the mesh: `setup/`.
