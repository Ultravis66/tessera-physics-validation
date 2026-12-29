"""Standing waves behind a wing under water."""
import math

import numpy as np

import more_shapes as M
import two_fluids as V

TITLE = 'Waves behind an underwater wing'
ABOUT = '''A small wing moves along under calm water and never touches the surface. Still it pulls a train of waves behind it that stand still as seen from the wing. How long
these waves are depends on the speed only.'''
VARIANTS = ['main']
MESH_TEXT = 'NACA 0012 of 203 mm chord at 5 degrees, 0.21 m under the surface, 0.175 m above the floor; cells 2.5 mm at the water line, 1.25 mm at the wing, no wall layers'
FIGURE = 'Height of the water behind the wing (nose of the wing at 0), mean over the last 4 s.'
NOTES = '''**The water in the tank swings to and fro.** The flow starts at full speed, and that sets off a long wave of about 20 mm between the two ends. It repeats every 4 s and does not die away within the 10 s of the run.
The waves of the wing (about 13 mm at the first crest) sit on top of it and stand still.

The evaluation was changed after the first result. At first the mean was to be taken over the last 3 s of 12 s. The run with cut cells stopped at 10 s, so only the moments between 9 and 10 s went into it, a quarter of a swing, and gave 2.012 chords. Now it is taken over the last eight half seconds,
one whole swing, so that the long wave cancels out. Both numbers lie within the tolerance. The runs were planned for 12 s; the one with cut cells reached its time limit at 10 s, so 10 s is now the end for both.

Only the length of the waves is judged, not their height.

The snapped mesh has a few very small cells at the sharp tail of the wing. With the time step limit of the cut cells (Courant number 0.9) it would have needed more than 3 hours, so it runs with a limit of 3, which gives about the same time step as with cut cells.
The limit for the water line is separate and the same for both.'''
C, U, LEVEL, FLOOR, ANGLE = 0.203, 0.80, 0.0, 0.86, 5.0
H = 1.034 * C                                              # depth of the middle of the wing
END = 10.0


def naca(n=80):
    x = 0.5 * (1 - np.cos(np.linspace(0, np.pi, n + 1)))
    y = 0.6 * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x ** 2 + 0.2843 * x ** 3 - 0.1036 * x ** 4)
    p = np.r_[np.c_[x, y][::-1], np.c_[x, -y][1:-1]] * C                                   # from the tail over the top to the nose and back below
    a, m = math.radians(-ANGLE), np.array([C / 2, 0])
    return (p - m) @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + [C / 2, -H]


def spec(variant, kind):
    low = -H - FLOOR * C
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                    # noqa: E731
    rows = [dict(kind='start', x=-1.0, y=low, patch='floor'), line(3.4, low, 'floor'), line(3.4, 0.2, 'outlet'), line(-1.0, 0.2, 'air'), line(-1.0, low, 'inlet')]
    q = naca()
    rows += [dict(kind='start', x=q[0][0], y=q[0][1], patch='wing')] + [line(x, y, 'wing') for x, y in list(q[1:]) + [q[0]]]
    box = lambda size, x0, x1, y0, y1: {'type': 'box', 'cellSize': size, 'centre': [(x0 + x1) / 2, (y0 + y1) / 2, 0.02], 'lengthX': x1 - x0, 'lengthY': y1 - y0, 'lengthZ': 0.2}   # noqa: E731
    return {'form': 'flat', 'flatten': {'thickness': 0.01}, 'ops': [['add_outline', dict(rows=rows, thickness=0.04)]], 'types': dict(M.SIDES, floor='wall', wing='wall', inlet='patch', outlet='patch', air='patch'),
            'mesh': {'maxCellSize': 0.01, 'localRefinement': {'wing': {'cellSize': 0.00125, 'refinementThickness': 0.006}},
                     'objectRefinements': {'line': box(0.0025, -0.3, 2.0, -0.03, 0.03), 'line2': box(0.005, -1.1, 3.5, -0.04, 0.04), 'wing': box(0.005, -0.1, 0.5, -0.32, 0.0)}},
            'cores': 14, 'threads': 14, 'limitMinutes': 75,
            'setup': V.base(1000.0, 1.0e-3, 1.2, 1.8e-5, 0.07, [0, -9.81, 0]) + [('physics.turbulence', 'kOmegaSST'), ('initial.fill', 'level'), ('initial.fillLevel', LEVEL), ('initial.U', [U, 0, 0]), ('initial.intensity', 0.01),
                     ('px.waves.on', True), ('px.waves.current', [U, 0, 0]), ('px.waves.end', 'damping'), ('px.waves.endLength', 1.2),
                     ('boundaries.inlet.role', 'waveInlet'), ('boundaries.outlet.role', 'channelOutlet'), ('boundaries.outlet.outlet', 'mean'), ('boundaries.outlet.speed', U), ('boundaries.air.role', 'atmosphere'),
                     ('boundaries.floor.motion', 'moving'), ('boundaries.floor.velocity', [U, 0, 0]), ('monitors.forcePatches', ['wing']),
                     ('run.endTime', END), ('run.deltaT', 0.0005), ('run.maxCo', 0.9 if kind == 'cut' else 3), ('run.surfaceStep', 'given'), ('run.maxDeltaT', 0.002), ('run.writeInterval', 0.5)],
            'view': {'field': 'U', 'whole': [-0.3, 2.0, -0.38, 0.12], 'detail': [-0.05, 0.4, -0.3, 0.05], 'contour': 'alpha.water', 'range': [0, 1.2]}}


def middle(ctx):
    b = ctx.data.grid.GetBounds()
    return 0.5 * (b[4] + b[5])


def water(ctx, t, x):
    y = np.arange(-0.05, 0.05, 0.00125) + 0.000625
    X, Y = np.meshgrid(x, y, indexing='ij')
    a = np.asarray(ctx.at_time(t).probe('alpha.water', np.stack([X, Y, 0 * X + middle(ctx)], -1).reshape(-1, 3)), float).reshape(X.shape)
    return -0.05 + a.sum(1) * 0.00125


def post(ctx):
    x = np.arange(-0.3, 1.9, 0.005)
    late = [t for t in ctx.times if (2 * float(t)).is_integer()][-8:]                      # one full swing of the tank (4 s), saved every half second
    all_ = np.array([water(ctx, t, x) for t in late])
    y = np.convolve(np.pad(all_.mean(0), 2, 'edge'), np.ones(5) / 5, 'valid')

    def turns(s):                                                                       # highest (or lowest) points behind the wing, through three points
        i = [k for k in range(8, len(x) - 8) if x[k] > 0.05 and s * y[k] == max(s * y[k - 8:k + 9])]
        out = []
        for k in i:
            c = np.polyfit(x[k - 4:k + 5], y[k - 4:k + 5], 2)
            out.append((-c[1] / (2 * c[0]), y[k]))
        return out
    up, down = turns(1), turns(-1)
    lengths = [b[0] - a[0] for q in (up, down) for a, b in zip(q[:1], q[1:2])]
    return {'values': {'wave_length_over_chord': float(np.mean(lengths)) / C},
            'more': {'first trough (mm)': down[0][1] * 1000, 'first crest behind it (mm)': next(q[1] for q in up if q[0] > down[0][0]) * 1000, 'the height still changes by (largest, mm)': float(np.ptp(all_, 0).max()) * 1000},
            'curves': {'y': {'x': x, 'y': y * 1000}}}


def figure(ax, res):
    import report as RP
    for (v, k), q in res.items():
        RP.curve(ax, q, 'y', k)
    ax.set_xlabel('distance from the nose of the wing (m)'), ax.set_ylabel('height of the water (mm)')
    ax.legend(frameon=False)
