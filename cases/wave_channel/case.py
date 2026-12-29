"""A regular wave running down a channel into a beach."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Regular wave in a channel'
ABOUT = '''A wave maker sends waves of 1.2 s and 40 mm height into 0.4 m of still water. At the far end a beach takes them out. Linear theory gives their length for this period and depth; the height should stay what the wave maker made.
Six gauges between 3 and 5 m measure both.'''
VARIANTS = ['main']
MESH_TEXT = 'slice one cell thick, 8 m long and 0.6 m high, cells 25 mm, 6.25 mm round the surface'
BOUNDARIES = 'inlet: wave inlet (Stokes 2nd order, 1.2 s, 40 mm); far end: wall behind a beach of 2 m; bottom: wall; top: open to the air'
NUMERICS = 'transient, water and air (GUI "Free surface"), laminar'
NOTES = '''The length comes from the phase between six gauges from 3 to 4.8 m, fitted over the last three periods (8.4 to 12 s), and the height from the gauge at 4 m over the same time.
There are only 6.4 cells over the height of the wave; the GUI warns of it and asks for 10 or more. The wave is 2 to 3 % lower than it was sent in. From gauge to gauge the height goes up and down by 1 to 1.4 mm; a weak wave thrown back by the beach would do that, but it was not measured apart.
The length is 0.5 to 0.6 % longer than linear theory. A wave of this height is a little longer than linear theory says, so not all of that is an error of the run; how much was not worked out.
**The water stands higher than the still level in the figure.** Waves carry a little water with them, and this channel is closed at the far end: theory (g a^2 / 2c) gives a rise of 1.8 mm in 12 s, the runs give 1.9 (cut cells) and 1.8 mm (snapped).
**A fault of Tessera that this case brought up, mended since.** In the first run with cut cells the water started 2.1 mm too high: the start level was filled in whole cells, and there the level of 0.4 m runs through a row of cells. Now a cell that the level cuts takes its share of the water, and both meshes start at 0.4000 m. The runs shown are the repeated ones; the wave with cut cells changed a little (height -3.2 % instead of -3.7 %, length +0.6 % instead of +0.7 %).'''
FIGURE = 'Height of the surface over still water at the gauge 4 m from the inlet; black: linear theory with the same height, shifted to the same phase.'
L, H, D, T, A, LAM = 8.0, 0.6, 0.4, 1.2, 0.04, 1.936248
X = [3.0, 3.4, 3.8, 4.0, 4.4, 4.8]


def spec(variant, kind):
    g = 'px.surface.gauges.'
    gauges = [q for i, x in enumerate(X, 1) for q in (('+surface.gauges', 'gauge'), (g + 'r%d.name' % i, 'x%d' % round(100 * x)), (g + 'r%d.point' % i, [x + 0.003, 0.41, 0.0125]))]
    w = 'px.waves.waves.r1.'
    return {'form': 'flat', 'flatten': {'thickness': 0.025}, 'ops': [G.box([0, 0, 0], [L, H, 0.1], ['inlet', 'outlet', 'bottom', 'top', 'back', 'front'])],
            'types': dict(M.SIDES, inlet='patch', outlet='wall', bottom='wall', top='patch'),
            'mesh': {'maxCellSize': 0.025, 'objectRefinements': {'surface': {'type': 'box', 'cellSize': 0.00625, 'centre': [L / 2, D, 0.05], 'lengthX': L + 0.2, 'lengthY': 0.09, 'lengthZ': 0.3}}}, 'cores': 3, 'threads': 2, 'limitMinutes': 60,
            'setup': [('physics.flow', 'vof'), ('physics.gravity', [0, -9.81, 0]), ('physics.turbulence', 'laminar'), ('px.waves.on', True), (w + 'kind', 'Stokes2'), (w + 'height', A), (w + 'given', 'period'), (w + 'period', T), (w + 'phase', 90.0),
                      ('px.waves.direction', [1, 0, 0]), ('px.waves.start', 'still'), ('px.waves.end', 'damping'), ('px.waves.endLength', 2.0),
                      ('boundaries.inlet.role', 'waveInlet'), ('boundaries.top.role', 'atmosphere'), ('initial.fill', 'level'), ('initial.fillLevel', D), ('initial.U', [0, 0, 0])] + gauges
                     + [('run.endTime', 12.0), ('run.writeInterval', 1.0)],
            'view': {'field': 'alpha.water', 'label': 'share of water', 'unit': '-', 'whole': [2.0, 6.0, 0.3, 0.5], 'detail': [3.9, 4.1, 0.33, 0.47], 'range': [0, 1], 'ticks': 3}}


def post(ctx):
    m = next(q for q in ctx.monitor()['custom'] if q['id'] == 'surfaceHeight')['series']
    w = 2 * np.pi / T
    phase, height, curve = [], [], None
    for x, s in zip(X, m):
        t, y = np.array(s['time']), np.array(s['y'])
        use = t >= t[-1] - 3 * T
        t, y = t[use], y[use]
        # least squares over three whole periods: mean, first and second harmonic
        B = np.stack([np.ones_like(t), np.cos(w * t), np.sin(w * t), np.cos(2 * w * t), np.sin(2 * w * t)], 1)
        c = np.linalg.lstsq(B, y, rcond=None)[0]
        phase.append(np.arctan2(c[2], c[1]))
        height.append(np.mean([y[(t >= t[0] + i * T) & (t < t[0] + (i + 1) * T)].max() - y[(t >= t[0] + i * T) & (t < t[0] + (i + 1) * T)].min() for i in range(3)]))
        if x == 4.0:
            t0 = t[0]
            curve = {'x': t, 'y': (y - D) * 1000, 'fit': A / 2 * 1000 * np.cos(w * t - phase[-1])}
    k = np.polyfit(X, np.unwrap(np.array(phase)), 1)[0]
    return {'values': {'wavelength': 2 * np.pi / abs(k), 'height_at_4m': height[X.index(4.0)]}, 'more': {'height at the gauges from 3 to 4.8 m (mm)': ', '.join('%.1f' % (1000 * h) for h in height), 'fitted over (s)': '%.1f to %.1f' % (t0, t0 + 3 * T)},
            'curves': {'eta': {'x': curve['x'], 'y': curve['y']}, 'theory': {'x': curve['x'], 'y': curve['fit']}}}


def figure(ax, res):
    import report as RP
    q = res.get(('main', 'snapped')) or next(iter(res.values()))
    RP.reference(ax, q['curves']['theory']['x'], q['curves']['theory']['y'], label='linear theory')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'eta', k, marker=None, lw=1.3)
    ax.set_xlabel('time (s)'), ax.set_ylabel('surface over still water (mm)')
    ax.legend(frameon=False, loc='upper right')
