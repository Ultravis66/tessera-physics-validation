# Bow shock in front of a ball

A ball flies at two and three times the speed of sound. The air cannot get out of the way in time and piles up in a shock that stands a little in front of the ball. How far in
front is known from wind tunnels, and how high the pressure gets at the nose is known exactly.

[All cases](../../README.md)

## Result

**Mach 3**: cells 0.05 mm in front of the nose

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| standoff_over_R | 0.20497 | - | 0.2156 | +5.21 % | 0.2154 | +5.08 % | 8 % |
| nose_pressure | 12.061 | - | 12.02 | -0.38 % | 12.02 | -0.32 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 21901 | 2.85 | 26667 | - | 4 cores, 921 s | steady (-0.003 MB per 100 steps) | -0.00026 |
| cut | pass | 21996 | 2.91 | 26667 | - | 2 cores, 1407 s | steady (+0.02 MB per 100 steps) | -0.00026 |

- snapped, the shock still moves by (last four moments, in R): 4.6501e-05

- cut, the shock still moves by (last four moments, in R): 9.0317e-05

**Mach 2**: cells 0.1 mm in front of the nose

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| standoff_over_R | 0.32145 | - | 0.347 | +7.94 % | 0.3474 | +8.07 % | 12 % |
| nose_pressure | 5.6404 | - | 5.625 | -0.28 % | 5.616 | -0.44 % | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 13923 | 1.68 | 13333 | - | 2 cores, 401 s | steady (-0 MB per 100 steps) | -0.0059 |
| cut | pass | 14064 | 2.91 | 13333 | - | 2 cores, 463 s | steady (-0.006 MB per 100 steps) | -0.006 |

- snapped, the shock still moves by (last four moments, in R): 0.0030525

- cut, the shock still moves by (last four moments, in R): 0.0037855

**Mach 3, coarser mesh**: cells 0.1 mm in front of the nose and twice the time step, for the mesh study

| Quantity | Reference | Unit | Snapped | Error | Cut cells | Error | Tolerance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| standoff_over_R | 0.20497 | - | 0.2161 | +5.43 % | 0.2161 | +5.45 % | 8 % |
| nose_pressure | 12.061 | - | 11.98 | -0.69 % | 11.92 | -1.18 % **miss** | 1 % |

| Run | Status | Cells | Max. skewness | Steps | Smallest step | Time on | Memory | Mass balance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| snapped | pass | 13923 | 1.68 | 13333 | - | 2 cores, 475 s | steady (-0.001 MB per 100 steps) | -0.00026 |
| cut | **miss** | 14064 | 2.91 | 13333 | - | 2 cores, 477 s | steady (-0.003 MB per 100 steps) | -0.00026 |

- snapped, the shock still moves by (last four moments, in R): 5.4146e-05

- cut, the shock still moves by (last four moments, in R): 0.00011145

![results against the reference](figure.png)

Pressure on the line through the nose. Dotted: place of the shock by the fit to wind tunnel data.

## What to know

No viscosity, as in the computation it is compared with. The time step is fixed: with the automatic step OpenFOAM's shockFluid counts the two side faces of the wedge as if sound crossed them.

**Mesh study at Mach 3.** The first mesh had cells of 0.1 mm in front of the nose: with cut cells the pressure at the nose came out 1.2 % too low, and 1 % is allowed. With cells half as big and half the time step both kinds of mesh are 0.3 to 0.4 % too low and pass, so that is the result shown.

The shock stands 5 to 8 % further out than the fit to the wind tunnel data. The other computation without viscosity named below found the same: 0.218 of the radius at Mach 3 and 0.354 at Mach 2, here 0.216 and 0.347.

## Pictures

Cells near the body, snapped

![mesh snapped](mesh_m3fine_snapped.png)

Cells near the body, cut cells

![mesh cut](mesh_m3fine_cut.png)

The flow, snapped

![flow snapped](flow_m3fine_snapped.png)

The flow, cut cells

![flow cut](flow_m3fine_cut.png)

## Set-up

|  |  |
| --- | --- |
| Physics | supersonic flow, detached shock |
| Solver module | shockFluid |
| Mesh | wedge one cell thick around the line of flight, front side of the ball and a little more; ball radius 10 mm; cells 0.05 mm (Mach 3) or 0.1 mm (Mach 2) in front of the nose, 0.2 mm in the rest of the shock layer, 0.4 mm outside |
| Fluid and model | air as a perfect gas, gamma 1.4, no viscosity; Mach 2 and 3 |
| Boundaries | supersonic inflow (0.1 bar, 220 K) ahead and at the outer side, supersonic outflow behind, slip on the ball |
| Start | the inflow everywhere |
| Numerics | transient to a steady state, central-upwind (Kurganov), Minmod |
| End | 0.2 ms, that is 12 to 18 times the flight past one ball diameter; mean of the last four saved moments |

## Reference

Stand-off: fit of F. S. Billig (1967) to wind tunnel data, 0.143 exp(3.24 / M^2), as quoted in L. J. Prust and L. Bildsten, arXiv 2310.20315 (read there; the 1967 paper was not read). Their own computation without viscosity gives 0.354 at Mach 2 and 0.218 at Mach 3, 10 % and 6 % above the fit. Pressure at the nose: exact formula of Rayleigh.

Why this tolerance: stand-off: the distance between the two published numbers (10 % and 6 %) plus 2 % for the cells, that is 12 % at Mach 2 and 8 % at Mach 3; nose pressure exact, 1 % for the cells

Run with Tessera 84262684, mesher , OpenFOAM 14. Repeat: `tools/physics.py run sphere_bow_shock`. Set-ups without the mesh: `setup/`.
