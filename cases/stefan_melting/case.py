"""A melting front that eats its way into a solid block."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Melting front in a block'
ABOUT = '''A block of ice-like material sits at its melting temperature. One end is suddenly held 10 K warmer. A front between liquid and solid moves into the block, fast at first, then slower and slower,
because the heat has to cross the liquid that is already there. Its position has an exact solution (Stefan and Neumann): 11.1 mm after 1000 s.'''
VARIANTS = ['main']
EXTRA = ['fine']
VARIANT_TEXT = {'main': 'cells 0.5 mm', 'fine': 'cells 0.25 mm, half the time step'}
MESH_TEXT = 'strip of 30 x 10 mm turned by 20 degrees against the grid, one cell thick, no wall layers'
BOUNDARIES = 'one end: 10 K above the melting temperature; all other walls: no heat; no gravity, so the melt stands still'
NUMERICS = 'transient, step 0.1 s, flow "Compressible gas (with energy)" with the density set to constant, melting by OpenFOAM\'s source solidificationMelting (enthalpy method)'
NOTES = '''The GUI offers freezing and melting only for the free-surface flow with compression. Here the source comes from its list "Any OpenFOAM model" (Source or model of the flow, solidificationMelting).
The strip is turned so that the warm end and the front lie askew to the grid. A one-dimensional problem needs no round body.'''
FIGURE = 'Distance of the front from the warm end; black: exact.'
KAPPA, RHO, CP, LATENT, TM, DT, A = 0.6, 1000.0, 4200.0, 84000.0, 273.15, 10.0, 20.0
LX, LY, THICK = 0.03, 0.01, 0.001


def spec(variant, kind):
    fine = variant == 'fine'
    melt = {'Tsol': TM, 'L': LATENT, 'thermoMode': 'thermo', 'rhoRef': RHO, 'beta': 0, 'g': '(0 0 0)', 'cellZone': 'all', 'relax': 0.9}
    return {'form': 'flat', 'flatten': {'thickness': THICK}, 'ops': [G.box([0, 0, 0], [LX, LY, THICK if fine else 2 * THICK], ['hot', 'cold', 'side1', 'side2', 'back', 'front']), G.turn('z', A)],
            'types': dict(M.SIDES, hot='wall', cold='wall', side1='wall', side2='wall'), 'mesh': {'maxCellSize': 0.00025 if fine else 0.0005},
            'cores': 1, 'threads': 2, 'limitMinutes': 40,
            'setup': [('physics.flow', 'compressible'), ('physics.densityLaw', 'constant'), ('physics.time', 'transient'), ('physics.rho', RHO), ('physics.turbulence', 'laminar'), ('physics.mu', 1e-3), ('physics.Cp', CP), ('physics.Pr', 1e-3 * CP / KAPPA),
                      ('initial.T', TM), ('initial.U', [0, 0, 0]), ('boundaries.hot.thermal', 'temperature'), ('boundaries.hot.T', TM + DT),
                      ('add', {'table': 'fvModel', 'name': 'solidificationMelting', 'entry': 'melt', 'values': melt}),
                      ('run.endTime', 1000.0), ('run.deltaT', 0.05 if fine else 0.1), ('run.adjustTimeStep', False), ('run.writeInterval', 100.0)],
            'view': {'field': 'T', 'whole': [-0.004, 0.0285, -0.0005, 0.0198], 'detail': [-0.0037, 0.0043, 0.0, 0.008], 'range': [TM, TM + DT]}}


def exact(t):
    ste, al = CP * DT / LATENT, KAPPA / RHO / CP
    lo, hi = 1e-6, 3.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * math.exp(m * m) * math.erf(m) < ste / math.sqrt(math.pi) else (lo, m)
    return 2 * m * np.sqrt(al * np.asarray(t, float))


def post(ctx):
    _, vol = ctx.cells()
    times = [t for t in ctx.times if float(t) > 0]
    front = np.array([(ctx.field(t, 'melt:alpha1') * vol).sum() / vol.sum() * LX for t in times]) * 1000
    t = np.array([float(x) for x in times])
    return {'values': {'front(1000 s)': front[-1] / 1000}, 'more': {'largest difference from the exact front at the saved times (mm)': '%.3f' % np.abs(front - 1000 * exact(t)).max()}, 'curves': {'front': {'x': t, 'y': front}}}


def figure(ax, res):
    import report as RP
    t = np.linspace(0, 1000, 200)
    RP.reference(ax, t, 1000 * exact(t), label='exact')
    for (v, k), q in res.items():
        if v == 'main':
            RP.curve(ax, q, 'front', k, ls='none', every=1)
    ax.set_xlabel('time (s)'), ax.set_ylabel('distance of the front from the warm end (mm)')
    ax.legend(frameon=False)
