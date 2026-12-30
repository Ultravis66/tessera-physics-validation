"""Refrigerant that boils in a heated pipe (DEBORA test 1)."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Boiling refrigerant in a heated pipe'
ABOUT = '''Refrigerant R12 at 26 bar flows upwards through a pipe of 19.2 mm that is heated over 3.5 m. It comes in 17 K below its boiling temperature; bubbles form at the hot wall long before the middle boils, drift inwards and condense again in the colder liquid.
At the end of the heated length the share of vapour and the temperature of the liquid were measured across the pipe (DEBORA, Garnier and others 2001). It is the hardest case of this collection: nearly every law in it is an empirical one.'''
VARIANTS = ['main']
PARTIAL = ['main']
MESH_TEXT = 'round slice (wedge) of 2 degrees, 3.5 m long, cells 1.6 mm long; from the axis to the wall 4 rows of 2.4 mm in the snapped mesh, 7 rows of 1.6 mm with cut cells; no wall layers'
BOUNDARIES = 'inlet: liquid at 1.75 m/s and 341.67 K; outlet: pressure 26.2 bar; wall: heated with 73.89 kW/m2'
NUMERICS = 'transient, 4 s, flow "Several phases" with the preset "Boiling pipe" (the models of the OpenFOAM example wallBoilingIATE)'
NOTES = '''**Cut cells pass, by a small margin; the snapped mesh passes in part: the temperature is right, the share of vapour misses.** The temperature of the liquid is right on both (1.4 K and 0.6 K off, limit 2 K). The share of vapour is 0.077 off with cut cells and 0.101 off on the snapped mesh, limit 0.08. The amount is about right on both, but in the runs the vapour stays too close to the wall, with almost none in the middle, where 4 % was measured. So the pass with cut cells is one of the average, not of the shape of the curve.
The likely reason is the mesh, but that was not proved. OpenFOAM's own example of this pipe has 40 rows of cells across the radius, each 40 times longer than wide. This mesher makes cells about as long as wide; in a run of an hour or less that leaves 7 rows with cut cells and 4 rows on the snapped mesh. So this compares two mesh sizes as much as two kinds of mesh. Finer cells would take hours.
Neither run had fully settled: over the last second the share still changed by up to 0.04 with cut cells and 0.07 on the snapped mesh.
The page's start "Boiling pipe" holds the models of that example, with one difference: the lift force takes the shape of the bubbles from a formula (Wellek), the example takes round ones. What that changes was not tested.
**The first run with cut cells stopped at 0.93 s.** The temperature of the vapour in one cell fell out of the table of the refrigerant (325 K). That cell held next to no vapour (a share of 1e-9) and the liquid in it was a normal 350 K, so the number had no meaning, but the solver stopped all the same. The page now keeps pressure and both temperatures inside the table when this refrigerant is chosen (325 to 425 K, 22 to 32 bar), and the repeated run went through its 4 s. The solver does not print where or how often that limit acted, so it is not known how much of the run it touched. The snapped run was made before that and never needed it.'''
FIGURE = 'Share of vapour (left axis) and temperature of the liquid (right axis, dashed) across the pipe at the end of the heated length; black: measured.'
R, L, H, U, Q, TIN = 0.0096, 3.5, 0.0016, 1.75175, 73890.0, 341.67


def spec(variant, kind):
    e, b = 'px.euler.', 'boundaries.'
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': G.half_pipe(R, L, 4 * H), 'types': dict(M.SIDES, axis='symmetryPlane', wall='wall', inlet='patch', outlet='patch'), 'mesh': dict({'maxCellSize': H}, **({'rootBoxShift': 0.6667} if variant == 'shifted' else {})), 'cores': 4, 'threads': 3, 'limitMinutes': 120,
            'setup': [('physics.flow', 'euler'), ('press', 'euler.preset_boiling'), (e + 'gravity', [-9.81, 0, 0]), (b + 'inlet.role', 'phaseInlet'), (b + 'inlet.amount_r2', U), (b + 'outlet.role', 'phaseOutlet'),
                      (b + 'wall.thermal', 'flux'), (b + 'wall.q', Q), ('initial.U', [U, 0, 0]), ('run.endTime', 4.0), ('run.writeInterval', 0.5)],
            'view': {'field': 'alpha.gas', 'label': 'share of vapour', 'unit': '-', 'whole': [0, L, 0, R], 'detail': [3.4, 3.42, 0, 0.0097], 'stretch': True, 'range': [0, 0.5]}}


def measured(what):
    rows = [x.split(',') for x in open(__file__.replace('cases/wall_boiling/case.py', 'references/data/debora1_expt.csv')).read().split('\n') if x.startswith(what + ',')]
    a = np.array([[float(x[1]), float(x[2])] for x in rows])
    return a[np.argsort(a[:, 0])]


def across(ctx, time, name, x):
    c, _ = ctx.cells()
    r = np.hypot(c[:, 1], c[:, 2])
    w = np.abs(c[:, 0] - x) < 0.02
    a = ctx.field(time, name)[w]
    edges = np.linspace(0, R, 7)
    n = np.clip(np.digitize(r[w], edges) - 1, 0, 5)
    return np.array([r[w][n == i].mean() / R for i in range(6) if (n == i).any()]), np.array([a[n == i].mean() for i in range(6) if (n == i).any()])


def post(ctx):
    x = L - 0.03
    v, T = measured('vof'), measured('T')
    rv, av = across(ctx, ctx.time, 'alpha.gas', x)
    rt, at = across(ctx, ctx.time, 'T.liquid', x)
    before = across(ctx, ctx.times[-3], 'alpha.gas', x)[1]
    dv, dT = np.interp(v[:, 0], rv, av) - v[:, 1], np.interp(T[:, 0], rt, at) - T[:, 1]
    return {'values': {'void_profile_rms': float(np.sqrt((dv**2).mean())), 'T_liquid_rms': float(np.sqrt((dT**2).mean()))},
            'more': {'mean difference of the share of vapour, of the temperature (K)': '%+.3f, %+.2f' % (dv.mean(), dT.mean()), 'largest change of the share over the last second': '%.4f' % np.abs(av - before).max()},
            'curves': {'v': {'x': rv, 'y': av}, 'T': {'x': rt, 'y': at}, 'vm': {'x': v[:, 0], 'y': v[:, 1]}, 'Tm': {'x': T[:, 0], 'y': T[:, 1]}}}


def figure(ax, res):
    import report as RP
    c = next(q for q in res.values() if q.get('curves'))['curves']
    ax.plot(c['vm']['x'], c['vm']['y'], 'k-', lw=1.4, label='measured')
    b = ax.twinx()
    b.plot(c['Tm']['x'], c['Tm']['y'], 'k--', lw=1.0)
    for (v, k), q in res.items():
        if v != 'main' and k == 'snapped' or not q.get('curves'):
            continue
        RP.curve(ax, q, 'v', k, every=1)
        RP.curve(b, q, 'T', k, marker=None, lw=1.0, ls='--', label='_')
    ax.set_xlabel('distance from the axis over the radius'), ax.set_ylabel('share of vapour'), ax.set_ylim(0, 0.6)
    b.set_ylabel('temperature of the liquid (K), dashed'), b.set_ylim(340, 362)
    ax.legend(frameon=False, loc='upper left')
