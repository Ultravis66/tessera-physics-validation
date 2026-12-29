"""A flame that runs from the middle of a closed ball to its wall."""
import numpy as np
import shapes as G

TITLE = 'Flame ball in a closed vessel'
ABOUT = '''A ball of 200 mm is full of a burnable mixture. It is lit in the middle; the flame eats into the mixture at 0.4 m/s and the burnt gas takes seven times the room, so the pressure in the closed vessel climbs to 9.4 times the start value.
The reference is the two-zone theory of Lewis and von Elbe: fresh and burnt gas, each pressed together without losses.'''
VARIANTS = ['main']
MESH_TEXT = 'ball of 200 mm diameter, cells 4 mm, no wall layers'
BOUNDARIES = 'closed wall, no heat through it'
NUMERICS = 'transient, flow "Premixed flame", gases of own values (ratio of heat capacities 1.4, expansion 7), flame speed 0.4 m/s, smooth flame, lit as a burnt ball of 10 mm radius'
NOTES = '''The comparison starts the theory with the same burnt mass as the burnt ball at the start. "p(t)_rms" is the root mean square of the difference of the pressure over the whole rise of the pressure (8.4 bar), from the start until the theory has burnt everything.
The theory has a flame without thickness. Here it is some 15 mm thick (four cells), as the picture at 30 ms shows. The pressure climbs earlier than in the theory (half the rise after 43 to 44 ms instead of 46.5), and at the end the last of the mixture burns more slowly, so the curves bend where the theory runs up to its end.
After 60 ms 98 to 99 % of the vessel is burnt; the end pressure is taken there. On the snapped mesh the flame is slightly square: it runs a little faster along the diagonals of the grid.
No finer mesh was run, so how much of the difference the cells make is not known. The runs are too short (under 200 steps) to judge the memory.'''
FIGURE = 'Mean pressure in the vessel over its start value; black: two-zone theory.'
R, P0, T0, E, GAM, SU, RI, W = 0.1, 1e5, 300.0, 7.0, 1.4, 0.4, 0.01, 28.0
CP = GAM / (GAM - 1) * 8314.462618 / W
END = 1 + GAM * (E - 1)


def spec(variant, kind):
    f = 'px.flame.'
    return {'form': '3D', 'ops': [G.ball(R, 'wall')], 'types': {'wall': 'wall'}, 'mesh': {'maxCellSize': 0.004}, 'cores': 3, 'threads': 2, 'limitMinutes': 45,
            'setup': [('physics.flow', 'flame'), ('physics.turbulence', 'laminar'), (f + 'fuel', 'own'), (f + 'Wu', W), (f + 'Wb', W), (f + 'Cpu', CP), (f + 'Cpb', CP), (f + 'q', CP * T0 * (E - 1)), (f + 'mu', 1.8e-5), (f + 'Pr', 0.7),
                      (f + 'speed', 'constant'), (f + 'Su', SU), (f + 'wrinkling', 'none'), (f + 'Xi', 1.0), (f + 'light', 'part'), (f + 'shape', 'sphere'), (f + 'centre', [0, 0, 0]), (f + 'radius', RI),
                      ('initial.p', P0), ('initial.T', T0), ('initial.U', [0, 0, 0]), ('run.endTime', 0.06), ('run.deltaT', 2e-5), ('run.adjustTimeStep', True), ('run.maxCo', 0.3), ('run.writeInterval', 0.01)],
            'view': {'field': 'b', 'label': 'share not yet burnt (30 ms)', 'unit': '-', 'time': lambda ts: min(ts, key=lambda x: abs(float(x) - 0.03)), 'normal': [0, 0, 1], 'whole': [-R, R, -R, R], 'detail': [0, 0.102, 0, 0.102], 'range': [0, 1], 'ticks': 3}}


def theory(ctx):
    d = ctx.data_file('closed_flame.csv')
    t, n, p = d['t'], d['burnt_mass_share'], d['p/p0']
    n0 = (RI / R)**3 / E
    t0 = np.interp(n0, n, t)
    return t - t0, p


def post(ctx):
    m = {q['id']: q['series'][0] for q in ctx.monitor()['custom']}
    t, p = np.array(m['flame_p']['time']), np.array(m['flame_p']['y']) / P0
    tr, pr = theory(ctx)
    g = np.linspace(0, tr[-1], 400)
    d = np.interp(g, t, p) - np.interp(g, tr, pr)
    half = lambda a, b: np.interp(1 + (END - 1) / 2, b, a)                                       # noqa: E731
    return {'values': {'p_end/p0': p[-1], 'p(t)_rms': float(np.sqrt((d**2).mean())) / (END - 1)},
            'more': {'burnt share of the volume at the end': '%.4f' % m['flame_burnt']['y'][-1], 'time at half the rise (ms), theory %.1f' % (1000 * half(tr, pr)): '%.1f' % (1000 * half(t, p)), 'the same difference in units of p0': '%.3f' % np.sqrt((d**2).mean())},
            'curves': {'p': {'x': t * 1000, 'y': p}, 'theory': {'x': tr[tr >= 0] * 1000, 'y': pr[tr >= 0]}}}


def figure(ax, res):
    import report as RP
    q = next(iter(res.values()))
    RP.reference(ax, q['curves']['theory']['x'], q['curves']['theory']['y'], label='two-zone theory')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'p', k, every=(0 if k == 'cut' else 20, 40))
    ax.set_xlabel('time (ms)'), ax.set_ylabel('pressure / start pressure')
    ax.legend(frameon=False, loc='upper left')
