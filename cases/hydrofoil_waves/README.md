# Waves behind an underwater wing

A small wing moves along under calm water and never touches the surface. Still it pulls a train of waves behind it that stand still as seen from the wing. How long
these waves are depends on the speed only.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| wave_length_over_chord | 2 | - | 2.066 | +3.31 % | 2.038 | +1.90 % | 7 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 74029 | 1.52 | 9783 | 0.00047 s | 4 cores, 2022 s | steady (+0.016 MB per 100 steps) | 0.0027 (liquid) |
| cut | pass | 70505 | 2.53 | 22255 | 0.00018 s | 4 cores, 3606 s | steady (+0.012 MB per 100 steps) | -0.0027 (liquid) |

- snapped, first trough (mm): -13.813

- snapped, first crest behind it (mm): 13.873

- snapped, the height still changes by (largest, mm): 42.488

- cut: stopped at the time limit of 60 minutes

- cut, first trough (mm): -12.494

- cut, first crest behind it (mm): 13.289

- cut, the height still changes by (largest, mm): 40.418

![results against the reference](figure.png)

Height of the water behind the wing (nose of the wing at 0), mean over the last 4 s.

## What to know

**The water in the tank swings to and fro.** The flow starts at full speed, and that sets off a long wave of about 20 mm between the two ends. It repeats every 4 s and does not die away within the 10 s of the run.
The waves of the wing (about 13 mm at the first crest) sit on top of it and stand still.

The evaluation was changed after the first result. At first the mean was to be taken over the last 3 s of 12 s. The run with cut cells stopped at 10 s, so only the moments between 9 and 10 s went into it, a quarter of a swing, and gave 2.012 chords. Now it is taken over the last eight half seconds,
one whole swing, so that the long wave cancels out. Both numbers lie within the tolerance. The runs were planned for 12 s; the one with cut cells reached its time limit at 10 s, so 10 s is now the end for both.

Only the length of the waves is judged, not their height.

The snapped mesh has a few very small cells at the sharp tail of the wing. With the time step limit of the cut cells (Courant number 0.9) it would have needed more than 3 hours, so it runs with a limit of 3, which gives about the same time step as with cut cells.
The limit for the water line is separate and the same for both.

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
| Physics | free surface and turbulent flow round a wing |
| Solver module | incompressibleVoF |
| Mesh | NACA 0012 of 203 mm chord at 5 degrees, 0.21 m under the surface, 0.175 m above the floor; cells 2.5 mm at the water line, 1.25 mm at the wing, no wall layers |
| Fluid and model | water and air, k-omega SST; speed 0.80 m/s (Froude number on the chord 0.567, Reynolds number 1.6e5); middle of the wing 1.034 chords under the calm surface |
| Boundaries | water and air come in at 0.80 m/s with the calm level; floor moves along; beach (damping zone) before the outlet; open to the air above |
| Start | uniform stream, level surface |
| Numerics | transient, k-omega SST with wall functions |
| End | 10 s, mean over the last 4 s (one swing of the tank) |

Not possible in the GUI, done by hand: nothing.

## Reference

J. H. Duncan, Journal of Fluid Mechanics 126, 507-520 (1983): the article itself is behind a pay wall and was not read. Its wave length for this depth (2.0 chords) is taken from Table 4.16 of a master thesis (J. Sprong, TU Delft 2019, https://resolver.tudelft.nl/uuid:58d1eaa7-f37f-40d2-980f-cd98b6905795). Second, independent check: exact theory of low waves on deep water, 2 pi U2 / g = 2.02 chords.

Why this tolerance: measured value given to two figures, theory 1 % beside it; waves only a few cells high

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run hydrofoil_waves`. Set-ups without the mesh: `setup/`.
