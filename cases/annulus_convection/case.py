"""Natural convection in the gap between two horizontal cylinders."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Natural convection between two horizontal cylinders'
ABOUT = '''A gas fills the gap between a warm inner and a cold outer cylinder, both lying horizontally. It rises over the inner cylinder in a plume, spreads along the outer one and sinks.
The heat that crosses the gap over that of pure conduction is the equivalent conductivity (radius ratio 2.6, Prandtl number 0.7, Rayleigh numbers 10 000 and 50 000 on the width of the gap).'''
VARIANTS = ['Ra1e4', 'Ra5e4']
VARIANT_TEXT = {'Ra1e4': 'Rayleigh number 10 000', 'Ra5e4': 'Rayleigh number 50 000'}
MESH_TEXT = 'slab one cell thick, cells 1.25 mm (32 across the gap), 3 wall layers with ratio 1.2'
BOUNDARIES = 'inner cylinder: 3 K warmer than the outer one, both at fixed temperatures; no slip; gravity downwards'
NUMERICS = 'flow "Buoyant", density linear in the temperature (Boussinesq), laminar; steady by pseudo-time marching, linearUpwind (GUI "balanced"), stop when the heat through the walls is steady (0.005 % over 300 iterations)'
NOTES = '''The Courant number of the pseudo time step is 0.3 instead of the 0.5 the GUI starts with. With 0.5 the runs stopped with an error in the second step: with cut cells at both Rayleigh numbers.
The density follows the temperature while the volume of the gap is fixed, so a small mismatch of mass is left in each step, and the solver puts all of it into the one cell that holds the pressure level (cell 0). When all the flow of that cell goes outwards, a step at Courant number 0.5 takes out exactly what is in it: its density becomes 0, and the solver divides by it.
Below 0.5 something is always left. Holding the level in another cell is no cure: with a point in the middle of the gap the snapped mesh, which had run before, stopped as well.'''
FIGURE = 'Equivalent conductivity of the gap over the Rayleigh number; black: the calculation of Kuehn and Goldstein (1976) at the inner cylinder.'
RI, RO, G0, DT, PR, CP, T0 = 0.025, 0.065, 9.81, 3.0, 0.7, 1000.0, 300.0
BETA, GAP = 1.0 / T0, RO - RI
FIRST = 0.0004


def viscosity(ra):
    return math.sqrt(G0 * BETA * DT * GAP**3 * PR / ra)  # (density 1)


def rayleigh(variant):
    return {'Ra1e4': 1e4, 'Ra5e4': 5e4}[variant]


def spec(variant, kind):
    both = M.layers(kind, 'inner', 3, 1.2, FIRST)['boundaryLayers']
    both['patchBoundaryLayers']['outer'] = dict(both['patchBoundaryLayers']['inner'])
    return {'only': ['keq(Ra 1e4)' if variant == 'Ra1e4' else 'keq(Ra 5e4) inner'], 'form': 'flat', 'flatten': {'thickness': 0.005}, 'ops': G.two_sides(G.annulus_slab(RI, RO, 0.005)), 'types': dict(M.SIDES, inner='wall', outer='wall'),
            'mesh': dict({'maxCellSize': 0.00125}, boundaryLayers=both),
            'cores': 2, 'threads': 2, 'limitMinutes': 20,
            'setup': [('physics.flow', 'buoyant'), ('px.buoyant.law', 'boussinesq'), ('px.buoyant.gravity', [0.0, -G0, 0.0]), ('px.buoyant.rho0', 1.0), ('px.buoyant.T0', T0), ('px.buoyant.beta', BETA),
                      ('physics.turbulence', 'laminar'), ('physics.mu', viscosity(rayleigh(variant))), ('physics.Cp', CP), ('physics.Pr', PR), ('initial.T', T0),
                      ('boundaries.inner.thermal', 'temperature'), ('boundaries.inner.T', T0 + DT / 2), ('boundaries.outer.thermal', 'temperature'), ('boundaries.outer.T', T0 - DT / 2),
                      ('numerics.pseudoCo', 0.3), ('run.iterations', 20000), ('run.writeEvery', 20000), ('run.steadyBand', 0.005)],
            'view': {'field': 'T', 'whole': [-RO, RO, -RO, RO], 'detail': [-0.012, 0.012, 0.022, 0.046], 'range': [T0 - DT / 2, T0 + DT / 2]}}


def post(ctx):
    q = ctx.wall_heat()
    ra = rayleigh(ctx.variant)
    kappa, t = viscosity(ra) * CP / PR, 0.005
    pure = 2 * math.pi * kappa * t * DT / math.log(RO / RI)
    inner, outer = q['inner'][-1, 1] / pure, -q['outer'][-1, 1] / pure
    return {'values': {'keq(Ra 1e4)' if ctx.variant == 'Ra1e4' else 'keq(Ra 5e4) inner': inner}, 'more': {'equivalent conductivity at the outer cylinder': '%.4f' % outer,
            'highest speed (m/s)': '%.4f' % np.linalg.norm(ctx.field(ctx.time, 'U'), axis=1).max()}, 'curves': {'keq': {'x': [ra], 'y': [inner]}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    ref = PH.csv(PH.ROOT / 'references/data/kuehn_goldstein.csv')
    ax.plot(ref['Ra_gap'], ref['keq_inner'], 'k-', marker='D', mfc='none', ms=5, lw=1.0, label='Kuehn and Goldstein', zorder=1)
    for kind in ('cut', 'snapped'):
        p = sorted((q['curves']['keq']['x'][0], q['curves']['keq']['y'][0]) for (v, k), q in res.items() if k == kind)
        if p:
            s = dict(RP.STYLE[kind], ls='none', ms=8 if kind == 'cut' else 6)
            ax.plot([a for a, _ in p], [b for _, b in p], **s)
    ax.set_xscale('log')
    ax.set_xlabel('Rayleigh number on the width of the gap'), ax.set_ylabel('equivalent conductivity')
    ax.legend(frameon=False)
