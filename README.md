# Physics validation of Tessera

Small flow and heat problems with a known answer, each meshed twice with [Tessera](https://github.com/Ultravis66/tessera): once with snapped cells, once with cut cells. Mesh, set-up and run go through the requests of Tessera's own GUI, and OpenFOAM Foundation 14 solves them. The tolerances in [cases.json](cases.json) were fixed before the first run. A miss stays in the table and the page of the case says why.

**54 runs of 18 cases: 46 passed, 8 missed the tolerance.**

## Results

The error shown is the one closest to (or furthest over) its tolerance; every compared number is on the page of the case. Two values: snapped / cut cells.

| Physics | Case | Cells | Error snapped | Error cut cells | Memory | Status |
| --- | --- | --- | --- | --- | --- | --- |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), wall | 3664 / 3752 | +0.0037 m/s (u_theta_rms) | +0.0039 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), frame | 3664 / 3752 | +0.0036 m/s (u_theta_rms) | +0.0039 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), sliding | 6560 / 19678 | +0.0036 m/s (u_theta_rms) | +0.0042 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, unsteady | [Cylinder in a channel, Re 100: vortex street](cases/cylinder_channel_re100/README.md) | 29634 / 29789 | -3.70 % (Cl_max) | -2.17 % (Cl_max) | steady / steady | pass / pass |
| laminar, steady | [Cylinder in a channel, Re 20](cases/cylinder_channel_re20/README.md) | 38422 / 37889 | -0.73 % (dp_front_rear) | +18.15 % (Cl) | steady / steady | pass / pass |
| surface tension | [Drop at rest: the pressure inside](cases/droplet_pressure/README.md) | 54872 / 68828 | -16.05 % (dp) | +0.66 m/s (spurious_speed) | steady / steady | **miss** / **miss** |
| electric conduction with heating | [Wire warmed by a current](cases/joule_wire/README.md) | 12864 / 17076 | +0.46 % (current) | -1.29 % (current) | too short / too short | pass / **miss** |
| elastic stress, thermal stress | [Thick pipe under pressure; the same with a hot inside](cases/lame_cylinder/README.md), pressure | 878 / 947 | -0.03 % (sigma_theta_inner) | -3.75 % (sigma_theta_inner) | steady / steady | pass / **miss** |
| elastic stress, thermal stress | [Thick pipe under pressure; the same with a hot inside](cases/lame_cylinder/README.md), thermal | 878 / 947 | +0.78 % (sigma_theta_inner_thermal) | +5.06 % (sigma_theta_inner_thermal) | steady / steady | pass / **miss** |
| moving mesh, prescribed motion | [Cylinder swinging in a filled vessel](cases/oscillating_cylinder/README.md) | 14852 / 15041 | +1.31 % (damping) | -0.32 % (added_mass_coefficient) | steady / steady | pass / pass |
| forced convection, given heat flux | [Heat transfer in a laminar pipe, even heat flux](cases/pipe_heat_flux/README.md) | 14364 / 16589 | +0.68 % (Nu_developed) | -0.20 % (dT_bulk) | steady / steady | pass / pass |
| forced convection | [Heat transfer in a laminar pipe, wall at a fixed temperature](cases/pipe_heat_wall_T/README.md) | 17964 / 20496 | +1.86 % (Nu_developed) | +1.83 % (Nu_developed) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), kOmegaSST | 19980 / 24012 | -1.84 % (friction_factor) | -0.99 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), kEpsilon | 19980 / 24012 | -0.00 % (friction_factor) | -0.29 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), realizableKE | 19980 / 24012 | -4.17 % (friction_factor) | -4.63 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), RNGkEpsilon | 19980 / 24012 | -3.50 % (friction_factor) | -3.78 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), SpalartAllmaras | 19980 / 24012 | +6.18 % (friction_factor) | +6.09 % (friction_factor) | steady / steady | **miss** / **miss** |
| elastic stress | [Plate with a hole under tension](cases/plate_hole/README.md) | 5514 / 6246 | +1.01 % (sigma_xx_max/load) | +1.25 % (sigma_xx_max/load) | too short / too short | pass / pass |
| supersonic expansion | [Mach 2 round a corner of 15 degrees](cases/prandtl_meyer/README.md) | 23221 / 23412 | -0.03 % (M2) | -0.05 % (M2) | steady / steady | pass / pass |
| two fluids with a free surface: gravity waves | [Sloshing in a round tank](cases/sloshing_cylinder/README.md) | 44384 / 53178 | -0.08 % (period) | +1.9e-06  (volume_change) | steady / steady | pass / pass |
| heat conduction in a solid, unsteady | [Hot ball cooling in air](cases/sphere_cooling/README.md) | 3280 / 4527 | -0.0011  (theta_centre(Fo 1)) | -0.00042  (theta_centre(Fo 1)) | too short / too short | pass / pass |
| body moved by the flow (rigid body motion) | [Cylinder on a spring, moved by the liquid](cases/spring_cylinder/README.md) | 14852 / 15041 | +1.15 % (log_decrement) | +0.47 % (log_decrement) | steady / steady | pass / pass |
| laminar-turbulent transition (k-omega SST LM, k-kL-omega) | [Flat plate T3A: laminar to turbulent](cases/t3a_plate/README.md), kOmegaSSTLM | 23840 / 21445 | +15.00 % (x_onset) | -4.07 % (Cf(1.095 m)) | steady / steady | pass / pass |
| laminar-turbulent transition (k-omega SST LM, k-kL-omega) | [Flat plate T3A: laminar to turbulent](cases/t3a_plate/README.md), kkLOmega | 23840 / 21445 | +4.32 % (Cf(1.095 m)) | -30.00 % (x_onset) | steady / steady | pass / pass |
| supersonic/hypersonic, oblique shock | [Mach 5 on a wedge of 15 degrees](cases/wedge_mach5/README.md), central | 20653 / 21224 | -0.19 % (M2) | -0.46 % (M2) | steady / steady | pass / pass |
| supersonic/hypersonic, oblique shock | [Mach 5 on a wedge of 15 degrees](cases/wedge_mach5/README.md), ausm | 20653 / 21224 | -0.22 % (M2) | -0.51 % (M2) | steady / steady | pass / pass |
| laminar, unsteady, time-varying boundary | [Pulsating pipe flow](cases/womersley_pipe/README.md) | 17472 / 20193 | -1.92 % (u_centre_amplitude) | -4.60 % (u_centre_amplitude) | steady / steady | pass / **miss** |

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

- one cell thick mesh from the slab: tools/solver/flatten.py (flat), no button in the GUI (oscillating_cylinder, t3a_plate)
- one cell thick mesh from the slab: tools/solver/flatten.py (round), no button in the GUI (pipe_turbulent_models)

## Planned, not run yet

Heat through a pipe wall into laminar flow (conjugate heat transfer), Rising bubble, benchmark case 1 (two fluids), Water climbing in a narrow tube (surface tension with a contact angle), Taylor-Green vortex, Re 1600 (LES (WALE, Smagorinsky, k equation), Natural convection between two horizontal cylinders (buoyancy), Heated square cavity, Ra 1e5 (buoyancy), A dye and the age of the water in a laminar pipe (passive scalar, residence time), Shear-thinning liquid in a pipe (non-Newtonian), Elastic liquid set in motion in a pipe (viscoelastic (Maxwell with solvent = Oldroyd-B)), Flow through a pipe filled with porous matter (porous medium (Darcy with wall friction)), Actuator disk in a free stream (momentum source), Melting front in a block (melting and solidification), Radiation between two round walls (radiation (discrete ordinates), Oil film warmed by its own shear (viscous heating), Wind profile over open ground (atmospheric boundary layer), Two gases mixing in a closed tube (species diffusion), Cavitating orifice (cavitation), Regular wave in a channel (water waves), Ringing gas bubble (compressible two-phase), Drop of one liquid between two others (three fluids), Settling suspension (drift flux), Even bubble flow in a column (gas-liquid Euler-Euler), Air through a resting bed of beads (gas-solid Euler-Euler, packed bed), Drops merging (population balance), Boiling refrigerant in a heated pipe (DEBORA 1) (wall boiling), Self-ignition in a closed ball (chemistry), Flame ball in a closed vessel (premixed combustion), Water drop drying in warm air (evaporating particles (spray physics)), Ball in a very thin gas (molecular gas (DSMC)), Electric field in a coaxial cable (electrostatics), Liquid metal in a magnetic field (magnetohydrodynamics), Thermal comfort numbers (function object comfort (ISO 7730)).
