"""Refrigerant that boils in a heated pipe (DEBORA test 1)."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Boiling refrigerant in a heated pipe'
ABOUT = '''Refrigerant R12 at 26 bar flows upwards through a pipe of 19.2 mm that is heated over 3.5 m. It comes in 17 K below its boiling temperature; bubbles form at the hot wall long before the middle boils, drift inwards and condense again in the colder liquid.
At the end of the heated length the share of vapour and the temperature of the liquid were measured across the pipe (DEBORA, Garnier and others 2001). It is the hardest case of this collection: nearly every law in it is an empirical one.'''
VARIANTS = ['main']
MESH_TEXT = 'round slice (wedge) of 2 degrees, 3.5 m long, cells 1.6 mm long; from the axis to the wall 4 rows of 2.4 mm in the snapped mesh, 7 rows of 1.6 mm with cut cells; no wall layers'
BOUNDARIES = 'inlet: liquid at 1.75 m/s and 341.67 K; outlet: pressure 26.2 bar; wall: heated with 73.89 kW/m2'
NUMERICS = 'transient, 4 s, flow "Several phases" with the preset "Boiling pipe" (the models of the OpenFOAM example wallBoilingIATE)'
NOTES = '''**A miss on the snapped mesh, and no result with cut cells.** The temperature of the liquid is right (0.6 K off, limit 2 K). The share of vapour is not: 0.101 off, limit 0.08. The amount is about right (0.27 on average over the pipe, measured 0.23), but in the run the vapour stays at the wall, with almost none in the middle, where 4 % was measured.
The likely reason is the mesh, but that was not proved. OpenFOAM's own example of this pipe has 40 rows of cells across the radius, each 40 times longer than wide. This mesher makes cells about as long as wide; in a run of minutes that leaves 4 rows here. Finer cells would take hours.
The run had also not settled: the profile still changed by up to 0.07 in the last second.
The page's start "Boiling pipe" holds the models of that example, with one difference: the lift force takes the shape of the bubbles from a formula (Wellek), the example takes round ones. What that changes was not tested.
**Why the run with cut cells stopped.** At 0.93 s the temperature of the vapour in one cell fell out of the table of the refrigerant (325 K). That cell held next to no vapour (a share of 1e-9) and the liquid in it was a normal 350 K, so the number has no meaning, but the solver stops all the same.
Such cold spells come and go in every run: less than 1 K below the coldest inflow on the snapped mesh, 6 to 10 K with cut cells before the one that ended the run. A tighter solver for the energy, as in OpenFOAM's example, did not help: it stopped at the same moment. With a larger grid shift (two thirds of a cell instead of one, so larger cells on the axis) the run got past that moment, but it had such a spell too (9 K, at 0.33 to 0.45 s). It needs steps half as long, over an hour for the 4 s, so it was stopped at 0.99 s and is not shown as a result. The cause inside the solver is not known.'''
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
