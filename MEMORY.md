# Memory check

During every run the resident memory of all solver processes is recorded together with the step number. The slope is a straight line through the second half of the run. LEAK? means: more than 1 MB per 100 steps, more than 5 % growth over that part, and still growing in its last quarter. Runs under 200 steps get no verdict. A run with LEAK? is repeated with more steps; both stay in the table.

## Per solver module

| Module | Runs with a verdict | Longest run (steps) | Largest slope (MB per 100 steps) | in | Verdict |
| --- | --- | --- | --- | --- | --- |
| densityFluid | 2 | 3394 | -0.042 | wedge_mach5 ausm snapped | steady |
| fluid | 6 | 2491 | +0.595 | pipe_heat_wall_T main cut | steady |
| incompressibleFluid | 31 | 13989 | +1.38 | pipe_turbulent_models SpalartAllmarasFine cut | LEAK? |
| incompressibleVoF | 10 | 81005 | +0.851 | droplet_pressure main snapped | steady |
| shockFluid | 8 | 31999 | +0.029 | mach_disk_jet npr6 snapped | steady |

pipe_turbulent_models SpalartAllmarasFine cut was marked LEAK? over 1,424 steps. Run on to 4,000 steps (SpalartAllmarasFineLong) it is steady, and its lowest reading does not rise: a false alarm.

## Every run

| Module | Case | Mesh | Steps | Start MB | End MB | Slope (MB per 100 steps) | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| densityFluid | wedge_mach5 ausm | snapped | 3394 | 332.3 | 329.7 | -0.042 | steady |
| densityFluid | wedge_mach5 ausm | cut | 3183 | 333.7 | 331.5 | -0.061 | steady |
| fluid | cht_pipe | snapped | 1722 | 941.5 | 932.3 | -0.31 | steady |
| fluid | cht_pipe | cut | 1823 | 960.8 | 967.2 | -0.21 | steady |
| fluid | pipe_heat_wall_T long | snapped | 2491 | 336.1 | 335.9 | 0.023 | steady |
| fluid | pipe_heat_wall_T long | cut | 2487 | 337.9 | 341 | 0.45 | steady |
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
| incompressibleFluid | oscillating_cylinder | snapped | 1595 | 643.1 | 640.3 | 0.031 | steady |
| incompressibleFluid | oscillating_cylinder | cut | 1592 | 645.3 | 642 | -0.15 | steady |
| incompressibleFluid | pipe_turbulent_models RNGkEpsilon | snapped | 974 | 643.8 | 639.3 | -0.083 | steady |
| incompressibleFluid | pipe_turbulent_models RNGkEpsilon | cut | 959 | 658.3 | 659.3 | 0.42 | steady |
| incompressibleFluid | pipe_turbulent_models SpalartAllmaras | snapped | 845 | 641.5 | 642.4 | -0.48 | steady |
| incompressibleFluid | pipe_turbulent_models SpalartAllmaras | cut | 855 | 649 | 656.9 | 0.75 | steady |
| incompressibleFluid | pipe_turbulent_models SpalartAllmarasFine | snapped | 1420 | 768.7 | 767.9 | -0.94 | steady |
| incompressibleFluid | pipe_turbulent_models SpalartAllmarasFine | cut | 1415 | 787.1 | 814.8 | 1.4 | LEAK? |
| incompressibleFluid | pipe_turbulent_models SpalartAllmarasFineLong | cut | 3985 | 806.3 | 764.6 | -0.52 | steady |
| incompressibleFluid | pipe_turbulent_models kEpsilon | snapped | 993 | 642.1 | 642 | 0.84 | steady |
| incompressibleFluid | pipe_turbulent_models kEpsilon | cut | 1056 | 650.1 | 651 | -0.47 | steady |
| incompressibleFluid | pipe_turbulent_models kOmegaSST | snapped | 927 | 643.4 | 638.6 | 0.52 | steady |
| incompressibleFluid | pipe_turbulent_models kOmegaSST | cut | 962 | 656.2 | 662.6 | 0.32 | steady |
| incompressibleFluid | pipe_turbulent_models realizableKE | snapped | 1095 | 641.9 | 645.7 | -0.21 | steady |
| incompressibleFluid | pipe_turbulent_models realizableKE | cut | 1043 | 652.3 | 650.9 | -0.71 | steady |
| incompressibleFluid | spring_cylinder | snapped | 1599 | 627 | 624 | -0.093 | steady |
| incompressibleFluid | spring_cylinder | cut | 1594 | 630 | 625.8 | -0.2 | steady |
| incompressibleFluid | t3a_plate kOmegaSSTLM | snapped | 2943 | 642.3 | 638.5 | -0.07 | steady |
| incompressibleFluid | t3a_plate kOmegaSSTLM | cut | 2944 | 637.4 | 635.5 | -0.078 | steady |
| incompressibleFluid | t3a_plate kkLOmega | snapped | 2983 | 639.9 | 638.7 | -0.008 | steady |
| incompressibleFluid | t3a_plate kkLOmega | cut | 2990 | 638.6 | 635.3 | -0.019 | steady |
| incompressibleVoF | capillary_rise fine | snapped | 39989 | 158.7 | 156.3 | -0.003 | steady |
| incompressibleVoF | capillary_rise fine | cut | 40060 | 159.7 | 163.3 | -0.006 | steady |
| incompressibleVoF | capillary_rise | snapped | 29893 | 146 | 147.4 | 0.001 | steady |
| incompressibleVoF | capillary_rise | cut | 81005 | 146 | 146.3 | 0.002 | steady |
| incompressibleVoF | droplet_pressure | snapped | 316 | 727 | 729.6 | 0.85 | steady |
| incompressibleVoF | droplet_pressure | cut | 537 | 751.6 | 751 | -3.4 | steady |
| incompressibleVoF | rising_bubble | snapped | 6480 | 695.4 | 689.9 | -0.074 | steady |
| incompressibleVoF | rising_bubble | cut | 6474 | 692 | 684.5 | -0.071 | steady |
| incompressibleVoF | sloshing_cylinder | snapped | 586 | 700.4 | 703.2 | -0.17 | steady |
| incompressibleVoF | sloshing_cylinder | cut | 1162 | 715.5 | 710.2 | -0.36 | steady |
| shockFluid | mach_disk_jet npr10 | snapped | 31999 | 667.4 | 668.1 | 0.022 | steady |
| shockFluid | mach_disk_jet npr10 | cut | 31947 | 666.5 | 665.1 | -0.011 | steady |
| shockFluid | mach_disk_jet npr6 | snapped | 31987 | 667.5 | 667 | 0.029 | steady |
| shockFluid | mach_disk_jet npr6 | cut | 31978 | 668.8 | 669.9 | 0.018 | steady |
| shockFluid | prandtl_meyer | snapped | 5398 | 332.9 | 333.2 | -0.03 | steady |
| shockFluid | prandtl_meyer | cut | 3139 | 333.9 | 334 | 0.009 | steady |
| shockFluid | wedge_mach5 central | snapped | 4150 | 330.7 | 330.1 | -0.032 | steady |
| shockFluid | wedge_mach5 central | cut | 2787 | 330.3 | 329.2 | 0.023 | steady |
