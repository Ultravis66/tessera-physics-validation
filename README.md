# Physics validation of Tessera

Small flow and heat problems with a known answer, each meshed twice with [Tessera](https://github.com/Ultravis66/tessera): once with snapped cells, once with cut cells. Mesh, set-up and run go through the requests of Tessera's own GUI, and OpenFOAM Foundation 14 solves them. The tolerances in [cases.json](cases.json) were fixed before the first run. A miss stays in the table and the page of the case says why. "Narrowly" means that a number used up nine tenths of its tolerance or more.

The page of each case names the commit of Tessera it was run with: a development version, newer than the published one.

**50 runs of 16 cases: 41 passed, 9 missed the tolerance.**

## Results

The error shown is the one closest to (or furthest over) its tolerance; every compared number is on the page of the case. Two values: snapped / cut cells.

| Physics | Case | Cells | Error snapped | Error cut cells | Memory | Status |
| --- | --- | --- | --- | --- | --- | --- |
| surface tension with a contact angle | [Water climbing in a narrow tube](cases/capillary_rise/README.md) | 1584 / 2133 | -8.04 % (mean_height) | -9.09 % (mean_height) | steady / steady | **miss** / **miss** |
| conjugate heat transfer | [Heat through a pipe wall into the flow](cases/cht_pipe/README.md) | 192632 / 208502 | -0.50 % (dT_outer_minus_bulk) | +0.07 % (heat_balance) | steady / steady | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), wall | 3664 / 3752 | +0.0037 m/s (u_theta_rms) | +0.0039 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), frame | 3664 / 3752 | +0.0036 m/s (u_theta_rms) | +0.0039 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), sliding | 6560 / 19678 | +0.0036 m/s (u_theta_rms) | +0.0042 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, unsteady | [Cylinder in a channel, Re 100: vortex street](cases/cylinder_channel_re100/README.md) | 29634 / 29789 | -3.70 % (Cl_max) | -2.17 % (Cl_max) | steady / steady | pass / pass |
| laminar, steady | [Cylinder in a channel, Re 20](cases/cylinder_channel_re20/README.md) | 38422 / 37889 | -0.73 % (dp_front_rear) | +18.15 % (Cl) | steady / steady | pass / pass, narrowly |
| surface tension | [Drop at rest: the pressure inside](cases/droplet_pressure/README.md) | 54872 / 68828 | -16.09 % (dp) | +0.61 m/s (spurious_speed) | steady / steady | **miss** / **miss** |
| supersonic free jet with shocks | [Shock diamonds: the Mach disk of a jet](cases/mach_disk_jet/README.md), npr10 | 27196 / 27597 | +2.07 % (x_disk_over_D) | +2.33 % (x_disk_over_D) | steady / steady | pass / pass |
| supersonic free jet with shocks | [Shock diamonds: the Mach disk of a jet](cases/mach_disk_jet/README.md), npr6 | 27196 / 27597 | -3.49 % (x_disk_over_D) | -2.83 % (x_disk_over_D) | steady / steady | pass / pass |
| moving mesh, prescribed motion | [Cylinder swinging in a filled vessel](cases/oscillating_cylinder/README.md) | 14852 / 15041 | +1.31 % (damping) | -0.32 % (added_mass_coefficient) | steady / steady | pass / pass |
| forced convection | [Heat transfer in a laminar pipe, wall at a fixed temperature](cases/pipe_heat_wall_T/README.md) | 17964 / 20496 | +1.86 % (Nu_developed) | +1.83 % (Nu_developed) | steady / steady | pass, narrowly / pass, narrowly |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), kOmegaSST | 19980 / 24012 | -1.84 % (friction_factor) | -0.99 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), kEpsilon | 19980 / 24012 | -0.00 % (friction_factor) | -0.29 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), realizableKE | 19980 / 24012 | -4.17 % (friction_factor) | -4.63 % (friction_factor) | steady / steady | pass / pass, narrowly |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), RNGkEpsilon | 19980 / 24012 | -3.50 % (friction_factor) | -3.78 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), SpalartAllmaras | 19980 / 24012 | +6.18 % (friction_factor) | +6.09 % (friction_factor) | steady / steady | **miss** / **miss** |
| supersonic expansion | [Mach 2 round a corner of 15 degrees](cases/prandtl_meyer/README.md) | 23221 / 23412 | -0.03 % (M2) | -0.05 % (M2) | steady / steady | pass / pass |
| two fluids: surface tension and buoyancy | [Rising bubble (benchmark of Hysing)](cases/rising_bubble/README.md) | 50244 / 51678 | -1.68 % (y_c(3 s)) | -1.74 % (y_c(3 s)) | steady / steady | **miss** / **miss** |
| two fluids with a free surface: gravity waves | [Sloshing in a round tank](cases/sloshing_cylinder/README.md) | 44384 / 53178 | -0.08 % (period) | +1.9e-06  (volume_change) | steady / steady | pass / pass |
| body moved by the flow (rigid body motion) | [Cylinder on a spring, moved by the liquid](cases/spring_cylinder/README.md) | 14852 / 15041 | +1.15 % (log_decrement) | +0.47 % (log_decrement) | steady / steady | pass / pass |
| laminar-turbulent transition (k-omega SST LM, k-kL-omega) | [Flat plate T3A: laminar to turbulent](cases/t3a_plate/README.md), kOmegaSSTLM | 23840 / 21445 | +15.00 % (x_onset) | -4.07 % (Cf(1.095 m)) | steady / steady | pass / pass |
| laminar-turbulent transition (k-omega SST LM, k-kL-omega) | [Flat plate T3A: laminar to turbulent](cases/t3a_plate/README.md), kkLOmega | 23840 / 21445 | +4.32 % (Cf(1.095 m)) | -30.00 % (x_onset) | steady / steady | pass / **miss** |
| supersonic/hypersonic, oblique shock | [Mach 5 on a wedge of 15 degrees](cases/wedge_mach5/README.md), central | 20653 / 21224 | -0.19 % (M2) | -0.46 % (M2) | steady / steady | pass / pass |
| supersonic/hypersonic, oblique shock | [Mach 5 on a wedge of 15 degrees](cases/wedge_mach5/README.md), ausm | 20653 / 21224 | -0.22 % (M2) | -0.51 % (M2) | steady / steady | pass / pass |

## Pictures

<table>
<tr><td align="center"><a href="cases/capillary_rise/README.md"><img src="cases/capillary_rise/flow_cut.png" width="260"><br>Water climbing in a narrow tube</a></td><td align="center"><a href="cases/cht_pipe/README.md"><img src="cases/cht_pipe/flow_cut.png" width="260"><br>Heat through a pipe wall into the flow</a></td><td align="center"><a href="cases/couette_annulus/README.md"><img src="cases/couette_annulus/flow_frame_cut.png" width="260"><br>Flow between two cylinders, the inner one turning</a></td></tr>
<tr><td align="center"><a href="cases/cylinder_channel_re100/README.md"><img src="cases/cylinder_channel_re100/flow_cut.png" width="260"><br>Cylinder in a channel, Re 100: vortex street</a></td><td align="center"><a href="cases/cylinder_channel_re20/README.md"><img src="cases/cylinder_channel_re20/flow_cut.png" width="260"><br>Cylinder in a channel, Re 20</a></td><td align="center"><a href="cases/droplet_pressure/README.md"><img src="cases/droplet_pressure/flow_cut.png" width="260"><br>Drop at rest: the pressure inside</a></td></tr>
<tr><td align="center"><a href="cases/fluidised_bed/README.md"><img src="cases/fluidised_bed/flow_u125_snapped.png" width="260"><br>Fluidised bed of glass beads</a></td><td align="center"><a href="cases/mach_disk_jet/README.md"><img src="cases/mach_disk_jet/flow_npr10_cut.png" width="260"><br>Shock diamonds: the Mach disk of a jet</a></td><td align="center"><a href="cases/oscillating_cylinder/README.md"><img src="cases/oscillating_cylinder/flow_cut.png" width="260"><br>Cylinder swinging in a filled vessel</a></td></tr>
<tr><td align="center"><a href="cases/pipe_heat_wall_T/README.md"><img src="cases/pipe_heat_wall_T/flow_cut.png" width="260"><br>Heat transfer in a laminar pipe, wall at a fixed temperature</a></td><td align="center"><a href="cases/pipe_turbulent_models/README.md"><img src="cases/pipe_turbulent_models/flow_RNGkEpsilon_cut.png" width="260"><br>Turbulent pipe, Re 100 000: the RAS models</a></td><td align="center"><a href="cases/prandtl_meyer/README.md"><img src="cases/prandtl_meyer/flow_cut.png" width="260"><br>Mach 2 round a corner of 15 degrees</a></td></tr>
<tr><td align="center"><a href="cases/rising_bubble/README.md"><img src="cases/rising_bubble/flow_cut.png" width="260"><br>Rising bubble (benchmark of Hysing)</a></td><td align="center"><a href="cases/sloshing_cylinder/README.md"><img src="cases/sloshing_cylinder/flow_cut.png" width="260"><br>Sloshing in a round tank</a></td><td align="center"><a href="cases/spring_cylinder/README.md"><img src="cases/spring_cylinder/flow_cut.png" width="260"><br>Cylinder on a spring, moved by the liquid</a></td></tr>
<tr><td align="center"><a href="cases/t3a_plate/README.md"><img src="cases/t3a_plate/flow_kOmegaSSTLM_cut.png" width="260"><br>Flat plate T3A: laminar to turbulent</a></td><td align="center"><a href="cases/tesla_valve/README.md"><img src="cases/tesla_valve/flow_re100_cut.png" width="260"><br>Tesla's valve: a pipe without moving parts that likes one direction</a></td><td align="center"><a href="cases/wedge_mach5/README.md"><img src="cases/wedge_mach5/flow_ausm_cut.png" width="260"><br>Mach 5 on a wedge of 15 degrees</a></td></tr>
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

## Planned, not run yet

Heat transfer in a laminar pipe, even heat flux (forced convection, given heat flux), Pulsating pipe flow (laminar, unsteady, time-varying boundary), Decaying vortex in a turned box (laminar, unsteady), Taylor-Green vortex, Re 1600 (LES (WALE, Smagorinsky, k equation), Natural convection between two horizontal cylinders (buoyancy), Heated square cavity, Ra 1e5 (buoyancy), Hot ball cooling in air (heat conduction in a solid, unsteady), Shock tube in a round pipe (compressible, unsteady), Ringing of a round air-filled can (acoustics), A dye and the age of the water in a laminar pipe (passive scalar, residence time), Shear-thinning liquid in a pipe (non-Newtonian), Elastic liquid set in motion in a pipe (viscoelastic (Maxwell with solvent = Oldroyd-B)), Flow through a pipe filled with porous matter (porous medium (Darcy with wall friction)), Actuator disk in a free stream (momentum source), Melting front in a block (melting and solidification), Radiation between two round walls (radiation (discrete ordinates), Oil film warmed by its own shear (viscous heating), Wire warmed by a current (electric conduction with heating), Plate with a hole under tension (elastic stress), Thick pipe under pressure; the same with a hot inside (elastic stress, thermal stress), Ideal flow round a cylinder (potential flow), Wind profile over open ground (atmospheric boundary layer), Two gases mixing in a closed tube (species diffusion), Small glass ball sinking in water (Lagrangian particles), Cavitating orifice (cavitation), Regular wave in a channel (water waves), Ringing gas bubble (compressible two-phase), Drop of one liquid between two others (three fluids), Settling suspension (drift flux), Even bubble flow in a column (gas-liquid Euler-Euler), Air through a resting bed of beads (gas-solid Euler-Euler, packed bed), Drops merging (population balance), Boiling refrigerant in a heated pipe (DEBORA 1) (wall boiling), Water film running down a rod (liquid film), Self-ignition in a closed ball (chemistry), Flame ball in a closed vessel (premixed combustion), Water drop drying in warm air (evaporating particles (spray physics)), Ball in a very thin gas (molecular gas (DSMC)), Electric field in a coaxial cable (electrostatics), Liquid metal in a magnetic field (magnetohydrodynamics), Thermal comfort numbers (function object comfort (ISO 7730)).
