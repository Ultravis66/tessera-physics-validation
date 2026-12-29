"""A bed of glass beads blown up by air."""
import numpy as np

import more_shapes as M

TITLE = 'Fluidised bed of glass beads'
ABOUT = '''Air is blown from below through a heap of glass beads. Above a certain speed the heap behaves like boiling water: gas bubbles rise, burst and stir it. The measured
number is how high the beads are on average, at three air speeds.'''
VARIANTS = ['u125', 'u150']                        # u200 was stopped, see the notes
VARIANT_TEXT = {'u125': 'air speed 1.56 m/s (1.25 times what lifts the beads)', 'u150': 'air speed 1.88 m/s (1.5 times)', 'u200': 'air speed 2.50 m/s (2 times)'}
MESH_TEXT = 'slice 150 mm wide and 700 mm high; cells 5 mm (2 bead diameters)'
NOTES = '''**Not a validation, although the heights come out near the measured ones: this bed does not bubble.** Real beads of this size boil: bubbles rise, burst and make the height go up and down. In all runs here the air
only lifts the heap into an even, thinner bed that then stands still; its mean height goes up and down by less than 0.1 mm (standard deviation). So the runs are shown for information and count neither as pass nor as miss. At the lower speed the height agrees within
3 % for the wrong reason; at the higher one it is 13 to 15 % too low, just inside the 15 % that were allowed.
The third speed, 2.5 m/s, was stopped after 4 s (snapped) and 1.6 s (cut cells) to save time: also an even bed, 38 % beads, no bubbles, 143 mm high and still sinking (measured 135 mm).
Why is not proven. Candidates: the start is perfectly even and nothing disturbs it, as the holes of a real floor would; and with beads that lose little speed when they hit each other (restitution 0.97) this kind of model tends to give few
bubbles or none (from memory, not looked up). Next to try: an uneven start, cells of one bead diameter, or beads followed one by one.
Solver and memory are fine: 40 000 steps and more without growth.
Two-fluid model: the beads are treated as a second fluid with granular pressure, not one by one. With 60 beads across the bed this is at the edge of what such a model can do.
The camera of the experiment could not see the lowest 13 mm, so the mean height counts only beads above 13 mm, here too. The domain is a plain box.'''
FIGURE = 'Mean height of the beads over time. Dashed: measured means.'
SPEED, REF = {'u125': 1.5625, 'u150': 1.875, 'u200': 2.5}, {'u125': 92, 'u150': 114, 'u200': 135}
DB, RHOB, N = 2.49e-3, 2526.0, 24750
FILL = 0.55
HEAP = N * np.pi / 6 * DB ** 3 / (0.15 * 0.015) / FILL
END, FROM = 20.0, 5.0


def spec(variant, kind):
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                    # noqa: E731
    rows = [dict(kind='start', x=0, y=0, patch='plate'), line(0.15, 0, 'plate'), line(0.15, 0.7, 'wall'), line(0, 0.7, 'top'), line(0, 0, 'wall')]
    e = 'px.euler.'
    p1 = e + 'phases.r1.'
    s = lambda path, value: ('solve/set', {'path': path, 'value': value})                  # noqa: E731
    u = SPEED[variant]
    return {'form': 'flat', 'flatten': {'thickness': 0.005}, 'ops': [['add_outline', dict(rows=rows, thickness=0.02)]], 'types': dict(M.SIDES, wall='wall', plate='patch', top='patch'),
            'mesh': {'maxCellSize': 0.005}, 'info': True, 'cores': 2, 'threads': 2, 'limitMinutes': 90,
            'setup': [('physics.flow', 'euler'), ('physics.time', 'transient')],
            'requests': [('solve/physics', {'module': 'euler', 'action': 'preset_bed'}), s(e + 'gravity', [0, -9.81, 0]), s(e + 'level', HEAP), s(p1 + 'd', DB), s(p1 + 'rho', RHOB), s(p1 + 'alpha', FILL), s(p1 + 'e', 0.97),
                         s(e + 'phases.r2.turbulence', 'laminar'), s(e + 'phases.r2.mu', 1.8e-5), s('initial.p', 101325.0), s(p1 + 'T', 293.15), s(e + 'phases.r2.T', 293.15),
                         s('boundaries.plate.role', 'sparger'), s('boundaries.plate.by', 'superficial'), s('boundaries.plate.superficial', u), s('boundaries.top.role', 'phaseOutlet'), s('boundaries.top.p', 101325.0),
                         s('boundaries.wall.restitution', 0.97), s('run.endTime', END), s('run.deltaT', 1e-4), s('run.maxCo', 0.5), s(e + 'maxDeltaT', 5e-4), s('run.writeInterval', 0.05)],
            'view': {'field': 'alpha.particles', 'label': 'share of the volume taken by beads', 'unit': '-', 'cmap': 'magma', 'range': [0, 0.6], 'whole': [0, 0.15, 0, 0.35], 'detail': [0, 0.15, 0, 0.15],
                     'time': '12'}}


def post(ctx):
    c, vol = ctx.cells()
    t = np.array([float(x) for x in ctx.times if float(x) > 0])
    seen = c[:, 1] > 0.013
    h, mass = [], []
    for x in ctx.times:
        if float(x) > 0:
            w = ctx.field(x, 'alpha.particles') * vol
            h.append((w[seen] * c[seen, 1]).sum() / w[seen].sum())
            mass.append(w.sum())
    h = 1000 * np.array(h)
    m = t >= FROM
    return {'values': {'mean_height': float(h[m].mean())}, 'more': {'the height goes up and down by (standard deviation, mm)': float(h[m].std()), 'change of the amount of beads (%)': 100 * (mass[-1] / mass[0] - 1)},
            'curves': {'h': {'x': t, 'y': h}}}


def figure(ax, res):
    import report as RP
    for (v, k), q in res.items():
        RP.curve(ax, q, 'h', k, every=(0, 10 ** 6), marker=None, color='C%d' % VARIANTS.index(v), alpha=1 if k == 'cut' else 0.5, lw=0.8,
                 label='%s, %.2f m/s' % ('cut cells' if k == 'cut' else 'snapped', SPEED[v]))
    for v in VARIANTS:
        ax.axhline(REF[v], color='C%d' % VARIANTS.index(v), lw=2, ls='--')
    ax.set_xlabel('time (s)'), ax.set_ylabel('mean height of the beads (mm)')
    ax.legend(frameon=False, fontsize=7, ncol=3)
