# Memory check

During every run the resident memory of all solver processes is recorded together with the step number. The slope is a straight line through the second half of the run. LEAK? means: more than 1 MB per 100 steps, more than 5 % growth over that part, and still growing in its last quarter. Runs under 200 steps get no verdict. A run with LEAK? is repeated with more steps; both stay in the table.

## Per solver module

| Module | Runs with a verdict | Longest run (steps) | Largest slope (MB per 100 steps) | in | Verdict |
| --- | --- | --- | --- | --- | --- |
| compressibleVoF | 14 | 6893 | +0.025 | dam_break_wall airfine cut | steady |
| densityFluid | 2 | 3394 | -0.042 | wedge_mach5 ausm snapped | steady |
| dsmcFoam | 2 | 1494 | +0.543 | dsmc_sphere main snapped | steady |
| fluid | 42 | 14987 | +1.08 | heated_sleeves main snapped | steady |
| incompressibleDriftFlux | 2 | 756 | -0.23 | drift_settling main cut | steady |
| incompressibleFluid | 80 | 13989 | +1.38 | pipe_turbulent_models SpalartAllmarasFine cut | LEAK? |
| incompressibleMultiphaseVoF | 6 | 19949 | +0.009 | liquid_lens coarse cut | steady |
| incompressibleVoF | 31 | 81005 | +4.22 | floating_sphere main snapped | steady |
| isothermalFilm | 3 | 24794 | +0.093 | falling_film coarse cut | steady |
| multicomponentFluid | 14 | 29551 | +0.041 | species_tube main cut | steady |
| multiphaseEuler | 14 | 75756 | +0.067 | packed_bed_dp still cut | steady |
| shockFluid | 16 | 31999 | +0.237 | sod_tube main snapped | steady |
| solidDisplacement | 5 | 13060 | +0 | lame_cylinder pressure snapped | steady |

pipe_turbulent_models SpalartAllmarasFine cut was marked LEAK? over 1,424 steps. Run on to 4,000 steps (SpalartAllmarasFineLong) it is steady, and its lowest reading does not rise: a false alarm.

## Every run

| Module | Case | Mesh | Steps | Start MB | End MB | Slope (MB per 100 steps) | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| XiFluid | closed_flame | snapped | 179 | - | 681.7 | - | too short |
| XiFluid | closed_flame | cut | 174 | - | 688.5 | - | too short |
| compressibleVoF | bubble_minnaert | snapped | 1497 | 635.6 | 634.4 | -0.13 | steady |
| compressibleVoF | bubble_minnaert | cut | 1500 | 652.2 | 643.5 | -0.15 | steady |
| compressibleVoF | bubble_minnaert refined | snapped | - | - | - | - | - |
| compressibleVoF | bubble_minnaert refined | cut | - | - | - | - | - |
| compressibleVoF | bubble_minnaert slice025 | snapped | 5987 | 165.4 | 165.7 | -0.018 | steady |
| compressibleVoF | bubble_minnaert slice025 | cut | 5999 | 165.4 | 164.1 | 0.02 | steady |
| compressibleVoF | bubble_minnaert slice05 | snapped | 2945 | 151.4 | 150.9 | -0.022 | steady |
| compressibleVoF | bubble_minnaert slice05 | cut | 2925 | 150.9 | 151.2 | -0.004 | steady |
| compressibleVoF | bubble_minnaert slice1 | snapped | 1459 | 147.7 | 147.8 | -0.009 | steady |
| compressibleVoF | bubble_minnaert slice1 | cut | 1476 | 147.6 | 147.7 | -0.023 | steady |
| compressibleVoF | dam_break_wall air | snapped | 3369 | 406.6 | 409.6 | -0.032 | steady |
| compressibleVoF | dam_break_wall air | cut | 3007 | 725.9 | 715.8 | -0.034 | steady |
| compressibleVoF | dam_break_wall airfine | snapped | 6893 | 994.1 | 989.5 | -0.029 | steady |
| compressibleVoF | dam_break_wall airfine | cut | 6169 | 1011 | 1021 | 0.025 | steady |
| compressibleVoF | shocked_helium_bubble | snapped | 1088 | 784 | 780.4 | -0.62 | steady |
| compressibleVoF | shocked_helium_bubble | cut | 1088 | 777.9 | 770.6 | -0.53 | steady |
| densityFluid | wedge_mach5 ausm | snapped | 3394 | 332.3 | 329.7 | -0.042 | steady |
| densityFluid | wedge_mach5 ausm | cut | 3183 | 333.7 | 331.5 | -0.061 | steady |
| dsmcFoam | dsmc_sphere | snapped | 1494 | 167.3 | 173.4 | 0.54 | steady |
| dsmcFoam | dsmc_sphere | cut | 1493 | 170.3 | 177.5 | -0 | steady |
| electrostaticFoam | coax_field | snapped | - | - | - | - | too short |
| electrostaticFoam | coax_field | cut | - | - | - | - | too short |
| fluid | acoustic_cavity | snapped | 6614 | 300 | 301.9 | 0.021 | steady |
| fluid | acoustic_cavity | cut | 6570 | 301.3 | 302.4 | 0.016 | steady |
| fluid | annulus_convection Ra1e4 | snapped | 2791 | 316.1 | 316 | -0.002 | steady |
| fluid | annulus_convection Ra1e4 | cut | 3341 | 317.4 | 316.1 | 0.012 | steady |
| fluid | annulus_convection Ra5e4 | snapped | 4850 | 316 | 314.5 | -0.03 | steady |
| fluid | annulus_convection Ra5e4 | cut | 6824 | 315.6 | 313.5 | -0.006 | steady |
| fluid | cavity_convection Ra1e4 | snapped | 1462 | 311.9 | 313 | 0.006 | steady |
| fluid | cavity_convection Ra1e4 | cut | 1491 | 314.9 | 314.7 | -0.12 | steady |
| fluid | cavity_convection Ra1e5 | snapped | 1591 | 312.2 | 312.2 | 0.007 | steady |
| fluid | cavity_convection Ra1e5 | cut | 1749 | 312.1 | 311.7 | -0.007 | steady |
| fluid | cavity_convection turned | snapped | 1813 | 311.5 | 311.7 | -0.026 | steady |
| fluid | cavity_convection turned | cut | 1729 | 313.1 | 313.2 | 0.032 | steady |
| fluid | cht_pipe | snapped | 1722 | 941.5 | 932.3 | -0.31 | steady |
| fluid | cht_pipe | cut | 1823 | 960.8 | 967.2 | -0.21 | steady |
| fluid | comfort_index | snapped | - | - | - | - | too short |
| fluid | comfort_index | cut | - | - | - | - | too short |
| fluid | finned_cold_plate | snapped | 697 | 337.8 | 341.9 | -0.11 | steady |
| fluid | finned_cold_plate | cut | 621 | 368.2 | 371.5 | 0.019 | steady |
| fluid | finned_heat_sink gap5 | snapped | 5958 | 639.5 | 641.4 | -0.011 | steady |
| fluid | finned_heat_sink gap5 | cut | 5976 | 643.1 | 642.7 | -0.06 | steady |
| fluid | finned_heat_sink gap8 | snapped | 5976 | 649 | 645.8 | -0.015 | steady |
| fluid | finned_heat_sink gap8 | cut | 5959 | 645 | 642 | -0.031 | steady |
| fluid | finned_heat_sink gap8fine | snapped | 5991 | 739.7 | 733.9 | -0.23 | steady |
| fluid | finned_heat_sink gap8fine | cut | 5995 | 740.1 | 737.8 | -0.067 | steady |
| fluid | heated_sleeves | snapped | 638 | 793.5 | 792.8 | 1.1 | steady |
| fluid | heated_sleeves | cut | 782 | 818.7 | 819.1 | -0.25 | steady |
| fluid | pipe_heat_flux | snapped | 1551 | 334.5 | 331.8 | -0.39 | steady |
| fluid | pipe_heat_flux | cut | 1722 | 344.5 | 345.1 | 0.36 | steady |
| fluid | pipe_heat_wall_T long | snapped | 2491 | 336.1 | 335.9 | 0.023 | steady |
| fluid | pipe_heat_wall_T long | cut | 2487 | 337.9 | 341 | 0.45 | steady |
| fluid | pipe_heat_wall_T | snapped | 1175 | 334.3 | 337.1 | 0.26 | steady |
| fluid | pipe_heat_wall_T | cut | 1220 | 340.7 | 347.2 | 0.59 | steady |
| fluid | radiation_cylinders cylinders | snapped | - | - | - | - | too short |
| fluid | radiation_cylinders cylinders | cut | - | - | - | - | too short |
| fluid | radiation_cylinders spheres | snapped | - | - | - | - | too short |
| fluid | radiation_cylinders spheres | cut | - | - | - | - | too short |
| fluid | stefan_melting | snapped | 9858 | 134 | 134.1 | -0.003 | steady |
| fluid | stefan_melting | cut | 9850 | 134.1 | 134.5 | 0 | steady |
| fluid | viscous_heating fine | snapped | 14986 | 825.1 | 821.5 | 0.023 | steady |
| fluid | viscous_heating fine | cut | 14987 | 829.2 | 822.3 | -0.048 | steady |
| fluid | viscous_heating light | snapped | 1720 | 320.8 | 321 | -0.082 | steady |
| fluid | viscous_heating light | cut | 1445 | 321.5 | 320.7 | 0.039 | steady |
| fluid | viscous_heating lightFine | snapped | 3822 | 829.7 | 828 | -0.17 | steady |
| fluid | viscous_heating lightFine | cut | 3597 | 833.8 | 833 | -0.044 | steady |
| fluid | viscous_heating | snapped | 14961 | 320.4 | 317.8 | -0.015 | steady |
| fluid | viscous_heating | cut | 14933 | 320.6 | 315.4 | -0.011 | steady |
| fluid | viscous_heating unlimited | snapped | 5590 | 323.5 | 321.8 | -0 | steady |
| fluid | viscous_heating unlimited | cut | 6410 | 325.4 | 321.5 | -0.031 | steady |
| incompressibleDriftFlux | drift_settling | snapped | 538 | 477.8 | 477 | -0.76 | steady |
| incompressibleDriftFlux | drift_settling | cut | 756 | 481 | 478 | -0.23 | steady |
| incompressibleFluid | abl_empty_fetch capped | snapped | 2970 | 316.4 | 314.1 | -0.14 | steady |
| incompressibleFluid | abl_empty_fetch capped | cut | 2980 | 315.3 | 315.5 | 0.009 | steady |
| incompressibleFluid | abl_empty_fetch | snapped | 657 | 314.2 | 314.3 | 0.23 | steady |
| incompressibleFluid | abl_empty_fetch | cut | 583 | 315.5 | 315.3 | -0.15 | steady |
| incompressibleFluid | actuator_disk | snapped | 850 | 316.1 | 314.2 | -0.085 | steady |
| incompressibleFluid | actuator_disk | cut | 2997 | 310.9 | 311.5 | 0.008 | steady |
| incompressibleFluid | couette_annulus frame | snapped | 4000 | 137.3 | 137.3 | 0.004 | steady |
| incompressibleFluid | couette_annulus frame | cut | 1139 | 137.6 | 137.5 | 0.018 | steady |
| incompressibleFluid | couette_annulus sliding | snapped | 1199 | 627.5 | 628.9 | 0.54 | steady |
| incompressibleFluid | couette_annulus sliding | cut | 1195 | 659.4 | 656.4 | -0.29 | steady |
| incompressibleFluid | couette_annulus wall | snapped | 1663 | 137.2 | 137.3 | -0.031 | steady |
| incompressibleFluid | couette_annulus wall | cut | 1207 | 136.8 | 136.6 | 0.015 | steady |
| incompressibleFluid | cylinder_channel_re100 | snapped | 13989 | 626.7 | 621.9 | 0.002 | steady |
| incompressibleFluid | cylinder_channel_re100 | cut | 13985 | 626.6 | 622.4 | -0.003 | steady |
| incompressibleFluid | cylinder_channel_re20 | snapped | 1198 | 651.2 | 648.8 | 0.046 | steady |
| incompressibleFluid | cylinder_channel_re20 | cut | 1140 | 646 | 646.9 | 0.12 | steady |
| incompressibleFluid | oscillating_cylinder | snapped | 1595 | 643.1 | 640.3 | 0.031 | steady |
| incompressibleFluid | oscillating_cylinder | cut | 1592 | 645.3 | 642 | -0.15 | steady |
| incompressibleFluid | pipe_brinkman | snapped | 723 | 538.7 | 536.6 | -0.79 | steady |
| incompressibleFluid | pipe_brinkman | cut | 941 | 539.8 | 536.5 | -1.8 | steady |
| incompressibleFluid | pipe_oldroyd | snapped | 7459 | 465.7 | 464.7 | -0.028 | steady |
| incompressibleFluid | pipe_oldroyd | cut | 7491 | 471.9 | 468.5 | -0.021 | steady |
| incompressibleFluid | pipe_power_law | snapped | 1496 | 328.1 | 326.6 | -0.28 | steady |
| incompressibleFluid | pipe_power_law | cut | 1497 | 332.8 | 330.1 | -0.25 | steady |
| incompressibleFluid | pipe_scalar_age | snapped | 1499 | 328.8 | 328.9 | -0.23 | steady |
| incompressibleFluid | pipe_scalar_age | cut | 1500 | 333.3 | 331.6 | -0.08 | steady |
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
| incompressibleFluid | potential_cylinder fine | snapped | 0 | - | 53.2 | - | too short |
| incompressibleFluid | potential_cylinder fine | cut | - | - | - | - | too short |
| incompressibleFluid | potential_cylinder | snapped | - | - | - | - | too short |
| incompressibleFluid | potential_cylinder | cut | - | - | - | - | too short |
| incompressibleFluid | settling_particle | snapped | 2915 | 144.2 | 144.1 | 0.011 | steady |
| incompressibleFluid | settling_particle | cut | 2976 | 145.9 | 145.5 | -0.019 | steady |
| incompressibleFluid | spring_cylinder | snapped | 1599 | 627 | 624 | -0.093 | steady |
| incompressibleFluid | spring_cylinder | cut | 1594 | 630 | 625.8 | -0.2 | steady |
| incompressibleFluid | t3a_plate kOmegaSSTLM | snapped | 2943 | 642.3 | 638.5 | -0.07 | steady |
| incompressibleFluid | t3a_plate kOmegaSSTLM | cut | 2944 | 637.4 | 635.5 | -0.078 | steady |
| incompressibleFluid | t3a_plate kkLOmega | snapped | 2983 | 639.9 | 638.7 | -0.008 | steady |
| incompressibleFluid | t3a_plate kkLOmega | cut | 2990 | 638.6 | 635.3 | -0.019 | steady |
| incompressibleFluid | taylor_green_2d h10 | snapped | 2459 | 299.9 | 299.1 | -0.055 | steady |
| incompressibleFluid | taylor_green_2d h10 | cut | 2495 | 300.3 | 298.7 | -0.12 | steady |
| incompressibleFluid | taylor_green_2d h20 | snapped | 1244 | 133.3 | 133.4 | -0.044 | steady |
| incompressibleFluid | taylor_green_2d h20 | cut | 1250 | 134.1 | 133.8 | 0.018 | steady |
| incompressibleFluid | taylor_green_2d loops | snapped | 1250 | 133.7 | 133.9 | 0.073 | steady |
| incompressibleFluid | taylor_green_2d loops | cut | 1237 | 133.7 | 134.5 | 0.039 | steady |
| incompressibleFluid | taylor_vortices | snapped | 1995 | 770.5 | 762.1 | 0.13 | steady |
| incompressibleFluid | taylor_vortices | cut | 1998 | 813.6 | 801.1 | 0.17 | steady |
| incompressibleFluid | tesla_valve re100 | snapped | 230 | 677.2 | 684.6 | 0.092 | steady |
| incompressibleFluid | tesla_valve re100 | cut | 280 | 786.3 | 781.6 | -1.8 | steady |
| incompressibleFluid | tesla_valve re500 | snapped | 1720 | 691.5 | 689.4 | -0.074 | steady |
| incompressibleFluid | tesla_valve re500 | cut | 6499 | 806.5 | 804.4 | -0.017 | steady |
| incompressibleFluid | tesla_valve re500fine | snapped | 2495 | 875.9 | 870.6 | -0.39 | steady |
| incompressibleFluid | tesla_valve re500narrow | snapped | 1947 | 693.2 | 692.1 | -0.099 | steady |
| incompressibleFluid | tgv_re1600 Smagorinsky_32 | snapped | 1199 | 637.8 | 634.4 | -0.075 | steady |
| incompressibleFluid | tgv_re1600 Smagorinsky_32 | cut | 1195 | 640.4 | 634 | -1.1 | steady |
| incompressibleFluid | tgv_re1600 WALE | snapped | 1200 | 1559 | 1539 | -0.4 | steady |
| incompressibleFluid | tgv_re1600 WALE | cut | 1199 | 1587 | 1558 | -1.6 | steady |
| incompressibleFluid | tgv_re1600 WALE_32 | snapped | 1191 | 641.1 | 636.5 | -1.4 | steady |
| incompressibleFluid | tgv_re1600 WALE_32 | cut | 1194 | 643.3 | 636 | -1.3 | steady |
| incompressibleFluid | tgv_re1600 WALE_32_linear | snapped | 1192 | 634.1 | 633.4 | 0.012 | steady |
| incompressibleFluid | tgv_re1600 WALE_32_linear | cut | 1200 | 640.2 | 635.3 | -0.052 | steady |
| incompressibleFluid | tgv_re1600 WALE_linear | cut | 1200 | 1547 | 1469 | -1.3 | steady |
| incompressibleFluid | tgv_re1600 kEqn_32 | snapped | 1197 | 640.2 | 632.6 | -0.22 | steady |
| incompressibleFluid | tgv_re1600 kEqn_32 | cut | 1194 | 643.2 | 632.8 | -0.23 | steady |
| incompressibleFluid | tgv_re1600 laminar_32 | snapped | 1192 | 615.7 | 608.6 | -0.67 | steady |
| incompressibleFluid | tgv_re1600 laminar_32 | cut | 1197 | 620.8 | 616.7 | -0.79 | steady |
| incompressibleFluid | tgv_re1600 laminar_32_linear | snapped | 1193 | 613.2 | 611.8 | -0.24 | steady |
| incompressibleFluid | tgv_re1600 laminar_32_linear | cut | 1191 | 616.4 | 612.9 | -0.3 | steady |
| incompressibleFluid | womersley_pipe long | snapped | 1193 | 530 | 520.7 | -0.85 | steady |
| incompressibleFluid | womersley_pipe long | cut | 1200 | 538.3 | 541.1 | -0.14 | steady |
| incompressibleFluid | womersley_pipe | snapped | 1197 | 328.6 | 328.8 | -0.017 | steady |
| incompressibleFluid | womersley_pipe | cut | 1196 | 333.4 | 332.5 | -0.093 | steady |
| incompressibleMultiphaseVoF | liquid_lens aligned | cut | 19919 | 312.1 | 312.5 | -0.003 | steady |
| incompressibleMultiphaseVoF | liquid_lens coarse | snapped | 5323 | 304.5 | 304.5 | 0 | steady |
| incompressibleMultiphaseVoF | liquid_lens coarse | cut | 7139 | 305 | 305.2 | 0.009 | steady |
| incompressibleMultiphaseVoF | liquid_lens | snapped | 14991 | 314.1 | 312.3 | -0.002 | steady |
| incompressibleMultiphaseVoF | liquid_lens | cut | 19949 | 315.6 | 311.8 | -0.021 | steady |
| incompressibleMultiphaseVoF | liquid_lens unshifted | cut | 14994 | 314.6 | 314.1 | -0.003 | steady |
| incompressibleVoF | capillary_rise fine | snapped | 39989 | 158.7 | 156.3 | -0.003 | steady |
| incompressibleVoF | capillary_rise fine | cut | 40060 | 159.7 | 163.3 | -0.006 | steady |
| incompressibleVoF | capillary_rise | snapped | 29893 | 146 | 147.4 | 0.001 | steady |
| incompressibleVoF | capillary_rise | cut | 81005 | 146 | 146.3 | 0.002 | steady |
| incompressibleVoF | dam_break_wall fine | snapped | 2221 | 928.2 | 924.5 | -0.17 | steady |
| incompressibleVoF | dam_break_wall fine | cut | 2320 | 918.3 | 933.5 | -0.24 | steady |
| incompressibleVoF | dam_break_wall | snapped | 3871 | 386.6 | 381.5 | -0.14 | steady |
| incompressibleVoF | dam_break_wall | cut | 3630 | 388 | 384.1 | -0.15 | steady |
| incompressibleVoF | droplet_pressure | snapped | 315 | 728.8 | 725.5 | 0.8 | steady |
| incompressibleVoF | droplet_pressure | cut | 537 | 754.7 | 750.8 | -2.8 | steady |
| incompressibleVoF | floating_sphere | snapped | 769 | 1151 | 1156 | 4.2 | steady |
| incompressibleVoF | floating_sphere | cut | 751 | 1185 | 1193 | 0.19 | steady |
| incompressibleVoF | hydrofoil_waves | snapped | 9780 | 754.3 | 747.4 | 0.016 | steady |
| incompressibleVoF | hydrofoil_waves | cut | 22254 | 741.4 | 746.5 | 0.012 | steady |
| incompressibleVoF | nurick_orifice p2.5 | snapped | 13617 | 478.1 | 476.3 | -0.034 | steady |
| incompressibleVoF | nurick_orifice p2.5 | cut | 10028 | 481.5 | 481 | -0.005 | steady |
| incompressibleVoF | nurick_orifice p5 | snapped | 14148 | 478.4 | 479.2 | 0.019 | steady |
| incompressibleVoF | nurick_orifice p5 | cut | 10268 | 479.6 | 480.2 | 0.009 | steady |
| incompressibleVoF | parshall_flume q1 | snapped | 6645 | 410.3 | 404.5 | -0.16 | steady |
| incompressibleVoF | parshall_flume q1 | cut | 4757 | 443.5 | 427 | -0.14 | steady |
| incompressibleVoF | parshall_flume q2 | snapped | 18367 | 738.7 | 734.5 | -0.012 | steady |
| incompressibleVoF | parshall_flume q2 | cut | 4958 | 770.5 | 759.2 | 0.14 | steady |
| incompressibleVoF | rising_bubble adaptive | snapped | 17760 | 717.8 | 732.9 | 0.035 | steady |
| incompressibleVoF | rising_bubble | snapped | 6476 | 689.9 | 684.8 | -0.073 | steady |
| incompressibleVoF | rising_bubble | cut | 6477 | 691.7 | 684 | -0.017 | steady |
| incompressibleVoF | rising_bubble soft | snapped | 17759 | 720.2 | 735.6 | 0.16 | steady |
| incompressibleVoF | rising_bubble soft | cut | 17755 | 722.1 | 745.3 | 0.003 | steady |
| incompressibleVoF | sloshing_cylinder | snapped | 586 | 700.4 | 703.2 | -0.17 | steady |
| incompressibleVoF | sloshing_cylinder | cut | 1162 | 715.5 | 710.2 | -0.36 | steady |
| incompressibleVoF | wave_channel | snapped | 1649 | 574.1 | 570 | -0.35 | steady |
| incompressibleVoF | wave_channel | cut | 1528 | 560.1 | 559.6 | -0.14 | steady |
| isothermalFilm | falling_film coarse | snapped | 426 | - | 307.7 | - | too short |
| isothermalFilm | falling_film coarse | cut | 2078 | 309.5 | 310.4 | 0.093 | steady |
| isothermalFilm | falling_film | snapped | 889 | 325.4 | 325.9 | 0.064 | steady |
| isothermalFilm | falling_film | cut | 24794 | 325.9 | 325.7 | 0.012 | steady |
| mhdFoam | hartmann | snapped | 777 | 52.4 | 52.4 | - | too short |
| mhdFoam | hartmann | cut | 735 | 52.3 | 52.3 | - | too short |
| multicomponentFluid | droplet_evaporation | snapped | 2467 | 153 | 153 | -0 | steady |
| multicomponentFluid | droplet_evaporation | cut | 2473 | 153.5 | 153.5 | -0 | steady |
| multicomponentFluid | helium_plume half | snapped | 29551 | 379.5 | 374.7 | -0.004 | steady |
| multicomponentFluid | helium_plume half | cut | 13465 | 375.2 | 373.4 | -0.015 | steady |
| multicomponentFluid | helium_plume | snapped | 16133 | 745.9 | 748.2 | -0.032 | steady |
| multicomponentFluid | helium_plume | cut | 13960 | 749.3 | 748.1 | 0.022 | steady |
| multicomponentFluid | methane_flame gravity | snapped | 21975 | 685.8 | 684.7 | -0.006 | steady |
| multicomponentFluid | methane_flame gravity | cut | 21985 | 685.5 | 686.5 | -0.001 | steady |
| multicomponentFluid | methane_flame gravityfine | cut | 18511 | 2089 | 2091 | -0.018 | steady |
| multicomponentFluid | methane_flame nogravity | snapped | 21282 | 680.9 | 681.1 | 0.005 | steady |
| multicomponentFluid | methane_flame nogravity | cut | 22010 | 676.1 | 677.2 | -0.001 | steady |
| multicomponentFluid | reactor_0d | snapped | 1859 | - | 149.5 | - | too short |
| multicomponentFluid | reactor_0d | cut | 1945 | 149 | 149 | -0 | steady |
| multicomponentFluid | species_tube | snapped | 1199 | 525.3 | 523.6 | -0.06 | steady |
| multicomponentFluid | species_tube | cut | 1200 | 537.9 | 524.9 | 0.041 | steady |
| multiphaseEuler | bubble_column_holdup | snapped | 927 | 528.4 | 525.9 | -0.15 | steady |
| multiphaseEuler | bubble_column_holdup | cut | 1042 | 535.2 | 533.8 | -0.089 | steady |
| multiphaseEuler | coalescence | snapped | 396 | 160.8 | 160.8 | -0 | steady |
| multiphaseEuler | coalescence | cut | 399 | 161.2 | 161.2 | -0 | steady |
| multiphaseEuler | fluidised_bed u125 | snapped | 39995 | 354.3 | 352.9 | -0.014 | steady |
| multiphaseEuler | fluidised_bed u125 | cut | 75756 | 356.5 | 350.9 | -0 | steady |
| multiphaseEuler | fluidised_bed u150 | snapped | 39976 | 354.6 | 351.3 | 0.003 | steady |
| multiphaseEuler | fluidised_bed u150 | cut | 74342 | 352.4 | 353.4 | 0.004 | steady |
| multiphaseEuler | packed_bed_dp | snapped | 407 | 695.7 | 695.7 | -0.087 | steady |
| multiphaseEuler | packed_bed_dp | cut | 3879 | 693.8 | 692.7 | -0.076 | steady |
| multiphaseEuler | packed_bed_dp still | snapped | 377 | 693.9 | 693.9 | 0 | steady |
| multiphaseEuler | packed_bed_dp still | cut | 1100 | 698.4 | 697.4 | 0.067 | steady |
| multiphaseEuler | wall_boiling | snapped | 14408 | 750.2 | 755.8 | -0.011 | steady |
| multiphaseEuler | wall_boiling | cut | 30658 | 790.3 | 787.3 | 0 | steady |
| shockFluid | mach_disk_jet npr10 | snapped | 31999 | 667.4 | 668.1 | 0.022 | steady |
| shockFluid | mach_disk_jet npr10 | cut | 31947 | 666.5 | 665.1 | -0.011 | steady |
| shockFluid | mach_disk_jet npr6 | snapped | 31987 | 667.5 | 667 | 0.029 | steady |
| shockFluid | mach_disk_jet npr6 | cut | 31978 | 668.8 | 669.9 | 0.018 | steady |
| shockFluid | prandtl_meyer | snapped | 5398 | 332.9 | 333.2 | -0.03 | steady |
| shockFluid | prandtl_meyer | cut | 3139 | 333.9 | 334 | 0.009 | steady |
| shockFluid | sod_tube | snapped | 547 | 518.7 | 516 | 0.24 | steady |
| shockFluid | sod_tube | cut | 1100 | 540.4 | 544 | -0.35 | steady |
| shockFluid | sphere_bow_shock m2 | snapped | 13284 | 336.6 | 336.9 | -0 | steady |
| shockFluid | sphere_bow_shock m2 | cut | 13306 | 335.2 | 337.9 | -0.006 | steady |
| shockFluid | sphere_bow_shock m3 | snapped | 13291 | 335.6 | 334.9 | -0.001 | steady |
| shockFluid | sphere_bow_shock m3 | cut | 13297 | 336.1 | 334.3 | -0.003 | steady |
| shockFluid | sphere_bow_shock m3fine | snapped | 26617 | 654.4 | 657.8 | -0.003 | steady |
| shockFluid | sphere_bow_shock m3fine | cut | 26636 | 352.9 | 352.3 | 0.02 | steady |
| shockFluid | wedge_mach5 central | snapped | 4150 | 330.7 | 330.1 | -0.032 | steady |
| shockFluid | wedge_mach5 central | cut | 2787 | 330.3 | 329.2 | 0.023 | steady |
| solid | joule_wire | snapped | - | - | - | - | too short |
| solid | joule_wire | cut | - | - | - | - | too short |
| solid | sphere_cooling | snapped | 569 | 138.8 | 138.8 | - | too short |
| solid | sphere_cooling | cut | 510 | 140.2 | 140.2 | - | too short |
| solidDisplacement | lame_cylinder pressure | snapped | 13060 | 130.5 | 130.5 | 0 | steady |
| solidDisplacement | lame_cylinder pressure | cut | 12322 | 130.8 | 130.8 | -0 | steady |
| solidDisplacement | lame_cylinder pressureFine | snapped | 3038 | 134.3 | 134.5 | - | too short |
| solidDisplacement | lame_cylinder pressureFine | cut | 2758 | 134.3 | 134.3 | 0 | steady |
| solidDisplacement | lame_cylinder thermal | snapped | 2344 | 138 | 138 | -0 | steady |
| solidDisplacement | lame_cylinder thermal | cut | 1972 | 138 | 138 | -0 | steady |
| solidDisplacement | lame_cylinder thermalFine | snapped | 941 | 141.1 | 141.2 | - | too short |
| solidDisplacement | lame_cylinder thermalFine | cut | 901 | 141.1 | 141.3 | - | too short |
| solidDisplacement | plate_hole | snapped | 1951 | 136.8 | 136.4 | - | too short |
| solidDisplacement | plate_hole | cut | 2496 | 137.7 | 137.7 | - | too short |
