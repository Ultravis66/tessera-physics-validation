"""A gas that heats itself until it runs away, in a closed ball."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Self-ignition in a closed ball'
ABOUT = '''A closed ball without heat loss holds a gas at 900 K that slowly turns into another one and gives off heat. The warmer it gets the faster it reacts, until after 46 ms everything is burnt within a moment.
The mesh plays no part: the case tests the chemistry, the energy balance and the time steps.'''
VARIANTS = ['main']
MESH_TEXT = 'ball of 20 mm diameter, cells 4 mm'
BOUNDARIES = 'closed wall, no heat through it'
NUMERICS = 'transient, step 0.05 ms, one-step reaction A to B with the rate 1e6 exp(-12000 K/T) per second, 1.2 MJ/kg, heat capacity at constant volume 1000 J/(kg K)'
NOTES = ''
FIGURE = 'Highest temperature in the ball; black: exact (ordinary differential equation).'
RGAS = 8314.462618 / 28.0


def spec(variant, kind):
    setup = [('physics.flow', 'species'), ('physics.turbulence', 'laminar'), ('physics.time', 'transient'), ('initial.T', 900.0), ('initial.U', [0, 0, 0])]
    setup += [('+species.gases', 'own'), ('+species.gases', 'own')] + [('-species.gases', r) for r in ('r1', 'r2', 'r3')]
    for row, name, hf in (('r4', 'A', 1.2e6), ('r5', 'B', 0.0)):
        setup += [('px.species.gases.%s.%s' % (row, k), v) for k, v in (('name', name), ('W', 28.0), ('Cp', 1000.0 + RGAS), ('mu', 1.8e-5), ('hf', hf))]
    setup += [('px.species.main', 'B'), ('px.species.mix', 'A 1'), ('px.species.chemistry', 'list'), ('+species.reactions', 'own'), ('px.species.reactions.r1.equation', 'A = B'),
              ('px.species.reactions.r1.A', 1e6), ('px.species.reactions.r1.beta', 0.0), ('px.species.reactions.r1.Ta', 12000.0),
              ('run.endTime', 0.1), ('run.deltaT', 5e-5), ('run.adjustTimeStep', False), ('run.writeInterval', 0.1)]
    return {'form': '3D', 'ops': [G.ball(0.01, 'wall')], 'types': {'wall': 'wall'}, 'mesh': {'maxCellSize': 0.004}, 'cores': 1, 'threads': 2, 'limitMinutes': 10, 'setup': setup,
            'view': {'field': 'T', 'normal': [0, 0, 1], 'whole': [-0.0105, 0.0105, -0.0105, 0.0105], 'detail': [0.0, 0.0105, 0.0, 0.0105], 'ticks': 5}}


def post(ctx):
    s = next(s for x in ctx.monitor()['custom'] if x['id'] == 'species_Tmax' for s in x['series'])
    t, T = np.array(s['time'], float), np.array(s['y'], float)
    i = int(np.argmax(np.gradient(T, t)))
    k = np.unique(np.r_[np.linspace(0, len(t) - 1, 300).astype(int), np.arange(max(0, i - 40), min(len(t), i + 41))])
    return {'values': {'ignition_delay': t[i], 'T_end': T[-1]}, 'more': {'pressure at the end, exact 236425 Pa (Pa)': '%.0f' % ctx.field(ctx.time, 'p').mean()}, 'curves': {'T': {'x': t[k] * 1000, 'y': T[k]}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    ref = PH.csv(PH.ROOT / 'references/data/reactor_0d.csv')
    RP.reference(ax, ref['t'] * 1000, ref['T'], label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'T', k, ls='none', every=(0 if k == 'cut' else 10, 20))
    ax.set_xlabel('time (ms)'), ax.set_ylabel('highest temperature (K)')
    ax.legend(frameon=False)
