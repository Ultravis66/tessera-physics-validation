"""One drop of water drying up in warm, dry air."""
import numpy as np
import shapes as G

TITLE = 'Water drop drying in warm air'
ABOUT = '''One drop of water of 0.1 mm hangs still in dry air of 350 K. Its evaporation cools it until the heat that reaches it from the air is just what the evaporation takes; from then on its temperature stays and the square of its diameter falls at an even rate.
The reference solves that balance by hand for a drop at rest (Ranz and Marshall with Nu = Sh = 2) with constant properties.'''
VARIANTS = ['main']
MESH_TEXT = 'ball of 100 mm diameter, cells 10 mm, no wall layers'
BOUNDARIES = 'closed wall, no heat through it'
NUMERICS = 'transient, step 1 ms, one gas (air) that takes up the vapour, drops "that evaporate" (water of OpenFOAM\'s library), no gravity'
NOTES = ''
FIGURE = 'Square of the diameter over its start value (left axis) and temperature of the drop (right axis, dashed); black: balance by hand.'
R, D0, TG, TD, KD2 = 0.05, 1e-4, 350.0, 297.772, 4.874616e-9


def spec(variant, kind):
    p, i = 'px.particles.', 'px.particles.injectors.r1.'
    return {'form': '3D', 'ops': [G.ball(R, 'wall')], 'types': {'wall': 'wall'}, 'mesh': {'maxCellSize': 0.01}, 'cores': 1, 'threads': 2, 'limitMinutes': 15,
            'setup': [('physics.flow', 'compressible'), ('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.mu', 1.96e-5), ('physics.Cp', 1007.0), ('physics.Pr', 0.705),
                      ('initial.T', TG), ('initial.p', 1e5), ('initial.U', [0, 0, 0]),
                      (p + 'on', True), (p + 'kind', 'droplets'), (p + 'liquid', 'H2O'), (p + 'gravityOn', False), (p + 'coupled', True), (p + 'T0', 293.15), ('+particles.injectors', 'points'),
                      (i + 'points', '0.0007 0.0004 0.0011'), (i + 'd', D0), (i + 'U0', [0, 0, 0]),
                      ('run.endTime', 2.5), ('run.deltaT', 1e-3), ('run.adjustTimeStep', False), ('run.writeInterval', 0.05)],
            'view': {'field': 'H2O', 'label': 'share of vapour', 'unit': '-', 'normal': [0, 0, 1], 'whole': [-R, R, -R, R], 'detail': [0, 0.051, 0, 0.051], 'ticks': 3}}


def post(ctx):
    t, d, T = [0.0], [D0], [293.15]
    for x in ctx.times:
        q = ctx.particles(x) if float(x) > 0 else None
        if q is not None and len(q['P']):
            t.append(float(x)), d.append(float(q['d'][0])), T.append(float(q['T'][0]))
    t, d2, T = np.array(t), np.array(d)**2, np.array(T)
    w = (d2 < 0.9 * D0**2) & (d2 > 0.2 * D0**2)
    return {'values': {'T_drop': T[w].mean(), 'K_d2': -np.polyfit(t[w], d2[w], 1)[0]}, 'more': {'last saved time with a drop (s)': t[-1], 'temperature of the drop over the fit (K)': '%.2f to %.2f' % (T[w].min(), T[w].max())},
            'curves': {'d2': {'x': t, 'y': d2 / D0**2}, 'T': {'x': t[1:], 'y': T[1:]}}}


def figure(ax, res):
    import report as RP
    t = np.array([0, D0**2 / KD2])
    RP.reference(ax, t, 1 - KD2 * t / D0**2, label='by hand')
    b = ax.twinx()
    b.plot([0, 2.5], [TD, TD], 'k--', lw=0.9)
    for (v, k), q in res.items():
        RP.curve(ax, q, 'd2', k, ls='none', every=(0 if k == 'cut' else 1, 2))
        RP.curve(b, q, 'T', k, marker=None, lw=1.0, ls='--', label='_')
    b.set_ylim(280, 320), b.set_ylabel('temperature of the drop (K), dashed')
    ax.set_xlabel('time (s)'), ax.set_ylabel('(d / d0)^2'), ax.set_ylim(0, 1.05)
    ax.legend(frameon=False)
