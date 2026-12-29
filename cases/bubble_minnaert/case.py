"""A gas bubble in water that rings at its own note."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Ringing gas bubble'
ABOUT = '''An air bubble of 20 mm diameter sits in the middle of a ball of water. It starts with 5 % too much pressure, swells, overshoots and swings: the gas is the spring, the water round it the mass.
Minnaert worked out the note in 1933. The reference includes that the water ends at 50 mm, where the pressure is held.'''
VARIANTS = ['main']
EXTRA = ['slice1', 'slice05', 'slice025']
VARIANT_TEXT = {'main': 'whole ball, 1 mm cells round the bubble', 'slice1': 'round slice, 1 mm cells round the bubble', 'slice05': 'round slice, 0.5 mm', 'slice025': 'round slice, 0.25 mm'}
MESH_TEXT = 'ball of water of 100 mm diameter, cells 2 mm, 1 mm inside a radius of 14 mm'
BOUNDARIES = 'outside: pressure held at 1 atm, water can go in and out'
NUMERICS = 'transient, step 0.01 ms, flow "Free surface, compressible", no surface tension, no gravity'
NOTES = '''Both meshes miss: the bubble rings 5.5 % too low, the tolerance is 4 %. The kind of mesh is not the reason, the solver's way with mixed cells is, for the larger part.
The reference takes the gas as adiabatic: pressed together, it warms up and gets stiffer. OpenFOAM holds one temperature per cell. In a cell that gas and water share, the water holds it at 293.15 K, so the gas there is softer (isothermal). The surface is smeared over two or three cells, and a quarter of the gas lies in such cells here.
Checked with finer cells, in round slices of 2 degrees (cut cells / snapped):
| cells | share of the gas in mixed cells | error expected from that alone | error of the run |
|---|---|---|---|
| 1 mm | 26 / 25 % | -4.9 / -4.7 % | -5.2 / -5.6 % |
| 0.5 mm | 14 / 14 % | -2.7 / -2.6 % | -3.7 / -4.0 % |
| 0.25 mm | 7 / 7 % | -1.4 / -1.4 % | -2.6 / -2.7 % |

With 0.5 mm and finer the case would pass. About 1 % of the error stays in the finest slices; its reason is not known.
The slices were run after the result of the whole ball was seen, to find the reason. The result that counts is the one of the whole ball.
The whole ball was run again with a newer Tessera that gives the cells the bubble cuts at the start their true share of gas, instead of all or nothing: 5.5 % too low on both meshes (before 5.8 % snapped, 5.5 % cut cells). The slices are from the older version.'''
FIGURE = 'Pressure in the middle of the bubble; black: a swing of 367.1 Hz from the same start without losses.'
R, S, P0, F = 0.01, 0.05, 101325.0, 367.0778


def spec(variant, kind):
    w, r = 'px.surface.regions.r1.', 'px.surface.regions.r2.'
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
            RP.curve(ax, q, 'p', k, every=(0 if k == 'cut' else 20, 40))
    ax.set_xlabel('time (ms)'), ax.set_ylabel('pressure / 1 atm')
    ax.set_ylim(0.94, 1.068)
    ax.legend(frameon=False, loc='upper center', ncol=3)
