# Shock wave hits a helium bubble

A shock wave runs through air and hits a round column of helium. Sound is much faster in helium, so the shock races ahead inside, the column caves in from behind and a jet
of air shoots through it. The speeds of six features were measured from photographs in 1987.

[All cases](../../README.md)

## Result

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| incident_shock | 410 | m/s | 425.4 | +3.77 % | 425.5 | +3.79 % | 11 % |
| refracted_shock | 900 | m/s | 951.1 | +5.68 % | 949.2 | +5.47 % | 11 % |
| transmitted_shock | 393 | m/s | 384.9 | -2.07 % | 384.9 | -2.05 % | 11 % |
| upstream_edge | 170 | m/s | 192 | +12.97 % **miss** | 189.1 | +11.21 % **miss** | 11 % |
| downstream_edge | 145 | m/s | 133.6 | -7.90 % | 136.1 | -6.15 % | 11 % |
| air_jet | 230 | m/s | 212 | -7.84 % | 211.9 | -7.88 % | 11 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | **miss** | 86856 | 0.616 | 1098 | 6e-08 s | 4 cores, 164 s | steady (-0.62 MB per 100 steps) | -1 |
| cut | **miss** | 87348 | 1.89 | 1090 | 6e-08 s | 4 cores, 259 s | steady (-0.53 MB per 100 steps) | -1 |

![results against the reference](figure.png)

Way of the shock and of the bubble along the axis over time. Squares: cut cells, circles: snapped. Black: measured speeds.

## What to know

The bubble holds helium with 28 % of air by mass (from leaks through its skin in the experiment), as in the calculation of Quirk and Karni. No viscosity to speak of, no surface tension, no skin.
The domain is a plain box, so cut cells and snapped cells give nearly the same mesh.
A first run was thrown away: the gas ahead of the shock had started at the speed of the inlet (114.5 m/s) instead of at rest, because the start speed was left at its default. It gave no result.
The edges of the bubble do not move at a constant speed. The back edge runs at about 177 m/s in the first 40 microseconds and at about 200 m/s later on. The time over which each speed is taken was fixed before the first run (10 to 100 microseconds for the back edge) and has stayed so. Over that time the back edge is 11.2 % (cut cells) and 13.0 % (snapped) too fast, just outside the 11 % that the measurement allows; the other five speeds are inside.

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
| Physics | two gases with shocks |
| Solver module | compressibleVoF |
| Mesh | half of a tube 89 mm high, 200 mm long; cells 0.25 mm around the bubble and its path, 1 mm at the far ends |
| Fluid and model | air (gamma 1.4, R 287 J/(kg K)) and helium with 28 % air by mass (gamma 1.648, R 1578 J/(kg K)), both perfect gases at 1 bar and 293 K; shock of Mach 1.22; bubble 50 mm wide in a tube 89 mm high |
| Boundaries | air behind the shock comes in with its exact speed and temperature; far end 1 bar; walls without friction; symmetry on the axis |
| Start | shock 15 mm before the bubble, air at rest |
| Numerics | transient, pressure-based, van Leer |
| End | 0.29 ms |

Not possible in the GUI, done by hand: nothing.

## Reference

Haas and Sturtevant, Journal of Fluid Mechanics 181, 41-76 (1987), as Table 3 in J. J. Quirk and S. Karni, On the dynamics of a shock-bubble interaction, NASA ICASE report 94-75 (1994), https://ntrs.nasa.gov/citations/19950015908 (read: sizes in Figure 6, gases in Table 1, speeds in Table 3, uncertainty in section 4).

Why this tolerance: the uncertainty of the measured speeds, 11 % (read in the same report); a pressure-based solver smears shocks over several cells

Run with Tessera 972f0f11, mesher d0a92d88, OpenFOAM 14. Repeat: `tools/physics.py run shocked_helium_bubble`. Set-ups without the mesh: `setup/`.
