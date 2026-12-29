"""Natural convection in a square cavity with a hot and a cold side."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Heated square cavity'
ABOUT = '''A closed square box of fluid, one side warm, the opposite side cold, the other two insulated. The fluid rises along the warm side and sinks along the cold one,
and carries more heat across than conduction alone would: the ratio is the Nusselt number. It is a classic test of buoyancy together with heat transfer (Prandtl number 0.71, Rayleigh numbers 10 000 and 100 000).'''
VARIANTS = ['Ra1e4', 'Ra1e5', 'turned']
VARIANT_TEXT = {'Ra1e4': 'Rayleigh number 10 000', 'Ra1e5': 'Rayleigh number 100 000', 'turned': 'Rayleigh number 100 000, box and gravity turned by 20 degrees, so that the walls cut through the grid'}
MESH_TEXT = 'slab one cell thick, cells 1/80 of the side, no wall layers'
BOUNDARIES = 'warm and cold side: fixed temperatures 1 K apart; the other two sides: no heat; all walls: no slip; gravity along the insulated direction'
NUMERICS = 'flow "Buoyant", density linear in the temperature (Boussinesq), laminar; steady by pseudo-time marching, linearUpwind (GUI "balanced"), stop when the heat through the walls is steady (0.005 % over 300 iterations)'
NOTES = '''In the straight box the walls run along the grid, so cut cells and snapped cells give nearly the same mesh. The turned box is the real test of the two ways to make a mesh: the exact answer does not change with the turn.'''
FIGURE = 'Heat flux along the warm side over that of pure conduction (local Nusselt number), from the lower to the upper end of the warm side.'
G0, DT, PR, CP, T0, BETA = 9.81, 1.0, 0.71, 1000.0, 300.0, 1.0 / 300.0


def viscosity(ra):
    return math.sqrt(G0 * BETA * DT * PR / ra)          # (density 1, side 1 m)


def rayleigh(variant):
    return 1e4 if variant == 'Ra1e4' else 1e5


def spec(variant, kind):
    turn = 20.0 if variant == 'turned' else 0.0
    a = math.radians(turn)
    mu = viscosity(rayleigh(variant))
    ops = [G.box([0, 0, 0], [1, 1, 0.05], ['hot', 'cold', 'bottom', 'top', 'back', 'front'])] + ([G.turn('z', turn)] if turn else [])
    whole = [-0.36, 0.96, -0.02, 1.3] if turn else [-0.02, 1.02, -0.02, 1.02]
    return {'only': ['Nu(1e4)' if variant == 'Ra1e4' else 'Nu(1e5)'], 'form': 'flat', 'flatten': {'thickness': 0.05}, 'ops': ops, 'types': dict(M.SIDES, hot='wall', cold='wall', bottom='wall', top='wall'), 'mesh': {'maxCellSize': 0.0125},
            'cores': 2, 'threads': 2, 'limitMinutes': 15,
            'setup': [('physics.flow', 'buoyant'), ('px.buoyant.law', 'boussinesq'), ('px.buoyant.gravity', [G0 * math.sin(a), -G0 * math.cos(a), 0.0]), ('px.buoyant.rho0', 1.0), ('px.buoyant.T0', T0), ('px.buoyant.beta', BETA),
                      ('physics.turbulence', 'laminar'), ('physics.mu', mu), ('physics.Cp', CP), ('physics.Pr', PR), ('initial.T', T0),
                      ('boundaries.hot.thermal', 'temperature'), ('boundaries.hot.T', T0 + DT / 2), ('boundaries.cold.thermal', 'temperature'), ('boundaries.cold.T', T0 - DT / 2),
                      ('run.iterations', 20000), ('run.writeEvery', 20000), ('run.steadyBand', 0.005)],
            'view': {'field': 'T', 'whole': whole, 'detail': [-0.12, 0.14, 0.0, 0.26] if turn else [-0.02, 0.24, 0.0, 0.26], 'range': [T0 - DT / 2, T0 + DT / 2]}}


def post(ctx):
    q = ctx.wall_heat()
    kappa = viscosity(rayleigh(ctx.variant)) * CP / PR
    pure = kappa * DT                                   # (W/m2, over 1 m)
    nu, out = q['hot'][-1, 2] / pure, -q['cold'][-1, 2] / pure
    c, area, g = ctx.wall_gradient('T', 'hot', T0 + DT / 2)
    a = math.radians(20.0 if ctx.variant == 'turned' else 0.0)
    s = -c[:, 0] * math.sin(a) + c[:, 1] * math.cos(a)
    i = np.argsort(s)
    name = 'Nu(1e4)' if ctx.variant == 'Ra1e4' else 'Nu(1e5)'
    return {'values': {name: nu}, 'more': {'Nusselt number at the cold side': '%.4f' % out, 'highest speed (m/s)': '%.4f' % np.linalg.norm(ctx.field(ctx.time, 'U'), axis=1).max()},
            'curves': {'Nu': {'x': s[i], 'y': g[i] / DT}}}


def figure(ax, res):
    import report as RP
    for (v, k), q in res.items():
        if v != 'Ra1e5':
            RP.curve(ax, q, 'Nu', k, label='%s, %s' % ({'Ra1e4': 'Ra 10 000', 'turned': 'Ra 100 000, turned'}[v], {'cut': 'cut cells', 'snapped': 'snapped'}[k]), every=(0 if k == 'cut' else 4, 8), alpha=1.0 if v == 'turned' else 0.55)
    ax.set_xlabel('height along the warm side (m)'), ax.set_ylabel('local Nusselt number')
    ax.legend(frameon=False)
