"""A gas bubble in water that rings at its own note."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Ringing gas bubble'
ABOUT = '''An air bubble of 20 mm diameter sits in the middle of a ball of water. It starts with 5 % too much pressure, swells, overshoots and swings: the gas is the spring, the water round it the mass.
Minnaert worked out the note in 1933. The reference includes that the water ends at 50 mm, where the pressure is held.'''
VARIANTS = ['refined']
EXTRA = ['main', 'slice1', 'slice05', 'slice025']
NAMES = {'refined': '', 'main': 'coarse mesh', 'slice1': 'slice, 1 mm', 'slice05': 'slice, 0.5 mm', 'slice025': 'slice, 0.25 mm'}
STUDY = ['main', 'slice1']                                       # the coarse end of the mesh study
STUDY_LINE = 'refined until it passes: 0.3 mm cells round the bubble (snapped), 0.5 mm (cut cells)'
PICTURE_OF = 'refined'
VARIANT_TEXT = {'main': 'whole ball, 1 mm cells round the bubble', 'refined': 'Whole ball, refined round the bubble: 0.3 mm cells (snapped), 0.5 mm cells (cut cells).', 'slice1': 'round slice, 1 mm cells round the bubble', 'slice05': 'round slice, 0.5 mm', 'slice025': 'round slice, 0.25 mm'}
MESH_TEXT = 'ball of water of 100 mm diameter; snapped: cells 0.6 mm, 0.3 mm inside a radius of 20 mm, four thin layers at the outside; cut cells: 1 mm, 0.5 mm inside a radius of 15 mm, six layers; coarse mesh of the study: 2 mm, 1 mm inside a radius of 14 mm'
BOUNDARIES = 'outside: pressure held at 1 atm, water can go in and out'
NUMERICS = 'transient, step 0.01 ms, flow "Free surface, compressible", no surface tension, no gravity'
NOTES = '''**This case needs at least 0.5 mm cells round the bubble (20 cells over its radius).** With 1 mm cells the note comes out 5.5 % too low, outside the tolerance of 4 %; refining the mesh brings it inside. The tolerance was fixed before any run and was not changed; physics, start and time step are the same in all four runs.

| mesh | cells round the bubble | cells in all | frequency | error | |
|---|---|---|---|---|---|
| coarse, cut cells | 1 mm | 77,598 | 346.8 Hz | -5.5 % | too coarse |
| coarse, snapped | 1 mm | 69,744 | 346.8 Hz | -5.5 % | too coarse |
| refined, cut cells | 0.5 mm | 815,014 | 354.0 Hz | -3.6 % | **pass** |
| refined, snapped | 0.3 mm | 3,955,736 | 357.0 Hz | -2.8 % | **pass** |

![cells round the bubble, coarse and refined](by_hand/mesh_compare.png)

A quarter of the bubble in the same cut through both snapped meshes. Dashed: the surface of the bubble at the start.

![pressure in the cut through the middle, refined run](by_hand/pressure.gif)

Pressure in the refined run: the bubble starts with 5 % too much pressure, swells, overshoots and is pressed together again.

**The refined snapped run was made by hand in the GUI and stopped after 7.12 of 15 ms**, two and a half swings, because the number no longer moved: 357.0 Hz over one swing (pressure rising through 1 atm at 2.108 and 4.909 ms), 356.9 Hz over one and over two (falling at 0.690, 3.492 and 6.295 ms). On the coarse mesh, which ran to the end, the frequency from one to four swings changed by less than 0.1 %. How fast the swing dies away was not followed to the end.

**Why the cell size matters.** The reference takes the gas as adiabatic: pressed together, it warms up and gets stiffer. OpenFOAM holds one temperature per cell. In a cell that gas and water share, the water holds it at 293.15 K, so the gas there is softer (isothermal). The surface is smeared over two or three cells, and a quarter of the gas lies in such cells here.
Checked with finer cells, in round slices of 2 degrees (cut cells / snapped):
| cells | share of the gas in mixed cells | error expected from that alone | error of the run |
|---|---|---|---|
| 1 mm | 26 / 25 % | -4.9 / -4.7 % | -5.2 / -5.6 % |
| 0.5 mm | 14 / 14 % | -2.7 / -2.6 % | -3.7 / -4.0 % |
| 0.25 mm | 7 / 7 % | -1.4 / -1.4 % | -2.6 / -2.7 % |

The whole ball confirms it: it passes from 0.5 mm on. About 1 % of the error stays in the finest slices; its reason is not known.
The slices were run after the result of the whole ball was seen, to find the reason. The coarse mesh was run again with a newer Tessera that gives the cells the bubble cuts at the start their true share of gas, instead of all or nothing: 5.5 % too low on both meshes (before 5.8 % snapped, 5.5 % cut cells). The slices are from the older version.

**The refined cut-cell run, by hand in the GUI (2026-12-29).** 1 mm, 0.5 mm inside a radius of 15 mm, six layers at the outside, 815,014 cells, step 0.01 ms, 3 cores.
The run was stopped at 6.95 of 15 ms, so only the first two swings count:
| measured from | swings | f (Hz) | error |
|---|---|---|---|
| pressure rising through 1 atm (2.120, 4.945 ms) | 1 | 353.9 | -3.6 % |
| pressure falling through 1 atm (0.693, 3.515, 6.343 ms) | 2 | 354.0 | -3.6 % |

That is inside the tolerance of 4 % and agrees with the slice of 0.5 mm (-3.7 %). The pressure curve of this run was not kept, only these times. In the full run on the coarse snapped mesh, the first swings gave the final value within 0.5 %. Mesh settings: `by_hand/meshDict`.'''
FIGURE = 'Pressure in the middle of the bubble, refined snapped mesh (stopped at 7.12 ms) and the coarse meshes (whole run); black: a swing of 367.1 Hz from the same start without losses.'
R, S, P0, F = 0.01, 0.05, 101325.0, 367.0778


def merge_refined(base):
    """The mesh the user set in the GUI after the first attempt had missed."""
    return {**base, 'cores': 16, 'threads': 32, 'limitMinutes': 240, 'mesh': {'maxCellSize': 0.0006, 'objectRefinements': {'region1': {'type': 'sphere', 'cellSize': 0.00034, 'centre': [0, 0, 0], 'radius': 0.02}},
            'boundaryLayers': {'boundaryLayerArchitecture': 'constraintPlanner', 'patchBoundaryLayers': {'outer': {'nLayers': 4}}, 'thicknessRatio': 1.2, 'maxFirstLayerThickness': 0.0001, 'targetLayerThickness': 0.0008}},
            'view': {**base['view'], 'field': 'p', 'factor': 1 / P0, 'label': 'pressure', 'unit': 'atm', 'range': None, 'detail': [0, 0.0205, 0, 0.0205]}}


def spec(variant, kind):
    w, r = 'px.surface.regions.r1.', 'px.surface.regions.r2.'
    if variant == 'refined':
        base = spec('main', kind)
        return merge_refined(base)
    h = {'slice05': 0.0005, 'slice025': 0.00025}.get(variant, 0.001)
    shape = {'form': '3D', 'ops': [G.ball(S, 'outer')], 'types': {'outer': 'patch'}, 'cores': 3, 'threads': 3} if variant == 'main' else \
        {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': G.half_ball(S, 0.008, 'outer'), 'types': dict(M.SIDES, axis='symmetryPlane', outer='patch'), 'cores': 1, 'threads': 2}
    return {**shape, 'mesh': {'maxCellSize': 0.002, 'objectRefinements': {'bubble': {'type': 'sphere', 'cellSize': h, 'centre': [0, 0, 0], 'radius': 0.014}}}, 'limitMinutes': 60,
            'setup': [('physics.flow', 'compressible_vof'), ('physics.turbulence', 'laminar'), ('physics.gravity', [0, 0, 0]), ('physics.sigma', 0.0), ('boundaries.outer.role', 'pressureOutlet'), ('boundaries.outer.p', P0),
                      ('initial.p', P0), ('initial.T', 293.15), ('initial.U', [0, 0, 0]), ('initial.fill', 'none'),
                      ('+surface.regions', 'sphere'), (w + 'fluid', 'phase1'), (w + 'centre', [0, 0, 0]), (w + 'radius', 1.0),
                      ('+surface.regions', 'sphere'), (r + 'fluid', 'phase2'), (r + 'centre', [0, 0, 0]), (r + 'radius', R), (r + 'more', True), (r + 'p', 1.05 * P0), (r + 'T', 293.15),
                      ('run.endTime', 0.015), ('run.deltaT', 1e-5 if h == 0.001 else 5e-6 if h == 0.0005 else 2.5e-6), ('run.adjustTimeStep', False), ('run.writeInterval', 0.0025)],
            'monitors': [{'kind': 'probe', 'name': 'middle', 'field': 'p', 'point': [1e-4, 1e-4, 1e-4] if variant == 'main' else [1e-4, 2e-4, 0]}],
            'view': {'field': 'alpha.water', 'label': 'share of water', 'unit': '-', 'normal': [0, 0, 1], 'whole': [-S, S, -S, S], 'detail': [0, 0.051, 0, 0.051], 'range': [0, 1], 'ticks': 3}}


def post(ctx):
    a = ctx.mon('middle')
    t, p = a[:, 0], a[:, 1] / P0
    level = np.interp(t, t, p) - 1.0
    up = [t[i] - level[i] * (t[i + 1] - t[i]) / (level[i + 1] - level[i]) for i in range(len(t) - 1) if level[i] < 0 <= level[i + 1]]
    top = lambda lo, hi: level[(t >= lo) & (t < hi)].max()                                       # noqa: E731
    return {'values': {'f': (len(up) - 1) / (up[-1] - up[0])}, 'more': {'whole swings counted': len(up) - 1, 'height of the swing, first and last period (% of 1 atm)': '%.2f, %.2f' % (100 * level[(t > 0.5 / F) & (t < 1.5 / F)].max(), 100 * top(t[-1] - 1 / F, t[-1]))},
            'curves': {'p': {'x': t * 1000, 'y': p}}}


def figure(ax, res):
    import report as RP
    t = np.linspace(0, 0.015, 600)
    RP.reference(ax, t * 1000, 1 + 0.05 * np.cos(2 * np.pi * F * t), label='without losses')
    for (v, k), q in res.items():
        if v == 'main':
            RP.curve(ax, q, 'p', k, every=(0 if k == 'cut' else 20, 40), label=RP.STYLE[k]['label'] + ', 1 mm')
        elif v == 'refined':
            ax.plot(q['curves']['p']['x'], q['curves']['p']['y'], color='#009E73', lw=2, label='snapped, 0.3 mm (refined)')
    ax.set_xlabel('time (ms)'), ax.set_ylabel('pressure / 1 atm')
    ax.set_ylim(0.94, 1.08)
    ax.legend(frameon=False, loc='upper center', ncol=2)
