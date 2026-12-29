# Memory check

During every run the resident memory of all solver processes is recorded together with the step number. The slope is a straight line through the second half of the run. LEAK? means: more than 1 MB per 100 steps, more than 5 % growth over that part, and still growing in its last quarter. Runs under 200 steps get no verdict.

## Per solver module

| Module | Runs with a verdict | Longest run (steps) | Largest slope (MB per 100 steps) | in | Verdict |
| --- | --- | --- | --- | --- | --- |
| densityFluid | 2 | 3394 | -0.042 | wedge_mach5 ausm snapped | steady |
| fluid | 4 | 1722 | +0.595 | pipe_heat_wall_T main cut | steady |
| incompressibleFluid | 30 | 13989 | +0.792 | pipe_turbulent_models RNGkEpsilon cut | steady |
| incompressibleVoF | 4 | 1162 | +0.274 | droplet_pressure main snapped | steady |
| shockFluid | 4 | 5398 | +0.023 | wedge_mach5 central cut | steady |
| solidDisplacement | 4 | 13060 | +0 | lame_cylinder pressure snapped | steady |

## Every run

| Module | Case | Mesh | Steps | Start MB | End MB | Slope (MB per 100 steps) | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| densityFluid | wedge_mach5 ausm | snapped | 3394 | 332.3 | 329.7 | -0.042 | steady |
| densityFluid | wedge_mach5 ausm | cut | 3183 | 333.7 | 331.5 | -0.061 | steady |
| fluid | pipe_heat_flux | snapped | 1551 | 334.5 | 331.8 | -0.39 | steady |
| fluid | pipe_heat_flux | cut | 1722 | 344.5 | 345.1 | 0.36 | steady |
| fluid | pipe_heat_wall_T | snapped | 1175 | 334.3 | 337.1 | 0.26 | steady |
| fluid | pipe_heat_wall_T | cut | 1220 | 340.7 | 347.2 | 0.59 | steady |
| incompressibleFluid | couette_annulus frame | snapped | 4000 | 137.3 | 137.3 | 0.004 | steady |
| incompressibleFluid | couette_annulus frame | cut | 1139 | 137.6 | 137.5 | 0.018 | steady |
| incompressibleFluid | couette_annulus sliding | snapped | 1199 | 627.5 | 628.9 | 0.54 | steady |
| incompressibleFluid | couette_annulus sliding | cut | 1195 | 659.4 | 656.4 | -0.29 | steady |
| incompressibleFluid | couette_annulus wall | snapped | 1663 | 137.2 | 137.3 | -0.031 | steady |
| incompressibleFluid | couette_annulus wall | cut | 1207 | 136.8 | 136.6 | 0.015 | steady |
| incompressibleFluid | cylinder_channel_re100 | snapped | 13989 | 626.7 | 621.9 | 0.002 | steady |
| incompressibleFluid | cylinder_channel_re100 | cut | 13985 | 626.6 | 622.4 | -0.003 | steady |
| incompressibleFluid | cylinder_channel_re20 | snapped | 1198 | 651.2 | 648.8 | 0.046 | steady |
| incompressibleFluid | cylinder_channel_re20 | cut | 1206 | 652.3 | 648.5 | 0.17 | steady |
| incompressibleFluid | oscillating_cylinder | snapped | 1598 | 336.4 | 334.3 | -0.037 | steady |
| incompressibleFluid | oscillating_cylinder | cut | 1585 | 641.4 | 636.4 | -0.17 | steady |
| incompressibleFluid | pipe_turbulent_models RNGkEpsilon | snapped | 998 | 640.7 | 638.3 | -0.062 | steady |
| incompressibleFluid | pipe_turbulent_models RNGkEpsilon | cut | 1026 | 646.7 | 653.2 | 0.79 | steady |
| incompressibleFluid | pipe_turbulent_models SpalartAllmaras | snapped | 903 | 646.6 | 625.6 | -1.7 | steady |
| incompressibleFluid | pipe_turbulent_models SpalartAllmaras | cut | 937 | 645.7 | 645.4 | -0.3 | steady |
| incompressibleFluid | pipe_turbulent_models kEpsilon | snapped | 1012 | 643 | 639.8 | 0.3 | steady |
| incompressibleFluid | pipe_turbulent_models kEpsilon | cut | 965 | 648.8 | 653.2 | 0.75 | steady |
| incompressibleFluid | pipe_turbulent_models kOmegaSST | snapped | 909 | 637.8 | 638.4 | -0.099 | steady |
| incompressibleFluid | pipe_turbulent_models kOmegaSST | cut | 872 | 644.6 | 642.9 | -0.25 | steady |
| incompressibleFluid | pipe_turbulent_models realizableKE | snapped | 1147 | 640.5 | 637.4 | -1.1 | steady |
| incompressibleFluid | pipe_turbulent_models realizableKE | cut | 1124 | 651.6 | 644.8 | 0.55 | steady |
| incompressibleFluid | spring_cylinder | snapped | 1599 | 627 | 624 | -0.093 | steady |
| incompressibleFluid | spring_cylinder | cut | 1594 | 630 | 625.8 | -0.2 | steady |
| incompressibleFluid | t3a_plate kOmegaSSTLM | snapped | 2992 | 331.8 | 326 | -0.23 | steady |
| incompressibleFluid | t3a_plate kOmegaSSTLM | cut | 2998 | 325.1 | 326 | -0.029 | steady |
| incompressibleFluid | t3a_plate kkLOmega | snapped | 2991 | 333.8 | 331.2 | 0.033 | steady |
| incompressibleFluid | t3a_plate kkLOmega | cut | 2966 | 332.9 | 327.9 | -0.16 | steady |
| incompressibleFluid | womersley_pipe | snapped | 1197 | 328.6 | 328.8 | -0.017 | steady |
| incompressibleFluid | womersley_pipe | cut | 1196 | 333.4 | 332.5 | -0.093 | steady |
| incompressibleVoF | droplet_pressure | snapped | 1000 | 722.5 | 717.5 | 0.27 | steady |
| incompressibleVoF | droplet_pressure | cut | 1000 | 742 | 704 | -1.2 | steady |
| incompressibleVoF | sloshing_cylinder | snapped | 586 | 700.4 | 703.2 | -0.17 | steady |
| incompressibleVoF | sloshing_cylinder | cut | 1162 | 715.5 | 710.2 | -0.36 | steady |
| shockFluid | prandtl_meyer | snapped | 5398 | 332.9 | 333.2 | -0.03 | steady |
| shockFluid | prandtl_meyer | cut | 3139 | 333.9 | 334 | 0.009 | steady |
| shockFluid | wedge_mach5 central | snapped | 4150 | 330.7 | 330.1 | -0.032 | steady |
| shockFluid | wedge_mach5 central | cut | 2787 | 330.3 | 329.2 | 0.023 | steady |
| solid | joule_wire | snapped | - | - | - | - | too short |
| solid | joule_wire | cut | - | - | - | - | too short |
| solid | sphere_cooling | snapped | 569 | 138.8 | 138.8 | - | too short |
| solid | sphere_cooling | cut | 510 | 140.2 | 140.2 | - | too short |
| solidDisplacement | lame_cylinder pressure | snapped | 13060 | 130.5 | 130.5 | 0 | steady |
| solidDisplacement | lame_cylinder pressure | cut | 12322 | 130.8 | 130.8 | -0 | steady |
| solidDisplacement | lame_cylinder thermal | snapped | 2344 | 138 | 138 | -0 | steady |
| solidDisplacement | lame_cylinder thermal | cut | 1972 | 138 | 138 | -0 | steady |
| solidDisplacement | plate_hole | snapped | 1951 | 136.8 | 136.4 | - | too short |
| solidDisplacement | plate_hole | cut | 2496 | 137.7 | 137.7 | - | too short |
