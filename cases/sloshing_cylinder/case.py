"""Sloshing in an upright round tank, first mode."""
import numpy as np
import shapes as G
import two_fluids as V

TITLE = 'Sloshing in a round tank'
ABOUT = '''Water stands 0.1 m deep in a round tank of radius 0.1 m. Gravity is tilted by 2 degrees at the start, so the water swings about its new rest position. The period of
the first mode follows from potential theory; the volume of water must stay the same.'''
VARIANTS = ['main']
MESH_TEXT = '3D, cells 5 mm, no layers'
BOUNDARIES = 'wall and bottom: slip; top: open to the air'
FIGURE = 'Force of the water on the round wall, sideways, less its mean; black: the period of the theory.'
T = 0.4794324


def spec(variant, kind):
    return {'form': '3D', 'ops': G.tank(0.1, 0.2), 'types': {'wall': 'wall', 'bottom': 'wall', 'top': 'patch'}, 'mesh': {'maxCellSize': 0.005}, 'cores': 4, 'limitMinutes': 40,
            'setup': V.base(998.2, 1.002e-3, 1.225, 1.81e-5, 0.0, [0.3424, 0, -9.8040]) + [('boundaries.wall.motion', 'slip'), ('boundaries.bottom.motion', 'slip'), ('boundaries.top.role', 'atmosphere'),
            ('initial.fill', 'none')] + V.region(1, 'box', 'phase1', min=[-1, -1, -1], max=[1, 1, 0.1]) +
            [('monitors.forcePatches', ['wall']), ('run.endTime', 2.5), ('run.deltaT', 1e-3), ('run.maxCo', 0.3), ('run.maxAlphaCo', 0.3), ('run.writeInterval', 2.5)],
            'view': {'field': 'alpha.water', 'normal': [0, -1, 0], 'whole': [-0.1, 0.1, 0, 0.2], 'detail': [0.05, 0.105, -0.005, 0.05], 'range': [0, 1]}}


def post(ctx):
    m = ctx.monitor()
    t, f = np.array(m['forces']['time']), np.array(m['forces']['Fx'])
    w = t > 0.05
    t, f = t[w], f[w]
    # one damped swing about a mean value, fitted to the whole history
    from scipy.optimize import least_squares
    r = least_squares(lambda q: (q[0] + q[1] * np.exp(-q[3] * t) * np.cos(2 * np.pi * t / q[2] + q[4])) - f, [f.mean(), np.ptp(f) / 2, T, 0.1, 0.0], x_scale=[1, 1, 0.05, 0.1, 1])
    v = np.array(m['volume']['volume'])
    k = np.arange(0, len(t), max(1, len(t) // 300))
    return {'values': {'period': r.x[2], 'volume_change': np.abs(v - v[0]).max() / v[0]}, 'more': {'damping rate (1/s)': r.x[3]}, 'curves': {'F': {'x': t[k], 'y': f[k] - r.x[0]}}}


def figure(ax, res):
    import report as RP
    for i in range(0, 6):
        ax.axvline(i * T, color='k', lw=1, ls=':', label='theory: period' if i == 0 else None)
    for (v, k), q in res.items():
        RP.curve(ax, q, 'F', k, every=(0 if k == 'cut' else 12, 25))
    ax.set_xlabel('time (s)'), ax.set_ylabel('sideways force on the wall, less its mean (N)')
    ax.legend(frameon=False)
