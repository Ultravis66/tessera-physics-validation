"""Bubbles that merge at a constant rate (population balance)."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Bubbles that merge'
ABOUT = '''A closed box holds water with a thousand million bubbles of 0.1 mm in each cubic metre. Any two of them merge with the same probability, so their number falls as Smoluchowski worked out in 1916: to half after 20 s.
Nothing flows and nothing depends on the place; the case tests the size groups of the population balance and their time steps.'''
VARIANTS = ['main']
MESH_TEXT = 'box of 100 mm, cells 20 mm'
BOUNDARIES = 'closed all round; no gravity'
NUMERICS = 'transient, step 0.05 s, flow "Several phases" (two fluids), 25 bubble sizes from 0.1 to 0.4 mm, merging rate 1e-10 m3/s, no breaking'
NOTES = ''
FIGURE = 'Number of bubbles over the number at the start; black: exact.'
D0, N0, RATE, GROUPS, DMAX = 1e-4, 1e9, 1e-10, 25, 4e-4
ALPHA = N0 * math.pi / 6 * D0**3


def spec(variant, kind):
    e, p = 'px.euler.', 'px.euler.phases.r1.'
    return {'form': '3D', 'ops': [G.box([0, 0, 0], [0.1, 0.1, 0.1], ['wall'] * 6)], 'types': {'wall': 'wall'}, 'mesh': {'maxCellSize': 0.02}, 'cores': 1, 'threads': 2, 'limitMinutes': 15,
            'setup': [('physics.flow', 'euler'), (e + 'gravity', [0.0, 0.0, 0.0]), (p + 'size', 'population'), (p + 'd', D0), (p + 'groups', GROUPS), (p + 'dMin', D0), (p + 'dMax', DMAX), (p + 'spread', 0.0),
                      (p + 'coalescence', 'constant'), (p + 'coalescenceRate', RATE), (p + 'breakup', 'none'), (e + 'fill', 'uniform'), (p + 'alpha', ALPHA), ('px.euler.phases.r2.alpha', 1 - ALPHA),
                      ('initial.U', [0, 0, 0]), ('run.endTime', 20.0), ('run.deltaT', 0.05), ('run.adjustTimeStep', False), ('run.writeInterval', 2.0)],
            'view': {'field': 'alpha.air', 'label': 'share of the bubbles', 'unit': '-', 'normal': [0, 0, 1], 'whole': [0, 0.1, 0, 0.1], 'detail': [0, 0.1, 0, 0.1]}}


def post(ctx):
    _, vol = ctx.cells()
    v = [math.pi / 6 * (D0 * (DMAX / D0) ** (i / (GROUPS - 1.0)))**3 for i in range(GROUPS)]
    t, n, share = [], [], []
    for name in ctx.times:
        a = ctx.field(name, 'alpha.air')
        f = [ctx.field(name, 'f%d.air' % i) if float(name) > 0 or i == 0 else 0 * a for i in range(GROUPS)]       # (at the start only the first size is there; the others are 0)
        t.append(float(name))
        n.append(float((sum(a * x / y for x, y in zip(f, v)) * vol).sum() / vol.sum()))
        share.append(float((a * vol).sum() / vol.sum()))
    n = np.array(n)
    return {'values': {'N/N0(20 s)': n[-1] / n[0]}, 'more': {'bubbles per m3 at the start': '%.4g' % n[0], 'volume of the bubbles at the end over the start': '%.6f' % (share[-1] / share[0])},
            'curves': {'N': {'x': np.array(t), 'y': n / n[0]}}}


def figure(ax, res):
    import report as RP
    t = np.linspace(0, 20, 100)
    RP.reference(ax, t, 1 / (1 + RATE * N0 * t / 2), label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'N', k, ls='none', every=1)
    ax.set_xlabel('time (s)'), ax.set_ylabel('bubbles left, share')
    ax.legend(frameon=False)
