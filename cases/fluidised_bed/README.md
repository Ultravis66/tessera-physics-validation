# Fluidised bed of glass beads

Air is blown from below through a heap of glass beads. Above a certain speed the heap behaves like boiling water: gas bubbles rise, burst and stir it. The measured
number is how high the beads are on average, at three air speeds.

[All cases](../../README.md)

## Result

**u125**: air speed 1.56 m/s (1.25 times what lifts the beads)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mean_height | 92 | mm | 89.23 | -3.01 % | 89.85 | -2.33 % | 15 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | info | 3864 | 0.0741 | 40005 | 0.00012 s | 2 cores, 2312 s | steady (-0.014 MB per 100 steps) | - |
| cut | info | 4275 | 2.25 | 75758 | 0.00012 s | 2 cores, 5416 s | steady (-0 MB per 100 steps) | - |

- snapped, the height goes up and down by (standard deviation, mm): 0.0043882

- snapped, change of the amount of beads (%): -9.9975e-05

- cut: stopped at the time limit of 90 minutes

- cut, the height goes up and down by (standard deviation, mm): 0.0011757

- cut, change of the amount of beads (%): -0.00032741

**u150**: air speed 1.88 m/s (1.5 times)

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mean_height | 114 | mm | 98.1 | -13.95 % | 98.89 | -13.25 % | 15 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | info | 3864 | 0.0741 | 40005 | 0.00012 s | 2 cores, 2385 s | steady (+0.003 MB per 100 steps) | - |
| cut | info | 4275 | 2.25 | 74344 | 0.00012 s | 2 cores, 5418 s | steady (+0.004 MB per 100 steps) | - |

- snapped, the height goes up and down by (standard deviation, mm): 0.0018469

- snapped, change of the amount of beads (%): -0.00065963

- cut: stopped at the time limit of 90 minutes

- cut, the height goes up and down by (standard deviation, mm): 0.08251

- cut, change of the amount of beads (%): -0.00016486

![results against the reference](figure.png)

Mean height of the beads over time. Dashed: measured means.

## What to know

**Not a validation, although the heights come out near the measured ones: this bed does not bubble.** Real beads of this size boil: bubbles rise, burst and make the height go up and down. In all runs here the air
only lifts the heap into an even, thinner bed that then stands still; its mean height goes up and down by less than 0.1 mm (standard deviation). So the runs are shown for information and count neither as pass nor as miss. At the lower speed the height agrees within
3 % for the wrong reason; at the higher one it is 13 to 15 % too low, just inside the 15 % that were allowed.
The third speed, 2.5 m/s, was stopped after 4 s (snapped) and 1.6 s (cut cells) to save time: also an even bed, 38 % beads, no bubbles, 143 mm high and still sinking (measured 135 mm).
Why is not proven. Candidates: the start is perfectly even and nothing disturbs it, as the holes of a real floor would; and with beads that lose little speed when they hit each other (restitution 0.97) this kind of model tends to give few
bubbles or none (from memory, not looked up). Next to try: an uneven start, cells of one bead diameter, or beads followed one by one.
Solver and memory are fine: 40 000 steps and more without growth.
Two-fluid model: the beads are treated as a second fluid with granular pressure, not one by one. With 60 beads across the bed this is at the edge of what such a model can do.
The camera of the experiment could not see the lowest 13 mm, so the mean height counts only beads above 13 mm, here too. The domain is a plain box.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_u125_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_u125_cut.png)

The flow, snapped

![flow snapped](flow_u125_snapped.png)

The flow, cut cells

![flow cut](flow_u125_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | gas with dense particles |
| Solver module | multiphaseEuler |
| Mesh | slice 150 mm wide and 700 mm high; cells 5 mm (2 bead diameters) |
| Fluid and model | 24,750 glass beads of 2.49 mm and 2526 kg/m3 in a bed 150 mm wide and 15 mm deep; air 1.2 kg/m3, 1.8e-5 Pa s; granular model with restitution 0.97, drag by Gidaspow |
| Boundaries | air comes evenly through the plate below; beads slide along the side walls with some friction; open at the top |
| Start | heap of 0.55 packing |
| Numerics | transient |
| End | 20 s, mean over the last 15 s |

Not possible in the GUI, done by hand: nothing.

## Reference

M. J. V. Goldschmidt et al., Powder Technology 142, 39-47 (2004), as Tables 1 and 2 in arXiv 1909.02067, https://arxiv.org/abs/1909.02067 (read; the article of 2004 was not read).

Why this tolerance: calculations bead by bead in the paper that was read are up to 12 % off; a two-fluid model is rougher

Run with Tessera ef4f8646, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run fluidised_bed`. Set-ups without the mesh: `setup/`.
