# Ideal flow round a cylinder

Flow without viscosity and without eddies round a cylinder of 1 m: the pressure on it is 1 - 4 sin^2, with -3 at the sides. OpenFOAM's potentialFoam solves one equation for it;
errors of the mesh at the wall show directly in the pressure.

[All cases](../../README.md)

## Result

Cells of 0.0125 m at the cylinder.

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cp_min | -3 | - | -3.037 | -1.24 % | -3.077 | -2.58 % | 3 % |
| Cp_rms | 0 | - | 0.03679 | +0.037  | 0.03349 | +0.033  | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 26830 | 0.843 | 1 | - | 1 core, 11 s | too short | - |
| cut | pass | 28216 | 2.98 | 1 | - | 1 core, 2 s | too short | - |

- snapped, Cp_rms of the exact speed put through the same evaluation: 0.00094384

- snapped, pressure coefficient at the side from the pressure file of the program (-writep): -1.1758

- cut, Cp_rms of the exact speed put through the same evaluation: 0.0009395

- cut, pressure coefficient at the side from the pressure file of the program (-writep): 0.74985

**coarse mesh**: cells of 0.025 m at the cylinder

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cp_min | -3 | - | -3.065 | -2.18 % | -3.002 | -0.06 % | 3 % |
| Cp_rms | 0 | - | 0.06322 | +0.063  | 0.06708 | +0.067  | 0.05  |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | too coarse | 8520 | 0.914 | 1 | - | 1 core, 2 s | too short | - |
| cut | too coarse | 7959 | 2.5 | 1 | - | 1 core, 2 s | too short | - |

- snapped, Cp_rms of the exact speed put through the same evaluation: 0.0045328

- snapped, pressure coefficient at the side from the pressure file of the program (-writep): -1.1879

- cut, Cp_rms of the exact speed put through the same evaluation: 0.0053671

- cut, pressure coefficient at the side from the pressure file of the program (-writep): 0.781

![results against the reference](figure.png)

Pressure coefficient round the cylinder, from the front (0 degrees) to the rear (180 degrees).

## What to know

**This case needs 0.0125 m cells at the cylinder (about 250 round it).** With 0.025 m both meshes were outside the tolerance for the mean difference of the pressure coefficient (0.05); with cells half as large both are inside. The tolerance was fixed before any run and was not changed; the coarse runs stay below as a mesh study.

| mesh | cells | lowest pressure | mean difference round the cylinder | |
|---|---|---|---|---|
| coarse, snapped | 8,520 | -2.2 % | 0.063 | too coarse |
| coarse, cut cells | 7,959 | -0.1 % | 0.067 | too coarse |
| refined, snapped | 26,830 | -1.2 % | 0.037 | **pass** |
| refined, cut cells | 28,216 | -2.6 % | 0.033 | **pass** |

**Where the error comes from.** From the two flanks, ahead and behind (45 to 75 and 105 to 135 degrees): on the coarse meshes the speed next to the wall comes out up to 2.5 % too low there, and the pressure coefficient is 0.11 to 0.15 too high at 60 and 120 degrees.
The mean difference about halves with the cell size: an error of first order in the cells at the wall, on both kinds of mesh. The evaluation itself is not the cause: the exact speed put into the same coarse cells gives 0.005.

The Simulation tab uses potentialFoam only as a start for another run. Here it is a run of its own: the boundaries are set in the form ("Start from a potential flow" on, for its settings), the files written,
and potentialFoam started with "Run a program..." (Mesh tab) with its option -writep.

The pressure compared here comes from the speed (Bernoulli), carried on to the wall from the cells next to it. The pressure file that potentialFoam writes with -writep is another thing: it solves an equation
in which the pressure has no slope at the wall, which is not true on a curved wall, and gives -1.2 (snapped) and +0.8 (cut cells) at the sides of the cylinder where the exact value is -3. The program itself calls it "approximate"; do not use it for loads.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_fine_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_fine_cut.png)

The flow, snapped

![flow snapped](flow_fine_snapped.png)

The flow, cut cells

![flow cut](flow_fine_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | potential flow |
| Solver module | incompressibleFluid |
| Mesh | one cell thick (a slab first, then flattened); 20 x 20 m, cells 0.4 m, 0.0125 m at the cylinder (about 250 round it); coarse mesh of the study: 0.025 m (126 round it) |
| Fluid and model | none |
| Boundaries | inlet: 1 m/s; outlet: pressure 0; bottom, top: symmetry; cylinder: wall that slips |
| Start | - |
| Numerics | potentialFoam with 10 corrections for slanted faces |
| End | - |

Not possible in the GUI, done by hand: nothing.

## Reference

own calculation, refs/references.py

Why this tolerance: walls 10 D away raise the top speed by 0.2 % (Cp -3.016)

Run with Tessera 32c9ba90, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run potential_cylinder`. Set-ups without the mesh: `setup/`.
