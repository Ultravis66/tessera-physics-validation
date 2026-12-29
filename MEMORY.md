# Memory check

During every run the resident memory of all solver processes is recorded together with the step number. The slope is a straight line through the second half of the run. LEAK? means: more than 1 MB per 100 steps, more than 5 % growth over that part, and still growing in its last quarter. Runs under 200 steps get no verdict.

## Per solver module

| Module | Runs with a verdict | Longest run (steps) | Largest slope (MB per 100 steps) | in | Verdict |
| --- | --- | --- | --- | --- | --- |
| densityFluid | 2 | 2003 | +0.008 | wedge_mach5 ausm cut | steady |
| fluid | 2 | 1236 | +0.235 | pipe_heat_wall_T main snapped | steady |
| incompressibleFluid | 20 | 3762 | +0.792 | pipe_turbulent_models RNGkEpsilon cut | steady |
| incompressibleVoF | 2 | 659 | -0.486 | rising_bubble main snapped | steady |
| shockFluid | 4 | 2981 | +0.034 | prandtl_meyer main cut | steady |

## Every run

| Module | Case | Mesh | Steps | Start MB | End MB | Slope (MB per 100 steps) | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| densityFluid | wedge_mach5 ausm | snapped | 2003 | 306.5 | 307.1 | -0.016 | steady |
| densityFluid | wedge_mach5 ausm | cut | 1856 | 307.9 | 307.6 | 0.008 | steady |
| fluid | pipe_heat_wall_T | snapped | 1179 | 334.6 | 331.2 | 0.23 | steady |
| fluid | pipe_heat_wall_T | cut | 1236 | 350.3 | 340.2 | -0.13 | steady |
| incompressibleFluid | couette_annulus frame | snapped | 1153 | 135.9 | 135.7 | -0.045 | steady |
| incompressibleFluid | couette_annulus frame | cut | 1761 | 136.5 | 136.8 | 0.018 | steady |
| incompressibleFluid | couette_annulus sliding | snapped | 1195 | 625.1 | 628.2 | 0.084 | steady |
| incompressibleFluid | couette_annulus sliding | cut | 1197 | 651.9 | 650.2 | -0.27 | steady |
| incompressibleFluid | couette_annulus wall | snapped | 1185 | 136.1 | 136.3 | 0.009 | steady |
| incompressibleFluid | couette_annulus wall | cut | 1831 | 135.8 | 136.1 | 0.043 | steady |
| incompressibleFluid | cylinder_channel_re100 | snapped | 3762 | 632.7 | 619.7 | -0.4 | steady |
| incompressibleFluid | cylinder_channel_re100 | cut | 2592 | 631.2 | 622 | -0.39 | steady |
| incompressibleFluid | cylinder_channel_re20 | snapped | 945 | 639.7 | 637.7 | 0.055 | steady |
| incompressibleFluid | cylinder_channel_re20 | cut | 918 | 641.3 | 635.9 | -0.47 | steady |
| incompressibleFluid | oscillating_cylinder | snapped | - | - | - | - | too short |
| incompressibleFluid | oscillating_cylinder | cut | - | - | - | - | too short |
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
| incompressibleFluid | spring_cylinder | cut | 26 | - | 313.7 | - | too short |
| incompressibleVoF | droplet_pressure | cut | 154 | - | 744 | - | too short |
| incompressibleVoF | rising_bubble | snapped | 659 | 631.5 | 630.3 | -0.49 | steady |
| incompressibleVoF | rising_bubble | cut | 657 | 632.7 | 630.3 | -0.75 | steady |
| shockFluid | prandtl_meyer | snapped | 2981 | 304.8 | 304.6 | 0.007 | steady |
| shockFluid | prandtl_meyer | cut | 2072 | 308.1 | 308.5 | 0.034 | steady |
| shockFluid | wedge_mach5 central | snapped | 1385 | 328 | 327.7 | -0.029 | steady |
| shockFluid | wedge_mach5 central | cut | 2077 | 328.5 | 327 | -0.035 | steady |
