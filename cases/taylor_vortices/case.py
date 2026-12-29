"""Growth and decay of Taylor vortices between two cylinders."""
import math

import numpy as np

TITLE = 'Taylor vortices: doughnuts between two cylinders'
ABOUT = '''Liquid between two cylinders, the inner one turning. Up to a certain speed the liquid just goes round. A little faster and it breaks up by itself into rings stacked like
doughnuts. The speed at which this starts, and how fast the rings grow or die away beside it, are known from exact theory.'''
VARIANTS = ['main']
MESH_TEXT = 'full ring, radii 10 and 20 mm, 20 mm high; cells 0.5 mm (20 across the gap), no wall layers'
NOTES = '''The rates are slopes of a straight line through the logarithm of the ring motion (Re 80: 2 to 8 s; Re 60: 11 to 18 s). On cut cells the growth settles at 4.35 and stays there. On the
snapped mesh it never settles: it falls from 5.6 to 4.4 during the growth, and from 3.1 to 2.4 during the decay, so its mean passes but is no clean measurement of the rate.
The likely reason, not proven: its layers of cells bend near the walls and push a little ring motion of their own, on top of the one that grows and dies.

**The pictures of these runs stand on their head:** their vertical axis is minus z, though it says z. This does not touch the numbers. The view is corrected for the next run; the fields of these runs are deleted, so they could not be drawn again.'''
FIGURE = 'Size of the ring motion over time; black: slopes of the exact theory. The inner cylinder turns at Re 80 for 8 s, then at Re 60.'
RI, RO, H, NU = 0.01, 0.02, 0.02, 1e-5
D = RO - RI
T1, T2 = 8.0, 18.0
RATE = NU / D ** 2


def rpm(re):
    return re * NU / D / RI * 30 / math.pi


def spec(variant, kind):
    om = 80 * NU / D / RI
    a, b = -om * RI ** 2 / (RO ** 2 - RI ** 2), om * RI ** 2 * RO ** 2 / (RO ** 2 - RI ** 2)
    turn = '(%.10g + %.10g/(x^2+y^2))' % (a, b)
    start = '-y*%s, x*%s, %.6g*sin(pi*z/%g)*sin(2*pi*(sqrt(x^2+y^2)-%g)/%g)' % (turn, turn, 1e-3 * om * RI, D, RI, D)
    ring = [dict(kind='circle', x=0, y=0, r=RO, patch='outer'), dict(kind='circle', x=0, y=0, r=RI, patch='inner')]
    return {'ops': [['add_outline', dict(rows=ring, thickness=H, segments=256)]], 'types': {'back': 'symmetryPlane', 'front': 'symmetryPlane', 'inner': 'wall', 'outer': 'wall'},
            'mesh': {'maxCellSize': 0.0005}, 'cores': 14, 'threads': 14, 'limitMinutes': 40,
            'setup': [('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.rho', 1000.0), ('physics.mu', 1000 * NU), ('boundaries.inner.motion', 'rotating'),
                      ('boundaries.inner.axis', [0, 0, 1]), ('boundaries.inner.rpm', rpm(80)), ('numerics.timeScheme', 'backward'), ('numerics.accuracy', 'accurate'),
                      ('monitors.forcePatches', ['inner']), ('run.endTime', T1), ('run.deltaT', 0.004), ('run.adjustTimeStep', False), ('run.writeInterval', 0.5)],
            'requests': [('solve/extra', {'action': 'add', 'item': {'start': 'formula', 'field': 'U', 'text': start}})],
            'second': {'fromResult': True, 'setup': [('boundaries.inner.rpm', rpm(60)), ('run.endTime', T2 - T1)]},
            'view': {'field': 'U:z', 'label': 'speed upwards', 'factor': 1000, 'unit': 'mm/s', 'cmap': 'RdBu_r', 'normal': [0, -1, 0], 'u': [1, 0, 0], 'origin': [0, 0, 0.01], 'times': [('%g' % T1, 'after 8 s at Re 80')],
                     'whole': [-0.021, 0.021, -0.02, 0.0], 'detail': [0.0095, 0.0205, -0.0205, -0.0095]}}


def post(ctx):
    c, vol = ctx.cells()
    r = np.hypot(c[:, 0], c[:, 1])
    wave = np.sin(np.pi * c[:, 2] / D) * np.sin(2 * np.pi * (r - RI) / D) * vol
    size = (wave * np.sin(np.pi * c[:, 2] / D) * np.sin(2 * np.pi * (r - RI) / D)).sum()
    t, a = [], []
    for c, start in ((ctx, 0.0), (ctx.second, T1)):                     # Re 80, then from its result Re 60
        for s in c.times:
            if float(s) > 0:
                t.append(start + float(s))
                a.append((c.field(s, 'U')[:, 2] * wave).sum() / size)
    t, a = np.array(t), np.array(a)
    fit = lambda lo, hi: np.polyfit(t[(t >= lo) & (t <= hi)], np.log(np.abs(a[(t >= lo) & (t <= hi)])), 1)[0] / RATE        # noqa: E731
    up, down = fit(2.0, T1), fit(T1 + 3, T2)
    return {'values': {'critical_Re': 60 + 20 * -down / (up - down), 'growth_rate_Re80': up, 'growth_rate_Re60': down}, 'curves': {'a': {'x': t, 'y': np.abs(a) * 1000}}}


def figure(ax, res):
    import report as RP
    for (v, k), q in res.items():
        RP.curve(ax, q, 'a', k, every=(0 if k == 'cut' else 1, 2))
        x, y = np.array(q['curves']['a']['x']), np.array(q['curves']['a']['y'])
        if k == 'snapped' or len(res) == 1:
            for lo, hi, g in ((2, T1, 4.6792), (T1 + 3, T2, -3.1846)):
                s = np.array([lo, hi])
                ax.plot(s, 1.35 * np.interp(lo, x, y) * np.exp(g * RATE * (s - lo)), 'k-', lw=1.2, label='slope of the exact theory' if lo == 2 else None)
    ax.set_yscale('log'), ax.set_xlabel('time (s)'), ax.set_ylabel('speed of the ring motion (mm/s)')
    ax.legend(frameon=False)
