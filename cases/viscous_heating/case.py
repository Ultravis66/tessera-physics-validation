"""Oil between a turning shaft and a fixed bush, warmed by its own friction."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Oil film warmed by its own shear'
ABOUT = '''Thick oil (1 Pa s) fills the 2 mm gap between a shaft that turns at 200 rad/s and a fixed bush. Both walls are kept at 300 K. The friction inside the oil turns the whole shaft power into heat,
which leaves through the two walls; the temperature in the gap has a closed solution.'''
VARIANTS = ['main']
EXTRA = ['unlimited', 'light', 'fine', 'lightFine']
VARIANT_TEXT = {'main': 'oil: heat capacity 2000 J/(kg K), Prandtl number 13 000', 'unlimited': 'the same with the gradient limiter switched off', 'light': 'heat capacity 300 J/(kg K) (the smallest the GUI takes), Prandtl number 1950; the exact answer is the same', 'fine': 'the first run with cells of half the size (40 across the gap)', 'lightFine': 'the lighter liquid with cells of half the size'}
MESH_TEXT = 'slab one cell thick, cells 0.1 mm (20 across the gap), no wall layers'
BOUNDARIES = 'inner cylinder: wall turning at 200 rad/s, 300 K; outer cylinder: wall at rest, 300 K'
NUMERICS = 'flow "Compressible gas (with energy)" with the density set to constant, laminar, heat of friction switched on; steady SIMPLE, linearUpwind (GUI "balanced"), relaxation of the energy 0.99'
NOTES = '''**The heat is right, the temperature is not.** The oil gives off the right heat, but its highest temperature is 7.6 % (cut cells) and 24.8 % (snapped) too low: a miss in both.
What was looked at:
- Had the run come to rest? Yes: the heat through the walls no longer changes over the last 2500 iterations, and the two runs with the gradient limiter off went down to residuals of 1e-7. They miss as well (+6.0 and -14.1 %).
- Are the cells at the wall too large? No: there are 20 cells across the gap, and the same meshes do much better with the lighter liquid below.
- The likely reason: the exact flow only goes round. On a mesh of squares a small false flow across the gap is left, 4 to 5 mm/s against 2 m/s of the shaft. This oil flows fast and conducts badly (Prandtl number 13 000): even that false flow carries heat about 100 times better across the gap than conduction does, and it evens out the temperature.
- The test of it: a liquid with a smaller heat capacity (Prandtl number 1950) has the same exact answer and the same false flow, but the flow carries 6.7 times less heat. The errors fall to -1.3 % (cut cells) and -10.7 % (snapped).

- The proof: the same runs with cells of half the size (40 across the gap). Every error shrinks: this oil from -7.6 to -0.2 % with cut cells and from -24.8 to -8.3 % snapped, the lighter liquid from -1.3 to +0.1 % and from -10.7 to -2.8 %. So it is
the size of the cells, not a fault in the solver or the set-up. The snapped mesh needs still finer cells for this oil; why it does worse than cut cells of the same size was not looked into.

The misses of the first runs stay in the table: 20 cells across the gap were what had been planned. Oil films like this one need a mesh whose lines follow the film, or finer cells; do not trust the temperature of a thick oil on such a mesh because the heat is right.
**Relaxation of the energy.** With the usual 0.7 the run was far from its end after 6000 iterations: 1.42 K (snapped) and 1.37 K (cut) instead of 3.97 K, although the residuals were small and the heat through the walls changed by less than 0.1 % in 200 iterations.
One iteration then stands for about 0.1 ms, and the heat needs seconds to cross the gap. With 0.99, used here, one iteration stands for some 30 times as much.'''
FIGURE = 'Temperature above that of the walls across the gap; every point is a cell.'
RI, RO, OM, MU, K, RHO, CP, T0, THICK = 0.01, 0.012, 200.0, 1.0, 0.15, 900.0, 2000.0, 300.0, 0.0004


def spec(variant, kind):
    cp = 300.0 if variant.startswith('light') else CP
    fine = variant.lower().endswith('fine')
    extra = [('numerics.gradientLimiter', 0.0)] if variant == 'unlimited' else []
    return {'form': 'flat', 'flatten': {'thickness': THICK}, 'ops': G.two_sides(G.annulus_slab(RI, RO, THICK)), 'types': dict(M.SIDES, inner='wall', outer='wall'), 'mesh': {'maxCellSize': 0.00005 if fine else 0.0001},
            'cores': 5 if fine else 2, 'threads': 2, 'limitMinutes': 45 if fine else 20,
            'setup': [('physics.flow', 'compressible'), ('physics.densityLaw', 'constant'), ('physics.rho', RHO), ('physics.turbulence', 'laminar'), ('physics.mu', MU), ('physics.Cp', cp), ('physics.Pr', MU * cp / K),
                      ('initial.T', T0), ('boundaries.inner.motion', 'rotating'), ('boundaries.inner.axis', [0, 0, 1]), ('boundaries.inner.rpm', OM * 30 / math.pi),
                      ('boundaries.inner.thermal', 'temperature'), ('boundaries.inner.T', T0), ('boundaries.outer.thermal', 'temperature'), ('boundaries.outer.T', T0),
                      ('px.viscousheat.on', True), ('px.wallheat.on', True), ('monitors.forcePatches', ['inner']),
                      ('numerics.relaxTurbulence', 0.99), ('numerics.residualTarget', 1e-7), ('run.steadyBand', 0.005), ('run.iterations', 15000), ('run.writeEvery', 15000)] + extra,
            'view': {'field': 'T', 'whole': [-RO, RO, -RO, RO], 'detail': [0.0062, 0.0088, 0.0062, 0.0088], 'range': [T0, T0 + 4]}}


def post(ctx):
    q = ctx.wall_heat()
    heat = -(q['inner'][-1, 1] + q['outer'][-1, 1]) / THICK
    c, vol = ctx.cells()
    T = ctx.field(ctx.time, 'T') - T0
    r = np.hypot(c[:, 0], c[:, 1])
    i = np.argsort(r)[::max(1, len(r) // 500)]
    return {'values': {'dT_max': T.max(), 'heat_out': heat}, 'more': {'share of the heat that leaves through the shaft': '%.4f' % (q['inner'][-1, 1] / (q['inner'][-1, 1] + q['outer'][-1, 1])),
            'change of the heat over the last 200 steps (%)': '%.3f' % (100 * ((q['inner'][-1, 1] + q['outer'][-1, 1]) / (q['inner'][-200, 1] + q['outer'][-200, 1]) - 1))},
            'curves': {'T': {'x': r[i] * 1000, 'y': T[i]}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    ref = PH.csv(PH.ROOT / 'references/data/viscous_heating.csv')
    RP.reference(ax, ref['r_m'] * 1000, ref['T_minus_Twall'], label='exact')
    for (v, k), q in res.items():
        if v == 'main':
            RP.curve(ax, q, 'T', k, ls='none', every=(0 if k == 'cut' else 8, 16))
    ax.set_xlabel('radius (mm)'), ax.set_ylabel('temperature above that of the walls (K)')
    ax.legend(frameon=False)
