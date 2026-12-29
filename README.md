# Physics validation of Tessera

Small flow and heat problems with a known answer, each meshed twice with [Tessera](https://github.com/Ultravis66/tessera): once with snapped cells, once with cut cells. Mesh, set-up and run go through the requests of Tessera's own GUI, and OpenFOAM Foundation 14 solves them. The tolerances in [cases.json](cases.json) were fixed before the first run. A miss stays in the table and the page of the case says why.

**40 runs of 14 cases: 24 passed, 9 missed the tolerance, 7 did not run through.**

## Results

The error shown is the one closest to (or furthest over) its tolerance; every compared number is on the page of the case. Two values: snapped / cut cells.

| Physics | Case | Cells | Error snapped | Error cut cells | Memory | Status |
| --- | --- | --- | --- | --- | --- | --- |
| surface tension with a contact angle | [Water climbing in a narrow tube](cases/capillary_rise/README.md) | - / 8522 | - | - | - / too short | - / **failed** |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), wall | 3664 / 3763 | +0.0037 m/s (u_theta_rms) | +0.0043 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), frame | 3664 / 3763 | +0.0036 m/s (u_theta_rms) | +0.0043 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, rotating wall; the same again with MRF and with a sliding mesh | [Flow between two cylinders, the inner one turning](cases/couette_annulus/README.md), sliding | 6560 / 19678 | +0.0036 m/s (u_theta_rms) | +0.0042 m/s (u_theta_rms) | steady / steady | pass / pass |
| laminar, unsteady | [Cylinder in a channel, Re 100: vortex street](cases/cylinder_channel_re100/README.md) | 29398 / 29326 | - | +291531.37 % (strouhal) | steady / steady | **failed** / **failed** |
| laminar, steady | [Cylinder in a channel, Re 20](cases/cylinder_channel_re20/README.md) | 36868 / 36184 | -0.76 % (dp_front_rear) | +14.05 % (Cl) | steady / steady | pass / pass |
| surface tension | [Drop at rest: the pressure inside](cases/droplet_pressure/README.md) | 54872 / 68828 | -15.81 % (dp) | +0.56 m/s (spurious_speed) | too short / too short | **failed** / **miss** |
| moving mesh, prescribed motion | [Cylinder swinging in a filled vessel](cases/oscillating_cylinder/README.md) | 14852 / 15068 | -100.00 % (added_mass_coefficient) | +25849.61 % (added_mass_coefficient) | too short / steady | **failed** / **miss** |
| forced convection | [Heat transfer in a laminar pipe, wall at a fixed temperature](cases/pipe_heat_wall_T/README.md) | 17964 / 21110 | +1.86 % (Nu_developed) | +1.83 % (Nu_developed) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), kOmegaSST | 19980 / 24012 | -1.84 % (friction_factor) | -0.99 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), kEpsilon | 19980 / 24012 | -0.00 % (friction_factor) | -0.29 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), realizableKE | 19980 / 24012 | -4.17 % (friction_factor) | -4.63 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), RNGkEpsilon | 19980 / 24012 | -3.50 % (friction_factor) | -3.78 % (friction_factor) | steady / steady | pass / pass |
| RAS turbulence (k-omega SST, k-epsilon, realizable, RNG, Spalart-Allmaras) | [Turbulent pipe, Re 100 000: the RAS models](cases/pipe_turbulent_models/README.md), SpalartAllmaras | 19980 / 24012 | +6.18 % (friction_factor) | +6.09 % (friction_factor) | steady / steady | **miss** / **miss** |
| supersonic expansion | [Mach 2 round a corner of 15 degrees](cases/prandtl_meyer/README.md) | 23221 / 23412 | -0.03 % (M2) | -0.05 % (M2) | steady / steady | pass / pass |
| two fluids: surface tension and buoyancy | [Rising bubble (benchmark of Hysing)](cases/rising_bubble/README.md) | 12324 / 13038 | -4.75 % (y_c(3 s)) | -5.13 % (y_c(3 s)) | steady / steady | **miss** / **miss** |
| two fluids with a free surface: gravity waves | [Sloshing in a round tank](cases/sloshing_cylinder/README.md) | 44384 / 53178 | -0.08 % (period) | +1.9e-06  (volume_change) | steady / steady | pass / pass |
| body moved by the flow (rigid body motion) | [Cylinder on a spring, moved by the liquid](cases/spring_cylinder/README.md) | 14852 / 15068 | - | +2084.85 % (f_damped) | too short / too short | **failed** / **failed** |
| laminar-turbulent transition (k-omega SST LM, k-kL-omega) | [Flat plate T3A: laminar to turbulent](cases/t3a_plate/README.md), kOmegaSSTLM | - / 19364 | - | -4.32 % (Cf(1.095 m)) | - / steady | - / pass |
| supersonic/hypersonic, oblique shock | [Mach 5 on a wedge of 15 degrees](cases/wedge_mach5/README.md), central | 20653 / 21249 | -17.17 % (shock_angle) | -0.46 % (M2) | steady / steady | **miss** / pass |
| supersonic/hypersonic, oblique shock | [Mach 5 on a wedge of 15 degrees](cases/wedge_mach5/README.md), ausm | 20653 / 21249 | -11.17 % (shock_angle) | -12.49 % (shock_angle) | steady / steady | **miss** / **miss** |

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
