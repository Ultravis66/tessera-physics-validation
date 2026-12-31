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
| upstream_edge | 170 | m/s | 190.4 | +12.02 % **miss** | 189.1 | +11.22 % **miss** | 11 % |
| downstream_edge | 145 | m/s | 133.6 | -7.90 % | 136.1 | -6.15 % | 11 % |
| air_jet | 230 | m/s | 212 | -7.84 % | 211.9 | -7.88 % | 11 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | partial pass | 86856 | 0.616 | 1098 | 6e-08 s | 14 cores, 45 s | steady (-0.16 MB per 100 steps) | -1 |
| cut | partial pass | 87348 | 1.89 | 1090 | 6e-08 s | 14 cores, 47 s | steady (+0.028 MB per 100 steps) | -0.22 (liquid) |

- snapped, back edge on the axis, 10 to 100 microseconds after the hit (m/s), the measure of the first evaluation: 192.05

- cut, back edge on the axis, 10 to 100 microseconds after the hit (m/s), the measure of the first evaluation: 189.06

**finer mesh**: cells of half the size: 0.125 mm around the bubble and its path, 0.5 mm at the far ends

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| incident_shock | 410 | m/s | 425.6 | +3.80 % | 425.2 | +3.71 % | 11 % |
| refracted_shock | 900 | m/s | 969 | +7.67 % | 960.6 | +6.74 % | 11 % |
| transmitted_shock | 393 | m/s | 383.3 | -2.46 % | 383.9 | -2.32 % | 11 % |
| upstream_edge | 170 | m/s | 192.6 | +13.30 % **miss** | 191.6 | +12.73 % **miss** | 11 % |
| downstream_edge | 145 | m/s | 133.5 | -7.93 % | 143.2 | -1.24 % | 11 % |
| air_jet | 230 | m/s | 214.6 | -6.69 % | 214.9 | -6.58 % | 11 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | partial pass | 344708 | 0.864 | 2826 | 6e-08 s | 14 cores, 501 s | steady (-0.63 MB per 100 steps) | -0.22 (liquid) |
| cut | partial pass | 346027 | 1.12 | 2222 | 6e-08 s | 14 cores, 409 s | steady (-0.58 MB per 100 steps) | -0.22 (liquid) |

- snapped, back edge on the axis, 10 to 100 microseconds after the hit (m/s), the measure of the first evaluation: 192.85

- cut, back edge on the axis, 10 to 100 microseconds after the hit (m/s), the measure of the first evaluation: 191.29

![results against the reference](figure.png)

Way of the shock and of the bubble along the axis over time. Squares: cut cells, circles: snapped. Black: measured speeds.

## What to know

The bubble holds helium with 28 % of air by mass (from leaks through its skin in the experiment), as in the calculation of Quirk and Karni. No viscosity to speak of, no surface tension, no skin.
The domain is a plain box, so cut cells and snapped cells give nearly the same mesh.
A first run was thrown away: the gas ahead of the shock had started at the speed of the inlet (114.5 m/s) instead of at rest, because the start speed was left at its default. It gave no result.
**Five of the six speeds are inside the limit; the back edge of the bubble is 11 to 13 % too fast on every mesh,** just outside the 11 % that the measurement allows.

| mesh | cells | back edge, rearmost point | back edge on the axis (first evaluation) |
|---|---|---|---|
| cut cells, 0.25 mm | 87,348 | 189.1 m/s, +11.2 % | 189.1 m/s, +11.2 % |
| snapped, 0.25 mm | 86,856 | 190.4 m/s, +12.0 % | 192.1 m/s, +13.0 % |
| cut cells, 0.125 mm | 346,027 | 191.6 m/s, +12.7 % | 191.3 m/s, +12.5 % |
| snapped, 0.125 mm | 344,708 | 192.6 m/s, +13.3 % | 192.9 m/s, +13.4 % |

**The point that is followed was changed after the first result.** At first the back edge was taken on the axis. Quirk and Karni follow the rearmost point of the bubble, which later lies off the axis, so the result now does the same. It hardly matters: the two points run nearly equally fast in that time.
**The cells are not the reason.** With cells of half the size the back edge is a little faster still, about 192 m/s.
The back edge speeds up while it is watched: about 172 m/s in the first 40 microseconds, 194 to 197 m/s from 40 to 100. So the number depends on the stretch over which it is taken. That stretch (10 to 100 microseconds) was fixed before the first run and has stayed so. Over which one the speed was taken in the experiment was not found. Quirk and Karni calculated 178 m/s, with cells of 0.056 mm.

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

## Reference

Haas and Sturtevant, Journal of Fluid Mechanics 181, 41-76 (1987), as Table 3 in J. J. Quirk and S. Karni, On the dynamics of a shock-bubble interaction, NASA ICASE report 94-75 (1994), https://ntrs.nasa.gov/citations/19950015908 (read: sizes in Figure 6, gases in Table 1, speeds in Table 3, uncertainty in section 4).

Why this tolerance: the uncertainty of the measured speeds, 11 % (read in the same report); a pressure-based solver smears shocks over several cells

Run with Tessera 112dc35f, mesher 112dc35f, OpenFOAM 14. Repeat: `tools/physics.py run shocked_helium_bubble`. Set-ups without the mesh: `setup/`.
