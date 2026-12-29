"""Two gases that spread into each other in a closed tube."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Two gases mixing in a closed tube'
ABOUT = '''The left half of a closed tube holds gas A, the right half gas B. Both have the same weight and the same properties, so nothing flows and the gases only spread into each other by diffusion.
The share of A at any place and time is a known series.'''
VARIANTS = ['main']
MESH_TEXT = 'tube of 20 mm diameter and 100 mm length, cells 1 mm, no wall layers'
BOUNDARIES = 'all walls closed, no heat through them'
NUMERICS = 'transient, step 0.05 s, flow "Gas mixture" with two gases of own values, diffusion coefficient 2e-5 m2/s for each'
NOTES = ''
FIGURE = 'Share of gas A along the tube after 10, 30 and 60 s; black: exact.'
R, L, D, TIMES = 0.01, 0.1, 2e-5, (10, 30, 60)


def spec(variant, kind):
    setup = [('physics.flow', 'species'), ('physics.turbulence', 'laminar'), ('physics.time', 'transient'), ('initial.T', 300.0), ('initial.U', [0, 0, 0])]
    setup += [('+species.gases', 'own'), ('+species.gases', 'own')] + [('-species.gases', r) for r in ('r1', 'r2', 'r3')]
    setup += [('px.species.diffusion', 'fickian')]
    for row, name in (('r4', 'A'), ('r5', 'B')):
        setup += [('px.species.gases.%s.%s' % (row, k), v) for k, v in (('name', name), ('W', 28.0), ('Cp', 1005.0), ('mu', 1.8e-5), ('hf', 0.0), ('D', D))]
    setup += [('px.species.main', 'B'), ('px.species.mix', 'B 1'), ('+species.zones', 'zone'), ('px.species.zones.r1.shape', 'box'), ('px.species.zones.r1.min', [-1.0, -1.0, -1.0]),
              ('px.species.zones.r1.max', [L / 2, 1.0, 1.0]), ('px.species.zones.r1.mix', 'A 1'), ('px.species.zones.r1.T', 300.0),
              ('run.endTime', 60.0), ('run.deltaT', 0.05), ('run.adjustTimeStep', False), ('run.writeInterval', 10.0)]
    return {'form': '3D', 'ops': G.tube_closed(R, L), 'types': {'wall': 'wall', 'endLeft': 'wall', 'endRight': 'wall'}, 'mesh': {'maxCellSize': 0.001},
            'cores': 3, 'threads': 2, 'limitMinutes': 20, 'setup': setup,
            'view': {'field': 'A', 'label': 'share of gas A', 'unit': '-', 'normal': [0, 0, 1], 'whole': [0, L, -R, R], 'meshNormal': [1, 0, 0], 'detail': [0.002, 0.0102, 0.002, 0.0102], 'range': [0, 1]}}


def exact(x, t):
    k = np.arange(200)
    n = 2 * k + 1
    return 0.5 + 2 / math.pi * sum((-1.0)**j / m * np.cos(m * math.pi * np.asarray(x) / L) * math.exp(-(m * math.pi / L)**2 * D * t) for j, m in zip(k, n))


def post(ctx):
    c, _ = ctx.cells()
    out, err = {}, []
    for t in TIMES:
        name = next(x for x in ctx.times if abs(float(x) - t) < 1e-6)
        y = ctx.field(name, 'A')
        x = np.linspace(0.0005, L - 0.0005, 100)
        bins = np.clip(np.digitize(c[:, 0], np.linspace(0, L, 101)) - 1, 0, 99)
        mean = np.array([y[bins == i].mean() if (bins == i).any() else np.nan for i in range(100)])
        ok = np.isfinite(mean)
        err += list(mean[ok] - exact(x[ok], t))
        out['t%d' % t] = {'x': x[ok] * 1000, 'y': mean[ok]}
    _, wall = ctx.patch_cells('A', 'endLeft')
    return {'values': {'Y(x=0, 60 s)': float(np.mean(wall)), 'Y_rms': float(np.sqrt(np.mean(np.square(err))))}, 'curves': out}


def figure(ax, res):
    import report as RP
    x = np.linspace(0, L, 300)
    for i, t in enumerate(TIMES):
        RP.reference(ax, x * 1000, exact(x, t), label='exact' if i == 0 else None)
        for (v, k), q in res.items():
            RP.curve(ax, q, 't%d' % t, k, ls='none', every=(0 if k == 'cut' else 4, 8), label=None if i == 0 else '_')
        ax.annotate('%d s' % t, (2, exact(0.002, t) + 0.02), fontsize=9)
    ax.set_xlabel('distance along the tube (mm)'), ax.set_ylabel('share of gas A')
    ax.legend(frameon=False)
