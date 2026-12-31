# Physics validation of Tessera

Small flow and heat problems with a known answer, each meshed twice with [Tessera](https://github.com/Ultravis66/tessera): once with snapped cells, once with cut cells (the whole helium plume in 3D with snapped cells only). Mesh, set-up and run go through the requests of Tessera's own GUI, and OpenFOAM Foundation 14 solves them. The tolerances in [cases.json](cases.json) were fixed before the first run; one was made stricter afterwards ([t3a_plate](cases/t3a_plate/README.md)). In 38 of the cases the set-up, the mesh or the evaluation was changed after a first result; [the list](#changed-after-a-first-result) says what, and the page of each case says why. Every miss that is left stays in the table and the page of the case says why. "Partial pass" means that at least half of the compared numbers are within their tolerance and the page of the case explains the rest; the table says how many. "Narrowly" means that a number used up nine tenths of its tolerance or more.

The page of each case names the commit of Tessera it was run with: development versions on the way from 2.1.0 to 3.0.0.

**190 runs of 71 cases: 158 passed, 8 passed in part, 18 missed the tolerance, 1 did not run through, 5 for information.**

**68 extra runs on top of that: 13 passed, 2 passed in part, 32 missed the tolerance, 1 on a mesh that fails its check, 20 for information.** Coarser meshes, other settings, and tries to find out why a run missed. They are not in the count above; [the list](#extra-runs) names them (a mesh study may share one line), and the numbers are on the page of the case.

## In motion

**[Rising bubble (benchmark of Hysing)](cases/rising_bubble/README.md).** A light bubble rises in a heavier liquid: the entire tank, 1 m wide and 2 m high, 3 seconds. Left: the bubble (red) and the lines of the mesh; the fine cells (dark rim) travel with its surface. Right: the speed.

<a href="cases/rising_bubble/README.md"><img src="cases/rising_bubble/movie_soft_snapped.gif" width="640"></a>

**[Puffing helium plume](cases/helium_plume/README.md).** Helium rises from a slot in the floor and puffs by itself: 1.5 seconds, shown at a little under half speed; bright is pure helium. Left: a cut across the slot. Middle: the same with the mesh, whose fine cells follow the plume. Right: a cut along the slot. (This case misses its reference by 20 %, and its page says what is known about it.)

<a href="cases/helium_plume/README.md"><img src="cases/helium_plume/movie_snapped.gif" width="720"></a>

## Results

The error shown is the one closest to (or furthest over) its tolerance; every compared number is on the page of the case. Two values: snapped / cut cells.

| Physics | Case | Cells | Error snapped | Error cut cells | Memory | Status |
| --- | --- | --- | --- | --- | --- | --- |
| atmospheric boundary layer | [Wind profile over open ground](cases/abl_empty_fetch/README.md) | 10196 / 10148 | -0.79 % (U(10 m) at the outlet) | -2.16 % (k(10 m) at the outlet) | steady / steady | pass / pass |
| acoustics | [Ringing of a round air-filled can](cases/acoustic_cavity/README.md) | 4948 / 5010 | +0.00 % (f01) | +0.01 % (f01) | steady / steady | pass / pass |
| momentum source | [Actuator disk in a free stream](cases/actuator_disk/README.md) | 4925 / 4834 | -1.53 % (u_disk/U) | +2.55 % (u_wake/U) | steady / steady | pass / pass |
| buoyancy | [Natural convection between two horizontal cylinders](cases/annulus_convection/README.md), Ra1e4 | 8844 / 8720 | -2.02 % (keq(Ra 1e4)) | -1.24 % (keq(Ra 1e4)) | steady / steady | pass / pass |
| buoyancy | [Natural convection between two horizontal cylinders](cases/annulus_convection/README.md), Ra5e4 | 8844 / 8720 | -2.92 % (keq(Ra 5e4) inner) | -1.73 % (keq(Ra 5e4) inner) | steady / steady | pass, narrowly / pass |
| gas-liquid Euler-Euler | [Even bubble flow in a column](cases/bubble_column_holdup/README.md) | 2496 / 4634 | +0.30 % (gas_holdup) | +1.88 % (gas_holdup) | steady / steady | pass / pass |
| compressible two-phase | [Ringing gas bubble](cases/bubble_minnaert/README.md) | 3955736 / 815014 | -2.75 % (f) | -3.57 % (f) | - / - | pass / pass |
| surface tension with a contact angle | [Water climbing in a narrow tube](cases/capillary_rise/README.md) | 1584 / 2133 | -8.04 % (mean_height) | -9.09 % (mean_height) | steady / steady | **miss** / **miss** |
| buoyancy | [Heated square cavity](cases/cavity_convection/README.md), Ra1e4 | 6084 / 6492 | +0.29 % (Nu(1e4)) | +0.18 % (Nu(1e4)) | steady / steady | pass / pass |
| buoyancy | [Heated square cavity](cases/cavity_convection/README.md), Ra1e5 | 6084 / 6492 | +0.86 % (Nu(1e5)) | +0.50 % (Nu(1e5)) | steady / steady | pass / pass |
| buoyancy | [Heated square cavity](cases/cavity_convection/README.md), turned | 6308 / 6370 | +0.10 % (Nu(1e5)) | +0.57 % (Nu(1e5)) | steady / steady | pass / pass |
| conjugate heat transfer | [Heat through a pipe wall into the flow](cases/cht_pipe/README.md) | 192632 / 208502 | -0.50 % (dT_outer_minus_bulk) | +0.07 % (heat_balance) | steady / steady | pass / pass |
| premixed combustion | [Flame ball in a closed vessel](cases/closed_flame/README.md) | 59440 / 67547 | +0.054  (p(t)_rms) | +0.062  (p(t)_rms) | too short / too short | pass / pass |
| population balance | [Bubbles that merge](cases/coalescence/README.md) | 64 / 139 | +0.09 % (N/N0(20 s)) | +0.09 % (N/N0(20 s)) | steady / steady | pass / pass |
| electrostatics | [Electric field in a coaxial cable](cases/coax_field/README.md) | 7416 / 7529 | -0.14 % (phi(0.02 m)/V) | -0.14 % (phi(0.02 m)/V) | too short / too short | pass / pass |
| function object comfort (ISO 7730) | [Thermal comfort numbers](cases/comfort_index/README.md) | 512 / 1305 | -0.07 % (PMV(22 C)) | -0.07 % (PMV(22 C)) | too short / too short | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), wall | 3664 / 3752 | +0.0037 m/s (u_theta_rms) | +0.0039 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), frame | 3664 / 3752 | +0.0036 m/s (u_theta_rms) | +0.0039 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), sliding | 6560 / 19678 | +0.0036 m/s (u_theta_rms) | +0.0042 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, unsteady | [Cylinder in a channel, Re 100: vortex street](cases/cylinder_channel_re100/README.md) | 29634 / 29789 | -3.70 % (Cl_max) | -2.17 % (Cl_max) | steady / steady | pass / pass |
| laminar, steady | [Cylinder in a channel, Re 20](cases/cylinder_channel_re20/README.md) | 38422 / 37919 | -0.73 % (dp_front_rear) | -0.44 % (dp_front_rear) | steady / steady | pass / pass |
| free surface that hits a wall | [Dam break against a wall](cases/dam_break_wall/README.md) | 49003 / 50303 | +37.86 % (peak_s4) | +26.68 % (peak_s4) | steady / steady | partial pass (3 of 4) / partial pass (3 of 4) |
| drift flux | [Settling suspension](cases/drift_settling/README.md) | 10184 / 13726 | -1.11 % (interface_speed) | +0.23 % (interface_speed) | steady / steady | pass / pass |
| evaporating particles (spray physics) | [Water drop drying in warm air](cases/droplet_evaporation/README.md) | 304 / 604 | -0.28 % (T_drop) | -0.28 % (T_drop) | steady / steady | pass / pass |
| surface tension | [Drop at rest: the pressure inside](cases/droplet_pressure/README.md) | 54872 / 68828 | -15.39 % (dp) | +0.47 m/s (spurious_speed) | steady / steady | **miss** / **miss** |
| molecular gas (DSMC) | [Ball in a very thin gas](cases/dsmc_sphere/README.md) | 6520 / 10046 | -1.48 % (Cd) | -1.65 % (Cd) | steady / steady | pass / pass |
| liquid film | [Water film running down a rod](cases/falling_film/README.md) | 10656 / 9966 | +0.00 % (thickness) | broke off | steady / steady | pass / **failed** |
| conjugate heat transfer; porous medium | [Cold plate with fins as a porous block](cases/finned_cold_plate/README.md) | 15024 / 33850 | +0.63 % (solder) | +0.42 % (fins) | steady / steady | pass / pass |
| heat in metal and air together, air moved by its warmth | [Cooling fins: warm air rising between plates](cases/finned_heat_sink/README.md), gap8 | 21615 / 22167 | +3.84 % (nusselt) | +3.17 % (nusselt) | steady / steady | pass / pass |
| heat in metal and air together, air moved by its warmth | [Cooling fins: warm air rising between plates](cases/finned_heat_sink/README.md), gap5 | 18052 / 19221 | -1.07 % (nusselt) | -2.35 % (nusselt) | steady / steady | pass / pass |
| heat in metal and air together, air moved by its warmth | [Cooling fins: warm air rising between plates](cases/finned_heat_sink/README.md), gap8fine | 80675 / 81811 | +3.00 % (nusselt) | +2.94 % (nusselt) | steady / steady | pass / pass |
| free surface with a floating body | [A ball bobbing on water](cases/floating_sphere/README.md) | 222294 / 235164 | +4.50 % (decay_rate) | +5.67 % (decay_rate) | steady / steady | pass / pass |
| gas with dense particles | [Fluidised bed of glass beads](cases/fluidised_bed/README.md), u125 | 3864 / 4275 | -3.01 % (mean_height) | -2.33 % (mean_height) | steady / steady | info / info |
| gas with dense particles | [Fluidised bed of glass beads](cases/fluidised_bed/README.md), u150 | 3864 / 4275 | -13.95 % (mean_height) | -13.25 % (mean_height) | steady / steady | info / info |
| magnetohydrodynamics | [Liquid metal in a magnetic field](cases/hartmann/README.md) | 5544 / 5829 | -0.91 % (u_centre/u_mean) | -0.92 % (u_centre/u_mean) | too short / too short | pass / pass |
| conjugate heat transfer | [Two sleeves that touch, heated, round a water pipe](cases/heated_sleeves/README.md) | 84774 / 147741 | +1.39 % (layer) | -0.65 % (heater) | steady / steady | pass / pass |
| two gases that mix, driven by their weight | [Puffing helium plume](cases/helium_plume/README.md) | 265273 / - | -20.16 % (puffs_per_second) | - | steady / - | **miss** / - |
| free surface and turbulent flow round a wing | [Waves behind an underwater wing](cases/hydrofoil_waves/README.md) | 74029 / 70505 | +3.31 % (wave_length_over_chord) | +1.90 % (wave_length_over_chord) | steady / steady | pass / pass |
| electric conduction with heating | [Wire warmed by a current](cases/joule_wire/README.md) | 12864 / 17076 | -0.88 % (dT_axis) | -0.14 % (current) | too short / too short | pass / pass |
| elastic stress, thermal stress | [Thick pipe under pressure; the same with a hot inside](cases/lame_cylinder/README.md), pressure | 3635 / 3790 | -0.27 % (sigma_theta_inner) | -1.64 % (sigma_theta_inner) | too short / steady | pass / pass |
| elastic stress, thermal stress | [Thick pipe under pressure; the same with a hot inside](cases/lame_cylinder/README.md), thermal | 3635 / 3790 | +0.49 % (sigma_theta_inner_thermal) | +1.95 % (sigma_theta_inner_thermal) | too short / too short | pass / pass |
| three fluids | [Drop of one liquid between two others](cases/liquid_lens/README.md) | 6664 / 7095 | -5.47 % (lens_length) | -15.52 % (lens_length) | steady / steady | **miss** / **miss** |
| supersonic free jet with shocks | [Shock diamonds: the Mach disk of a jet](cases/mach_disk_jet/README.md), npr10 | 27196 / 27597 | +2.07 % (x_disk_over_D) | +2.33 % (x_disk_over_D) | steady / steady | pass / pass |
| supersonic free jet with shocks | [Shock diamonds: the Mach disk of a jet](cases/mach_disk_jet/README.md), npr6 | 27196 / 27597 | -3.49 % (x_disk_over_D) | -2.83 % (x_disk_over_D) | steady / steady | pass / pass |
| fire: fuel and air burn where they meet | [Height of a small gas flame](cases/methane_flame/README.md), nogravity | 10892 / 10994 | -15.57 % (length_over_dRe) | -15.58 % (length_over_dRe) | steady / steady | pass / pass |
| fire: fuel and air burn where they meet | [Height of a small gas flame](cases/methane_flame/README.md), gravity | 10892 / 10994 | +23.46 % (length_over_dRe) | +23.44 % (length_over_dRe) | steady / steady | **miss** / **miss** |
| fire: fuel and air burn where they meet | [Height of a small gas flame](cases/methane_flame/README.md), gravityfine | - / 39188 | - | +2.53 % (length_over_dRe) | - / steady | - / info |
| cavitation | [Cavitating orifice](cases/nurick_orifice/README.md), p2.5 | 7381 / 8214 | +0.39 % (Cd(2.5 bar)) | +1.79 % (Cd(2.5 bar)) | steady / steady | pass / pass |
| cavitation | [Cavitating orifice](cases/nurick_orifice/README.md), p5 | 7381 / 8214 | -2.84 % (Cd(5 bar)) | -1.48 % (Cd(5 bar)) | steady / steady | pass / pass |
| moving mesh, prescribed motion | [Cylinder swinging in a filled vessel](cases/oscillating_cylinder/README.md) | 14852 / 15041 | +1.31 % (damping) | -0.32 % (added_mass_coefficient) | steady / steady | pass / pass |
| gas-solid Euler-Euler, packed bed | [Air through a resting bed of beads](cases/packed_bed_dp/README.md) | 3016 / 5549 | -3.34 % (dp_half) | -0.90 % (dp_half) | steady / steady | pass / pass |
| open channel flow | [Parshall flume: how farms measure water](cases/parshall_flume/README.md), q1 | 51893 / 69355 | -5.79 % (flow_by_formula_over_true) | -8.78 % (flow_by_formula_over_true) | steady / steady | **miss** / **miss** |
| open channel flow | [Parshall flume: how farms measure water](cases/parshall_flume/README.md), q2 | 63619 / 81623 | -4.55 % (flow_by_formula_over_true) | -2.96 % (flow_by_formula_over_true) | steady / steady | pass, narrowly / pass |
| porous medium (Darcy with wall friction) | [Pipe filled with porous matter](cases/pipe_brinkman/README.md) | 61712 / 69597 | -0.18 % (u_max_over_u_mean) | -0.14 % (u_max_over_u_mean) | steady / steady | pass / pass |
| forced convection, given heat flux | [Heat transfer in a laminar pipe, even heat flux](cases/pipe_heat_flux/README.md) | 14364 / 16589 | +0.68 % (Nu_developed) | -0.20 % (dT_bulk) | steady / steady | pass / pass |
| forced convection | [Heat transfer in a laminar pipe, wall at a fixed temperature](cases/pipe_heat_wall_T/README.md) | 17964 / 20496 | +1.86 % (Nu_developed) | +1.83 % (Nu_developed) | steady / steady | pass, narrowly / pass, narrowly |
| viscoelastic (Maxwell with solvent = Oldroyd-B) | [Elastic liquid set in motion in a pipe](cases/pipe_oldroyd/README.md) | 10560 / 12761 | -3.09 % (t_overshoot) | -2.60 % (t_overshoot) | steady / steady | pass / pass |
| non-Newtonian | [Shear-thinning liquid in a pipe](cases/pipe_power_law/README.md) | 17472 / 20193 | -0.95 % (u_max_over_u_mean) | -0.78 % (u_max_over_u_mean) | steady / steady | pass / pass |
| passive scalar, residence time | [Dye and age of the water in a laminar pipe](cases/pipe_scalar_age/README.md) | 14364 / 16589 | -0.32 % (mean_age_outlet) | -0.32 % (mean_age_outlet) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), kOmegaSST | 19980 / 24012 | -1.84 % (friction_factor) | -0.99 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), kEpsilon | 19980 / 24012 | -0.00 % (friction_factor) | -0.29 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), realizableKE | 19980 / 24012 | -4.17 % (friction_factor) | -4.63 % (friction_factor) | steady / steady | pass / pass, narrowly |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), RNGkEpsilon | 19980 / 24012 | -3.50 % (friction_factor) | -3.78 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), SpalartAllmaras | 19980 / 24012 | +6.18 % (friction_factor) | +6.09 % (friction_factor) | steady / steady | **miss** / **miss** |
| elastic stress | [Plate with a hole under tension](cases/plate_hole/README.md) | 5514 / 6246 | +1.01 % (sigma_xx_max/load) | +1.25 % (sigma_xx_max/load) | too short / too short | pass / pass |
| potential flow | [Ideal flow round a cylinder](cases/potential_cylinder/README.md) | 26830 / 28216 | +0.037  (Cp_rms) | -2.58 % (Cp_min) | too short / too short | pass / pass |
| supersonic expansion | [Mach 2 round a corner of 15 degrees](cases/prandtl_meyer/README.md) | 23221 / 23412 | -0.03 % (M2) | -0.05 % (M2) | steady / steady | pass / pass |
| radiation (discrete ordinates; view factors) | [Radiation between two round walls](cases/radiation_cylinders/README.md), cylinders | 1820 / 1877 | -0.25 % (q_rad_cylinders) | -0.37 % (q_rad_cylinders) | too short / too short | pass / pass |
| radiation (discrete ordinates; view factors) | [Radiation between two round walls](cases/radiation_cylinders/README.md), spheres | 7704 / 10076 | -0.65 % (q_rad_spheres) | -0.88 % (q_rad_spheres) | too short / too short | pass / pass |
| chemistry | [Self-ignition in a closed ball](cases/reactor_0d/README.md) | 32 / 59 | +0.33 % (ignition_delay) | +0.33 % (ignition_delay) | too short / steady | pass / pass |
| two fluids: surface tension and buoyancy | [Rising bubble (benchmark of Hysing)](cases/rising_bubble/README.md) | 12324 / 13038 | -1.54 % (y_c(3 s)) | -1.44 % (y_c(3 s)) | steady / steady | partial pass (2 of 3) / partial pass (2 of 3) |
| Lagrangian particles | [Small glass ball sinking in water](cases/settling_particle/README.md) | 1248 / 2292 | -1.16 % (u_terminal_SN) | -1.16 % (u_terminal_SN) | steady / steady | pass / pass |
| two gases with shocks | [Shock wave hits a helium bubble](cases/shocked_helium_bubble/README.md) | 86856 / 87348 | +12.02 % (upstream_edge) | +11.22 % (upstream_edge) | steady / steady | partial pass (5 of 6) / partial pass (5 of 6) |
| two fluids with a free surface: gravity waves | [Sloshing in a round tank](cases/sloshing_cylinder/README.md) | 44384 / 53178 | -0.08 % (period) | +1.9e-06  (volume_change) | steady / steady | pass / pass |
| compressible, unsteady: shock, contact, expansion | [Shock tube in a round pipe](cases/sod_tube/README.md) | 53064 / 67406 | +0.0038 kg/m3 (rho_L1_error) | +0.0041 kg/m3 (rho_L1_error) | steady / steady | pass / pass |
| species diffusion | [Two gases mixing in a closed tube](cases/species_tube/README.md) | 26264 / 33853 | +0.00018  (Y_rms) | +0.0033  (Y(x=0, 60 s)) | steady / steady | pass / pass |
| supersonic flow, detached shock | [Bow shock in front of a ball](cases/sphere_bow_shock/README.md), Mach 3 | 21901 / 21996 | +5.21 % (standoff_over_R) | +5.08 % (standoff_over_R) | steady / steady | pass / pass |
| supersonic flow, detached shock | [Bow shock in front of a ball](cases/sphere_bow_shock/README.md), Mach 2 | 13923 / 14064 | +7.94 % (standoff_over_R) | +8.07 % (standoff_over_R) | steady / steady | pass / pass |
| heat conduction in a solid, unsteady | [Hot ball cooling in air](cases/sphere_cooling/README.md) | 3280 / 4527 | -0.0011  (theta_centre(Fo 1)) | -0.00042  (theta_centre(Fo 1)) | too short / too short | pass / pass |
| body moved by the flow (rigid body motion) | [Cylinder on a spring, moved by the liquid](cases/spring_cylinder/README.md) | 14852 / 15041 | +1.15 % (log_decrement) | +0.47 % (log_decrement) | steady / steady | pass / pass |
| melting and solidification | [Melting front in a block](cases/stefan_melting/README.md) | 1152 / 1188 | +0.05 % (front(1000 s)) | +0.12 % (front(1000 s)) | steady / steady | pass / pass |
| laminar-turbulent transition (k-omega SST LM, k-kL-omega) | [Flat plate T3A: laminar to turbulent](cases/t3a_plate/README.md), kOmegaSSTLM | 23840 / 21445 | +15.00 % (x_onset) | -4.07 % (Cf(1.095 m)) | steady / steady | pass / pass |
| laminar-turbulent transition (k-omega SST LM, k-kL-omega) | [Flat plate T3A: laminar to turbulent](cases/t3a_plate/README.md), kkLOmega | 23840 / 21445 | +4.32 % (Cf(1.095 m)) | -30.00 % (x_onset) | steady / steady | pass / partial pass (1 of 2) |
| laminar, unsteady; order of accuracy without walls | [Decaying vortex in a turned box](cases/taylor_green_2d/README.md), h20 | 2436 / 2559 | -0.32 % (E_end_over_E_start) | +0.26 % (E_end_over_E_start) | steady / steady | pass / pass |
| laminar, unsteady; order of accuracy without walls | [Decaying vortex in a turned box](cases/taylor_green_2d/README.md), h10 | 9888 / 10124 | +0.00 % (E_end_over_E_start) | +0.35 % (E_end_over_E_start) | steady / steady | pass / pass |
| rotating flow, start of an instability | [Taylor vortices: doughnuts between two cylinders](cases/taylor_vortices/README.md) | 133912 / 159515 | +14.35 % (growth_rate_Re60) | -7.32 % (growth_rate_Re80) | steady / steady | pass, narrowly / pass |
| laminar flow that turns unsteady | [Tesla's valve: a pipe without moving parts that likes one direction](cases/tesla_valve/README.md), re500 | 62156 / 150848 | +80.39 % (diodicity) | +106.09 % (diodicity) | steady / steady | **miss** / **miss** |
| laminar flow that turns unsteady | [Tesla's valve: a pipe without moving parts that likes one direction](cases/tesla_valve/README.md), re500narrow | 63062 / - | +24.15 % (diodicity) | - | steady / - | **miss** / - |
| laminar flow that turns unsteady | [Tesla's valve: a pipe without moving parts that likes one direction](cases/tesla_valve/README.md), re500fine | 193090 / - | +106.83 % (diodicity) | - | steady / - | **miss** / - |
| laminar flow that turns unsteady | [Tesla's valve: a pipe without moving parts that likes one direction](cases/tesla_valve/README.md), re100 | 62156 / 150848 | +0.28  (diodicity) | +0.18  (diodicity) | steady / steady | **miss** / pass |
| LES (WALE, Smagorinsky, k equation; no model as a control) | [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), WALE | 262144 / 274480 | -5.08 % (t_peak) | -5.08 % (t_peak) | steady / steady | pass / pass |
| viscous heating | [Oil film warmed by its own shear](cases/viscous_heating/README.md) | 219592 / 55193 | -2.76 % (dT_max) | +1.05 % (heat_out) | steady / steady | pass, narrowly / pass |
| wall boiling | [Boiling refrigerant in a heated pipe](cases/wall_boiling/README.md) | 8744 / 14530 | +0.1  (void_profile_rms) | +0.077  (void_profile_rms) | steady / steady | partial pass (1 of 2) / pass, narrowly |
| water waves | [Regular wave in a channel](cases/wave_channel/README.md) | 37672 / 33832 | +0.53 % (wavelength) | +0.64 % (wavelength) | steady / steady | pass / pass |
| supersonic/hypersonic, oblique shock | [Mach 5 on a wedge of 15 degrees](cases/wedge_mach5/README.md), central | 20653 / 21224 | -0.19 % (M2) | -0.46 % (M2) | steady / steady | pass / pass |
| supersonic/hypersonic, oblique shock | [Mach 5 on a wedge of 15 degrees](cases/wedge_mach5/README.md), ausm | 20653 / 21224 | -0.22 % (M2) | -0.51 % (M2) | steady / steady | pass / pass |
| laminar, unsteady, time-varying boundary | [Pulsating pipe flow](cases/womersley_pipe/README.md) | 53872 / 59193 | -0.83 % (u_centre_amplitude) | -1.50 % (u_centre_amplitude) | steady / steady | pass / pass |

## Extra runs

| Case and run | What is different | Mesh | Cells | Error | Status |
| --- | --- | --- | --- | --- | --- |
| [Wind profile over open ground](cases/abl_empty_fetch/README.md), capped | as the GUI sets it up: nutMaxCoeff at OpenFOAM's own value, 1e5 | snapped | 10196 | -29.33 % (k(10 m) at the outlet) | **miss** |
| [Wind profile over open ground](cases/abl_empty_fetch/README.md), capped | as the GUI sets it up: nutMaxCoeff at OpenFOAM's own value, 1e5 | cut cells | 10148 | -32.97 % (k(10 m) at the outlet) | **miss** |
| [Ringing gas bubble](cases/bubble_minnaert/README.md), mesh study | refined until it passes: 0.3 mm cells round the bubble (snapped), 0.5 mm (cut cells) | snapped / cut cells | 3955736 / 815014 | -2.75 % (f) / -3.57 % (f) | pass |
| [Ringing gas bubble](cases/bubble_minnaert/README.md), slice, 0.5 mm | round slice, 0.5 mm | snapped | 2554 | -3.96 % (f) | pass, narrowly |
| [Ringing gas bubble](cases/bubble_minnaert/README.md), slice, 0.5 mm | round slice, 0.5 mm | cut cells | 2487 | -3.69 % (f) | pass, narrowly |
| [Ringing gas bubble](cases/bubble_minnaert/README.md), slice, 0.25 mm | round slice, 0.25 mm | snapped | 6984 | -2.65 % (f) | pass |
| [Ringing gas bubble](cases/bubble_minnaert/README.md), slice, 0.25 mm | round slice, 0.25 mm | cut cells | 6715 | -2.59 % (f) | pass |
| [Water climbing in a narrow tube](cases/capillary_rise/README.md), fine | cells half as large (0.05 mm), for information | snapped | 7164 | -8.25 % (mean_height) | info |
| [Water climbing in a narrow tube](cases/capillary_rise/README.md), fine | cells half as large (0.05 mm), for information | cut cells | 8290 | -8.70 % (mean_height) | info |
| [Dam break against a wall](cases/dam_break_wall/README.md), first attempt | no turbulence model, and air that cannot be compressed | snapped | 49003 | +50.48 % (peak_s4) | **miss** |
| [Dam break against a wall](cases/dam_break_wall/README.md), first attempt | no turbulence model, and air that cannot be compressed | cut cells | 50303 | +10.89 % (front_speed) | **miss** |
| [Dam break against a wall](cases/dam_break_wall/README.md), finer, with compressible air | as the result, cells half as big | snapped | 195579 | +39.35 % (peak_s4) | **miss** |
| [Dam break against a wall](cases/dam_break_wall/README.md), finer, with compressible air | as the result, cells half as big | cut cells | 198173 | +36.41 % (peak_s4) | **miss** |
| [Dam break against a wall](cases/dam_break_wall/README.md), finer first attempt | as the first attempt, cells half as big, until the front has reached the wall (0.45 s); only its speed counts | snapped | 195579 | +11.28 % (front_speed) | **miss** |
| [Dam break against a wall](cases/dam_break_wall/README.md), finer first attempt | as the first attempt, cells half as big, until the front has reached the wall (0.45 s); only its speed counts | cut cells | 198173 | +11.02 % (front_speed) | **miss** |
| [Water film running down a rod](cases/falling_film/README.md), coarse | cells of 4 mm on the rod | snapped | 2368 | -0.00 % (thickness) | pass |
| [Water film running down a rod](cases/falling_film/README.md), coarse | cells of 4 mm on the rod | cut cells | 2697 | +0.00 % (thickness) | **bad mesh** |
| [Puffing helium plume](cases/helium_plume/README.md), first attempt, a thin slice | a slice one cell thick through an endless slot, 20 mm wide, 0.20 m/s, cells down to 0.5 mm, two passes per time step | snapped | 32710 | -47.02 % (puffs_per_second) | **miss** |
| [Puffing helium plume](cases/helium_plume/README.md), first attempt, a thin slice | a slice one cell thick through an endless slot, 20 mm wide, 0.20 m/s, cells down to 0.5 mm, two passes per time step | cut cells | 31988 | -42.74 % (puffs_per_second) | **miss** |
| [Puffing helium plume](cases/helium_plume/README.md), half a slice | a control for the slice: its right half only, with a mirror plane in the middle, so that both sides must roll up together | snapped | 16261 | -17.32 % (puffs_per_second) | **miss** |
| [Puffing helium plume](cases/helium_plume/README.md), half a slice | a control for the slice: its right half only, with a mirror plane in the middle, so that both sides must roll up together | cut cells | 15940 | -17.79 % (puffs_per_second) | **miss** |
| [Thick pipe under pressure; the same with a hot inside](cases/lame_cylinder/README.md), pressure, coarse mesh | 100 bar inside, cells 5 mm | snapped | 878 | -0.02 % (u_r_inner) | pass |
| [Thick pipe under pressure; the same with a hot inside](cases/lame_cylinder/README.md), pressure, coarse mesh | 100 bar inside, cells 5 mm | cut cells | 947 | -3.29 % (sigma_theta_inner) | too coarse |
| [Thick pipe under pressure; the same with a hot inside](cases/lame_cylinder/README.md), thermal, coarse mesh | the hot inside, cells 5 mm | snapped | 878 | +0.67 % (sigma_theta_inner_thermal) | pass |
| [Thick pipe under pressure; the same with a hot inside](cases/lame_cylinder/README.md), thermal, coarse mesh | the hot inside, cells 5 mm | cut cells | 947 | +4.04 % (sigma_theta_inner_thermal) | pass |
| [Drop of one liquid between two others](cases/liquid_lens/README.md), aligned | cells 10 mm, cut cells only: start shapes moved by 3.33 mm in x and y, so that the boundary of the two liquids lies on cell faces | cut cells | 7095 | -5.40 % (lens_length) | **miss** |
| [Drop of one liquid between two others](cases/liquid_lens/README.md), unshifted | cells 10 mm, cut cells only: "Grid shift" 0 instead of 0.333 in the mesh settings, so that the same boundary lies on cell faces | cut cells | 7000 | -5.46 % (lens_length) | **miss** |
| [Drop of one liquid between two others](cases/liquid_lens/README.md), coarse | cells 20 mm | snapped | 1632 | -6.39 % (lens_length) | **miss** |
| [Drop of one liquid between two others](cases/liquid_lens/README.md), coarse | cells 20 mm | cut cells | 1760 | -10.56 % (lens_length) | **miss** |
| [Heat transfer in a laminar pipe, wall at a fixed temperature](cases/pipe_heat_wall_T/README.md), long | run on to 2,500 steps to check the memory | snapped | 17964 | +1.86 % (Nu_developed) | info |
| [Heat transfer in a laminar pipe, wall at a fixed temperature](cases/pipe_heat_wall_T/README.md), long | run on to 2,500 steps to check the memory | cut cells | 20496 | +1.83 % (Nu_developed) | info |
| [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), SpalartAllmarasFine | Spalart-Allmaras, cells half as large (first cell as before), for information | snapped | 75962 | +4.70 % (friction_factor) | info |
| [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), SpalartAllmarasFine | Spalart-Allmaras, cells half as large (first cell as before), for information | cut cells | 84021 | +5.68 % (friction_factor) | info |
| [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), SpalartAllmarasFineLong | as the one before, run on to 4,000 steps to check the memory | cut cells | 84021 | +5.59 % (friction_factor) | info |
| [Ideal flow round a cylinder](cases/potential_cylinder/README.md), coarse mesh | cells of 0.025 m at the cylinder | snapped | 8520 | +0.063  (Cp_rms) | too coarse |
| [Ideal flow round a cylinder](cases/potential_cylinder/README.md), coarse mesh | cells of 0.025 m at the cylinder | cut cells | 7959 | +0.067  (Cp_rms) | too coarse |
| [Rising bubble (benchmark of Hysing)](cases/rising_bubble/README.md), usual surface setting | the same refined mesh with interface compression 1 | snapped | 12324 | -1.41 % (y_c(3 s)) | **miss** |
| [Rising bubble (benchmark of Hysing)](cases/rising_bubble/README.md), first attempt | equal cells of 6.3 mm everywhere, interface compression 1 | snapped | 50244 | -1.66 % (y_c(3 s)) | **miss** |
| [Rising bubble (benchmark of Hysing)](cases/rising_bubble/README.md), first attempt | equal cells of 6.3 mm everywhere, interface compression 1 | cut cells | 51678 | -1.74 % (y_c(3 s)) | **miss** |
| [Shock wave hits a helium bubble](cases/shocked_helium_bubble/README.md), finer mesh | cells of half the size: 0.125 mm around the bubble and its path, 0.5 mm at the far ends | snapped | 344708 | +13.30 % (upstream_edge) | partial pass (5 of 6) |
| [Shock wave hits a helium bubble](cases/shocked_helium_bubble/README.md), finer mesh | cells of half the size: 0.125 mm around the bubble and its path, 0.5 mm at the far ends | cut cells | 346027 | +12.73 % (upstream_edge) | partial pass (5 of 6) |
| [Bow shock in front of a ball](cases/sphere_bow_shock/README.md), Mach 3, coarser mesh | cells 0.1 mm in front of the nose and twice the time step, for the mesh study | snapped | 13923 | -0.69 % (nose_pressure) | pass |
| [Bow shock in front of a ball](cases/sphere_bow_shock/README.md), Mach 3, coarser mesh | cells 0.1 mm in front of the nose and twice the time step, for the mesh study | cut cells | 14064 | -1.18 % (nose_pressure) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), WALE_linear | WALE, 64 cells each way, plain linear scheme for the velocity (cut cells only) | cut cells | 274480 | -4.18 % (t_peak) | pass |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), WALE_32 | the LES model WALE, 32 cells each way | snapped | 32768 | -39.21 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), WALE_32 | the LES model WALE, 32 cells each way | cut cells | 35863 | -38.53 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), Smagorinsky_32 | the LES model of Smagorinsky, 32 cells each way | snapped | 32768 | -38.08 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), Smagorinsky_32 | the LES model of Smagorinsky, 32 cells each way | cut cells | 35863 | -37.85 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), kEqn_32 | the LES model with an equation for the energy of the small eddies, 32 cells each way | snapped | 32768 | -38.53 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), kEqn_32 | the LES model with an equation for the energy of the small eddies, 32 cells each way | cut cells | 35863 | -37.85 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), laminar_32 | no model, 32 cells each way: what the cells and the scheme do alone | snapped | 32768 | -40.11 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), laminar_32 | no model, 32 cells each way: what the cells and the scheme do alone | cut cells | 35863 | -39.44 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), WALE_32_linear | WALE, 32 cells each way, plain linear scheme | snapped | 32768 | -36.50 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), WALE_32_linear | WALE, 32 cells each way, plain linear scheme | cut cells | 35863 | -37.40 % (t_peak) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), laminar_32_linear | no model, 32 cells each way, plain linear scheme | snapped | 32768 | -24.20 % (peak_dissipation) | **miss** |
| [Taylor-Green vortex, Re 1600](cases/tgv_re1600/README.md), laminar_32_linear | no model, 32 cells each way, plain linear scheme | cut cells | 35863 | -20.72 % (peak_dissipation) | **miss** |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md), coarse mesh | the same oil, cells 0.1 mm (20 across the gap) | snapped | 13440 | -24.79 % (dT_max) | too coarse |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md), coarse mesh | the same oil, cells 0.1 mm (20 across the gap) | cut cells | 13760 | -7.59 % (dT_max) | too coarse |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md), 40 cells across the gap | the same oil, cells 0.05 mm (40 across the gap) | snapped | 54548 | -8.29 % (dT_max) | too coarse |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md), coarse mesh, no limiter | the coarse mesh with the gradient limiter switched off | snapped | 13440 | -14.10 % (dT_max) | too coarse |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md), coarse mesh, no limiter | the coarse mesh with the gradient limiter switched off | cut cells | 13760 | +6.04 % (dT_max) | too coarse |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md), lighter liquid, coarse mesh | heat capacity 300 J/(kg K) (the smallest the GUI takes), Prandtl number 1950; the exact answer is the same | snapped | 13440 | -10.70 % (dT_max) | too coarse |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md), lighter liquid, coarse mesh | heat capacity 300 J/(kg K) (the smallest the GUI takes), Prandtl number 1950; the exact answer is the same | cut cells | 13760 | -1.32 % (dT_max) | pass |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md), lighter liquid, fine mesh | the lighter liquid with cells of half the size | snapped | 54548 | -2.84 % (dT_max) | pass, narrowly |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md), lighter liquid, fine mesh | the lighter liquid with cells of half the size | cut cells | 55193 | +0.73 % (heat_out) | pass |

## Changed after a first result

What the first result was, and what was changed after it was seen. The tolerances stayed as they were, but for the one made stricter.

| Case | What was changed | First result |
| --- | --- | --- |
| [Wind profile over open ground](cases/abl_empty_fetch/README.md) | OpenFOAM's cap on the turbulent viscosity raised | missed |
| [Natural convection between two horizontal cylinders](cases/annulus_convection/README.md) | smaller pseudo time step | cut cells: stopped with an error |
| [Even bubble flow in a column](cases/bubble_column_holdup/README.md) | the seconds that count: 1.5 to 4 s, not 4 to 8 s | snapped missed |
| [Ringing gas bubble](cases/bubble_minnaert/README.md) | finer cells | missed |
| [Water climbing in a narrow tube](cases/capillary_rise/README.md) | start at rest; rest height from the turning points, not from the mean of the last quarter | set up wrongly; then missed, as now |
| [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md) | smaller time step and a scheme of second order in time; error over all cells, not along eight lines | sliding mesh: torque 7 to 8 % too high |
| [Cylinder in a channel, Re 100: vortex street](cases/cylinder_channel_re100/README.md) | run of 7 s, not 3.6 s | lift 10 % too low |
| [Cylinder in a channel, Re 20](cases/cylinder_channel_re20/README.md) | cut mesh made again after a tool of Tessera was mended | inside, lift narrowly |
| [Dam break against a wall](cases/dam_break_wall/README.md) | air that can be compressed, a turbulence model, a longer run | missed |
| [Drop at rest: the pressure inside](cases/droplet_pressure/README.md) | start with cut cells filled by their share (newer Tessera) | missed, as now |
| [Cold plate with fins as a porous block](cases/finned_cold_plate/README.md) | thicker paste, so that its step of temperature can be read | step of the paste missed |
| [Cooling fins: warm air rising between plates](cases/finned_heat_sink/README.md) | pressure at the open sides; heat of the whole fin, not of its flat sides only | missed |
| [A ball bobbing on water](cases/floating_sphere/README.md) | a plane of the grid at the water line; 1.5 s, not 2 s | thrown away: wrong water level |
| [Puffing helium plume](cases/helium_plume/README.md) | the whole slot, 70 mm wide, with its own reference, not a thin slice of a 20 mm slot; a mesh that follows the plume | missed, as now |
| [Waves behind an underwater wing](cases/hydrofoil_waves/README.md) | mean over one whole swing of the tank; 10 s, not 12 s | inside |
| [Thick pipe under pressure; the same with a hot inside](cases/lame_cylinder/README.md) | finer cells | cut cells missed |
| [Drop of one liquid between two others](cases/liquid_lens/README.md) | start with cut cells filled by their share (newer Tessera) | missed, as now |
| [Shock diamonds: the Mach disk of a jet](cases/mach_disk_jet/README.md) | a wall beside the nozzle, still air let in at its total pressure | broke off |
| [Height of a small gas flame](cases/methane_flame/README.md) | open sides that let hot gas leave; longer runs, larger cells | thrown away: set up wrongly |
| [Cylinder swinging in a filled vessel](cases/oscillating_cylinder/README.md) | cut mesh made again after a tool of Tessera was mended | cut cells: broke off |
| [Air through a resting bed of beads](cases/packed_bed_dp/README.md) | beads held fixed | missed |
| [Parshall flume: how farms measure water](cases/parshall_flume/README.md) | finer cells at the water line of the inlet | missed at 1.0 m3/s, as now |
| [Elastic liquid set in motion in a pipe](cases/pipe_oldroyd/README.md) | stress at the open ends | missed |
| [Shear-thinning liquid in a pipe](cases/pipe_power_law/README.md) | lower cap on the viscosity; marched in time, not steady | broke off |
| [Dye and age of the water in a laminar pipe](cases/pipe_scalar_age/README.md) | diffusion of the age switched on | cut cells missed |
| [Ideal flow round a cylinder](cases/potential_cylinder/README.md) | finer cells | missed |
| [Mach 2 round a corner of 15 degrees](cases/prandtl_meyer/README.md) | Mach number read across the even flow, not 20 mm above the wall | missed |
| [Rising bubble (benchmark of Hysing)](cases/rising_bubble/README.md) | softer setting for the surface, finer mesh there; the way the shape is measured | missed |
| [Shock wave hits a helium bubble](cases/shocked_helium_bubble/README.md) | gas ahead of the shock at rest; the rearmost point of the bubble followed, not the one on the axis | thrown away: set up wrongly; then one speed of six missed, as now |
| [Bow shock in front of a ball](cases/sphere_bow_shock/README.md) | Mach 3: finer cells, smaller time step | cut cells missed |
| [Cylinder on a spring, moved by the liquid](cases/spring_cylinder/README.md) | relaxation of the body's motion as the GUI sets it now | inside |
| [Flat plate T3A: laminar to turbulent](cases/t3a_plate/README.md) | finer cells at the front edge of the plate; one tolerance made stricter | k-kL-omega on cut cells missed, as now |
| [Decaying vortex in a turned box](cases/taylor_green_2d/README.md) | 3 passes per time step, not 1 | cut cells missed |
| [Oil film warmed by its own shear](cases/viscous_heating/README.md) | finer cells; less relaxation of the energy | missed |
| [Boiling refrigerant in a heated pipe](cases/wall_boiling/README.md) | temperatures and pressure kept inside the table of the refrigerant | cut cells: broke off |
| [Regular wave in a channel](cases/wave_channel/README.md) | start level right with cut cells (fault of Tessera mended) | inside |
| [Mach 5 on a wedge of 15 degrees](cases/wedge_mach5/README.md) | stop only when the shock stands still | three of four runs missed |
| [Pulsating pipe flow](cases/womersley_pipe/README.md) | longer pipe | cut cells missed |

## Pictures

<table>
<tr><td align="center"><a href="cases/abl_empty_fetch/README.md"><img src="cases/abl_empty_fetch/flow_capped_cut.png" width="260"><br>Wind profile over open ground</a></td><td align="center"><a href="cases/acoustic_cavity/README.md"><img src="cases/acoustic_cavity/flow_cut.png" width="260"><br>Ringing of a round air-filled can</a></td><td align="center"><a href="cases/actuator_disk/README.md"><img src="cases/actuator_disk/flow_cut.png" width="260"><br>Actuator disk in a free stream</a></td></tr>
<tr><td align="center"><a href="cases/annulus_convection/README.md"><img src="cases/annulus_convection/flow_Ra1e4_cut.png" width="260"><br>Natural convection between two horizontal cylinders</a></td><td align="center"><a href="cases/bubble_column_holdup/README.md"><img src="cases/bubble_column_holdup/flow_cut.png" width="260"><br>Even bubble flow in a column</a></td><td align="center"><a href="cases/bubble_minnaert/README.md"><img src="cases/bubble_minnaert/flow_refined_snapped.png" width="260"><br>Ringing gas bubble</a></td></tr>
<tr><td align="center"><a href="cases/capillary_rise/README.md"><img src="cases/capillary_rise/flow_cut.png" width="260"><br>Water climbing in a narrow tube</a></td><td align="center"><a href="cases/cavity_convection/README.md"><img src="cases/cavity_convection/flow_Ra1e4_cut.png" width="260"><br>Heated square cavity</a></td><td align="center"><a href="cases/cht_pipe/README.md"><img src="cases/cht_pipe/flow_cut.png" width="260"><br>Heat through a pipe wall into the flow</a></td></tr>
<tr><td align="center"><a href="cases/closed_flame/README.md"><img src="cases/closed_flame/flow_cut.png" width="260"><br>Flame ball in a closed vessel</a></td><td align="center"><a href="cases/coalescence/README.md"><img src="cases/coalescence/flow_cut.png" width="260"><br>Bubbles that merge</a></td><td align="center"><a href="cases/coax_field/README.md"><img src="cases/coax_field/flow_cut.png" width="260"><br>Electric field in a coaxial cable</a></td></tr>
<tr><td align="center"><a href="cases/comfort_index/README.md"><img src="cases/comfort_index/flow_cut.png" width="260"><br>Thermal comfort numbers</a></td><td align="center"><a href="cases/couette_annulus/README.md"><img src="cases/couette_annulus/flow_frame_cut.png" width="260"><br>Flow between two cylinders, the inner one turning</a></td><td align="center"><a href="cases/cylinder_channel_re100/README.md"><img src="cases/cylinder_channel_re100/movie_cut.gif" width="260"><br>Cylinder in a channel, Re 100: vortex street</a></td></tr>
<tr><td align="center"><a href="cases/cylinder_channel_re20/README.md"><img src="cases/cylinder_channel_re20/flow_cut.png" width="260"><br>Cylinder in a channel, Re 20</a></td><td align="center"><a href="cases/dam_break_wall/README.md"><img src="cases/dam_break_wall/flow_air_cut.png" width="260"><br>Dam break against a wall</a></td><td align="center"><a href="cases/drift_settling/README.md"><img src="cases/drift_settling/flow_cut.png" width="260"><br>Settling suspension</a></td></tr>
<tr><td align="center"><a href="cases/droplet_evaporation/README.md"><img src="cases/droplet_evaporation/flow_cut.png" width="260"><br>Water drop drying in warm air</a></td><td align="center"><a href="cases/droplet_pressure/README.md"><img src="cases/droplet_pressure/flow_cut.png" width="260"><br>Drop at rest: the pressure inside</a></td><td align="center"><a href="cases/dsmc_sphere/README.md"><img src="cases/dsmc_sphere/flow_cut.png" width="260"><br>Ball in a very thin gas</a></td></tr>
<tr><td align="center"><a href="cases/falling_film/README.md"><img src="cases/falling_film/flow_coarse_cut.png" width="260"><br>Water film running down a rod</a></td><td align="center"><a href="cases/finned_cold_plate/README.md"><img src="cases/finned_cold_plate/flow_cut.png" width="260"><br>Cold plate with fins as a porous block</a></td><td align="center"><a href="cases/finned_heat_sink/README.md"><img src="cases/finned_heat_sink/flow_gap5_cut.png" width="260"><br>Cooling fins: warm air rising between plates</a></td></tr>
<tr><td align="center"><a href="cases/floating_sphere/README.md"><img src="cases/floating_sphere/movie_cut.gif" width="260"><br>A ball bobbing on water</a></td><td align="center"><a href="cases/fluidised_bed/README.md"><img src="cases/fluidised_bed/flow_u125_cut.png" width="260"><br>Fluidised bed of glass beads</a></td><td align="center"><a href="cases/hartmann/README.md"><img src="cases/hartmann/flow_cut.png" width="260"><br>Liquid metal in a magnetic field</a></td></tr>
<tr><td align="center"><a href="cases/heated_sleeves/README.md"><img src="cases/heated_sleeves/flow_cut.png" width="260"><br>Two sleeves that touch, heated, round a water pipe</a></td><td align="center"><a href="cases/helium_plume/README.md"><img src="cases/helium_plume/movie_snapped.gif" width="260"><br>Puffing helium plume</a></td><td align="center"><a href="cases/hydrofoil_waves/README.md"><img src="cases/hydrofoil_waves/flow_cut.png" width="260"><br>Waves behind an underwater wing</a></td></tr>
<tr><td align="center"><a href="cases/joule_wire/README.md"><img src="cases/joule_wire/flow_cut.png" width="260"><br>Wire warmed by a current</a></td><td align="center"><a href="cases/lame_cylinder/README.md"><img src="cases/lame_cylinder/flow_pressureFine_cut.png" width="260"><br>Thick pipe under pressure; the same with a hot inside</a></td><td align="center"><a href="cases/liquid_lens/README.md"><img src="cases/liquid_lens/flow_aligned_cut.png" width="260"><br>Drop of one liquid between two others</a></td></tr>
<tr><td align="center"><a href="cases/mach_disk_jet/README.md"><img src="cases/mach_disk_jet/flow_npr10_cut.png" width="260"><br>Shock diamonds: the Mach disk of a jet</a></td><td align="center"><a href="cases/methane_flame/README.md"><img src="cases/methane_flame/flow_gravity_cut.png" width="260"><br>Height of a small gas flame</a></td><td align="center"><a href="cases/nurick_orifice/README.md"><img src="cases/nurick_orifice/flow_p2.5_cut.png" width="260"><br>Cavitating orifice</a></td></tr>
<tr><td align="center"><a href="cases/oscillating_cylinder/README.md"><img src="cases/oscillating_cylinder/flow_cut.png" width="260"><br>Cylinder swinging in a filled vessel</a></td><td align="center"><a href="cases/packed_bed_dp/README.md"><img src="cases/packed_bed_dp/flow_still_cut.png" width="260"><br>Air through a resting bed of beads</a></td><td align="center"><a href="cases/parshall_flume/README.md"><img src="cases/parshall_flume/flow_q1_cut.png" width="260"><br>Parshall flume: how farms measure water</a></td></tr>
<tr><td align="center"><a href="cases/pipe_brinkman/README.md"><img src="cases/pipe_brinkman/flow_cut.png" width="260"><br>Pipe filled with porous matter</a></td><td align="center"><a href="cases/pipe_heat_flux/README.md"><img src="cases/pipe_heat_flux/flow_cut.png" width="260"><br>Heat transfer in a laminar pipe, even heat flux</a></td><td align="center"><a href="cases/pipe_heat_wall_T/README.md"><img src="cases/pipe_heat_wall_T/flow_cut.png" width="260"><br>Heat transfer in a laminar pipe, wall at a fixed temperature</a></td></tr>
<tr><td align="center"><a href="cases/pipe_oldroyd/README.md"><img src="cases/pipe_oldroyd/flow_cut.png" width="260"><br>Elastic liquid set in motion in a pipe</a></td><td align="center"><a href="cases/pipe_power_law/README.md"><img src="cases/pipe_power_law/flow_cut.png" width="260"><br>Shear-thinning liquid in a pipe</a></td><td align="center"><a href="cases/pipe_scalar_age/README.md"><img src="cases/pipe_scalar_age/flow_cut.png" width="260"><br>Dye and age of the water in a laminar pipe</a></td></tr>
<tr><td align="center"><a href="cases/pipe_turbulent_models/README.md"><img src="cases/pipe_turbulent_models/flow_RNGkEpsilon_cut.png" width="260"><br>Turbulent pipe, Re 100 000: the RAS models</a></td><td align="center"><a href="cases/plate_hole/README.md"><img src="cases/plate_hole/flow_cut.png" width="260"><br>Plate with a hole under tension</a></td><td align="center"><a href="cases/potential_cylinder/README.md"><img src="cases/potential_cylinder/flow_fine_cut.png" width="260"><br>Ideal flow round a cylinder</a></td></tr>
<tr><td align="center"><a href="cases/prandtl_meyer/README.md"><img src="cases/prandtl_meyer/flow_cut.png" width="260"><br>Mach 2 round a corner of 15 degrees</a></td><td align="center"><a href="cases/radiation_cylinders/README.md"><img src="cases/radiation_cylinders/flow_cylinders_cut.png" width="260"><br>Radiation between two round walls</a></td><td align="center"><a href="cases/reactor_0d/README.md"><img src="cases/reactor_0d/flow_cut.png" width="260"><br>Self-ignition in a closed ball</a></td></tr>
<tr><td align="center"><a href="cases/rising_bubble/README.md"><img src="cases/rising_bubble/movie_soft_snapped.gif" width="260"><br>Rising bubble (benchmark of Hysing)</a></td><td align="center"><a href="cases/settling_particle/README.md"><img src="cases/settling_particle/flow_cut.png" width="260"><br>Small glass ball sinking in water</a></td><td align="center"><a href="cases/shocked_helium_bubble/README.md"><img src="cases/shocked_helium_bubble/flow_cut.png" width="260"><br>Shock wave hits a helium bubble</a></td></tr>
<tr><td align="center"><a href="cases/sloshing_cylinder/README.md"><img src="cases/sloshing_cylinder/flow_cut.png" width="260"><br>Sloshing in a round tank</a></td><td align="center"><a href="cases/sod_tube/README.md"><img src="cases/sod_tube/flow_cut.png" width="260"><br>Shock tube in a round pipe</a></td><td align="center"><a href="cases/species_tube/README.md"><img src="cases/species_tube/flow_cut.png" width="260"><br>Two gases mixing in a closed tube</a></td></tr>
<tr><td align="center"><a href="cases/sphere_bow_shock/README.md"><img src="cases/sphere_bow_shock/flow_m2_cut.png" width="260"><br>Bow shock in front of a ball</a></td><td align="center"><a href="cases/sphere_cooling/README.md"><img src="cases/sphere_cooling/flow_cut.png" width="260"><br>Hot ball cooling in air</a></td><td align="center"><a href="cases/spring_cylinder/README.md"><img src="cases/spring_cylinder/flow_cut.png" width="260"><br>Cylinder on a spring, moved by the liquid</a></td></tr>
<tr><td align="center"><a href="cases/stefan_melting/README.md"><img src="cases/stefan_melting/flow_cut.png" width="260"><br>Melting front in a block</a></td><td align="center"><a href="cases/t3a_plate/README.md"><img src="cases/t3a_plate/flow_kOmegaSSTLM_cut.png" width="260"><br>Flat plate T3A: laminar to turbulent</a></td><td align="center"><a href="cases/taylor_green_2d/README.md"><img src="cases/taylor_green_2d/flow_h10_cut.png" width="260"><br>Decaying vortex in a turned box</a></td></tr>
<tr><td align="center"><a href="cases/taylor_vortices/README.md"><img src="cases/taylor_vortices/flow_cut.png" width="260"><br>Taylor vortices: doughnuts between two cylinders</a></td><td align="center"><a href="cases/tesla_valve/README.md"><img src="cases/tesla_valve/flow_re100_cut.png" width="260"><br>Tesla's valve: a pipe without moving parts that likes one direction</a></td><td align="center"><a href="cases/tgv_re1600/README.md"><img src="cases/tgv_re1600/flow_Smagorinsky_32_cut.png" width="260"><br>Taylor-Green vortex, Re 1600</a></td></tr>
<tr><td align="center"><a href="cases/viscous_heating/README.md"><img src="cases/viscous_heating/flow_refined_cut.png" width="260"><br>Oil film warmed by its own shear</a></td><td align="center"><a href="cases/wall_boiling/README.md"><img src="cases/wall_boiling/flow_cut.png" width="260"><br>Boiling refrigerant in a heated pipe</a></td><td align="center"><a href="cases/wave_channel/README.md"><img src="cases/wave_channel/flow_cut.png" width="260"><br>Regular wave in a channel</a></td></tr>
<tr><td align="center"><a href="cases/wedge_mach5/README.md"><img src="cases/wedge_mach5/flow_ausm_cut.png" width="260"><br>Mach 5 on a wedge of 15 degrees</a></td><td align="center"><a href="cases/womersley_pipe/README.md"><img src="cases/womersley_pipe/flow_long_cut.png" width="260"><br>Pulsating pipe flow</a></td></tr>
</table>

## How to repeat

```
export TESSERA=/path/to/tessera        # a checkout with its build (build-of14)
export PHYSICS_RUNS=/path/for/the/runs  # about 1 GB while running, a few MB afterwards
python3 tools/physics.py run couette_annulus            # one case, both meshes
python3 tools/physics.py run couette_annulus wall --kind cut
python3 tools/physics.py all --jobs 4                   # every case
python3 tools/physics.py report                         # pages from the saved results
```

Needs OpenFOAM Foundation 14, Python 3 with numpy, scipy, matplotlib and vtk.

## What is where

- `cases/<case>/README.md`: the problem, both runs against the reference, figure, pictures, source
- `cases/<case>/results/*.json`: everything measured in a run; `setup/*.zip`: the case without its mesh
- `references/`: the programs and data the references come from
- [MEMORY.md](MEMORY.md): does the solver's memory grow?

## Done by hand

Everything else in these cases was done with requests of the GUI. These steps have no field or button yet:

- the case files of electrostaticFoam, written in the file editor (stand-alone solvers have no form) (coax_field)
- the case files of dsmcFoam, written in the file editor (stand-alone solvers have no form) (dsmc_sphere)
- the case files of mhdFoam, written in the file editor (stand-alone solvers have no form) (hartmann)

## Licence

GPL-3.0, as Tessera: see [LICENSE](LICENSE). Measured and published numbers used as references belong to their sources, which the page of each case names.
