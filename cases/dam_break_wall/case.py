"""A dam breaks and the water hits a wall with pressure sensors."""
import numpy as np

import more_shapes as M
import two_fluids as V

TITLE = 'Dam break against a wall'
ABOUT = '''A block of water 300 mm high is let go at one end of a tank, runs over the dry floor and slams into the wall at the other end. In the laboratory this was repeated a hundred
times, with pressure sensors in the wall: no two hits are the same, so there is a band and not one number.'''
VARIANTS = ['main', 'fine']
VARIANT_TEXT = {'main': 'the runs that are judged', 'fine': 'cells half as big, until the front has reached the wall (0.45 s); only its speed counts'}
MESH_TEXT = 'slice 1.61 m long and 0.6 m high; cells 5 mm, 2.5 mm along the floor and at the wall that is hit'
FIGURE = 'Pressure at the three upper sensors (15, 30 and 80 mm over the floor). Dotted: median of the highest pressures of 100 repeats.'
NOTES = '''The gate is not modelled: the water is simply let go. In the experiment the gate needs about 0.07 s to clear the way. The lowest sensor (3 mm) is shown but not judged: its peak scatters from 75 to 131 mbar
from one repeat to the next. No turbulence model.

**The first pair of runs was too short.** It ended at 0.9 s. The highest pressure at the uppermost sensor (80 mm) comes later, when the water that has run up the wall falls back (at about 1 s, as the paper says). That pair gave 19.4 mbar (cut cells) and 15.0 mbar (snapped) there, against 30.15 measured.
The runs now go to 1.3 s. The limits and the way the numbers are taken are as before.

**Do not count the pass at the top sensor.** Both runs put its highest pressure at 1.06 s, as the paper does. But in the runs this is a spike of about 5 milliseconds, at the same moment on all sensors, when the falling water closes over the air. Both fluids are
incompressible here, so nothing cushions that blow. Its height is chance: 31 mbar with cut cells (a pass) and 45 snapped (a miss), on meshes that hardly differ. Without the spike the sensor would show 20 and 23 mbar, both too low (30 measured).

**The first hit is right.** The two lower sensors peak within 3 and 7 % of the median with cut cells, and within 5 and 11 % snapped. (At 30 mm on the snapped mesh the spike is a little higher than the first hit: 45.9 against 38.7 mbar. The table shows the higher one, as was laid down.)

**The front is 11 % too fast on both meshes**, just outside the limit. It is not the cells: with cells half as big the speed is the same (1.732 and 1.736). The gate that is left out is a possible reason: in the laboratory it is pulled up in finite time and holds the water back at first. Other laboratories, listed in the same paper, measured from 1.14 to 1.74 for the same number.'''
H, L, W, TOP, G = 0.3, 0.6, 1.61, 0.6, 9.81
SENSORS = {'s1': 0.003, 's2': 0.015, 's3': 0.030, 's4': 0.080}
MEDIAN = {'s1': 91.44, 's2': 57.49, 's3': 43.76, 's4': 30.15}
END = 1.3


def spec(variant, kind):
    f = 0.5 if variant == 'fine' else 1
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                    # noqa: E731
    rows = [dict(kind='start', x=0, y=0, patch='floor'), line(W, 0, 'floor'), line(W, TOP, 'wall'), line(0, TOP, 'top'), line(0, 0, 'behind')]
    box = lambda size, x0, x1, y1: {'type': 'box', 'cellSize': size, 'centre': [(x0 + x1) / 2, y1 / 2, 0.01], 'lengthX': x1 - x0, 'lengthY': y1, 'lengthZ': 0.2}   # noqa: E731
    return {'form': 'flat', 'flatten': {'thickness': 0.005}, 'ops': [['add_outline', dict(rows=rows, thickness=0.02)]], 'types': dict(M.SIDES, floor='wall', wall='wall', behind='wall', top='patch'),
            'mesh': {'maxCellSize': 0.005 * f, 'objectRefinements': {'floor': box(0.0025 * f, L, W, 0.06), 'hit': box(0.0025 * f, W - 0.1, W, 0.3)}},
            'cores': 4, 'threads': 4, 'limitMinutes': 75,
            'setup': V.base(997.0, 8.873e-4, 1.18, 1.85e-5, 0.072, [0, -G, 0]) + [('boundaries.top.role', 'atmosphere'), ('initial.fill', 'none')] + V.region(1, 'box', 'phase1', min=[-1, -1, -1], max=[L, H, 1]) +
                     [('run.endTime', 0.45 if variant == 'fine' else END), ('run.deltaT', 1e-4), ('run.maxCo', 0.5), ('run.surfaceStep', 'given'), ('run.maxDeltaT', 1e-3), ('run.writeInterval', 0.02)],
            'monitors': [{'kind': 'probe', 'name': n, 'point': [W - 0.001, y, 0.0025], 'field': 'p'} for n, y in SENSORS.items()],
            'view': {'field': 'U', 'whole': [0, W, 0, TOP], 'detail': [W - 0.12, W, 0, 0.1], 'contour': 'alpha.water', 'time': '0.4' if variant == 'fine' else '0.6'}}


def post(ctx):
    c, _ = ctx.cells()
    t, front = [], []
    for s in ctx.times:
        a = ctx.field(s, 'alpha.water') > 0.5
        t.append(float(s)), front.append(c[a, 0].max())
    t, front = np.array(t), np.array(front)
    unit = np.sqrt(H / G)
    k = (t > unit) & (front < W - 0.05)                                            # as in the paper: from one unit of time on, until it is at the wall
    speed = np.polyfit(t[k], front[k], 1)[0] / np.sqrt(G * H)
    out, curves = {'front_speed': float(speed)}, {}
    more = {}
    for n in SENSORS:
        q = ctx.mon(n)
        top = 0.01 * float(q[:, 1].max())
        if n == 's1':
            more['highest pressure at the lowest sensor, 3 mm (mbar; median of the experiment 91, band 75 to 131)'] = top
        else:
            out['peak_' + n] = top
        more['time of the highest pressure at %s (s)' % n] = float(q[np.argmax(q[:, 1]), 0])
        i = np.unique(np.linspace(0, len(q) - 1, 1500).astype(int))
        curves[n] = {'x': q[i, 0], 'y': 0.01 * q[i, 1]}
    return {'values': out, 'more': more, 'curves': curves}


def figure(ax, res):
    import report as RP
    for (v, k), q in res.items():
        if v == 'fine':
            continue
        for i, n in enumerate(('s2', 's3', 's4')):
            RP.curve(ax, q, n, k, every=(0, 10 ** 6), marker=None, color='C%d' % i, lw=0.9, alpha=1 if k == 'cut' else 0.5, label='%s, %g mm' % ('cut cells' if k == 'cut' else 'snapped', 1000 * SENSORS[n]))
    for i, n in enumerate(('s2', 's3', 's4')):
        ax.axhline(MEDIAN[n], color='C%d' % i, lw=1, ls=':')
    ax.set_xlim(0.3, END), ax.set_ylim(-5, 90), ax.set_xlabel('time (s)'), ax.set_ylabel('pressure (mbar)')
    ax.legend(frameon=False, ncol=2)
