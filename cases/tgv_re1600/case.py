"""Taylor-Green vortex at Re 1600: large-eddy simulation."""
import numpy as np
import shapes as G

TITLE = 'Taylor-Green vortex, Re 1600'
ABOUT = '''Large even vortices stretch each other, break up into turbulence and die away. How fast the energy goes, and when it goes fastest (after about 9 s), is a standard test for large-eddy simulation (LES).
One eighth of the periodic box is enough: its sides are planes of symmetry.'''
VARIANTS = ['WALE']
EXTRA = ['WALE_linear', 'WALE_32', 'Smagorinsky_32', 'kEqn_32', 'laminar_32', 'WALE_32_linear', 'laminar_32_linear']
VARIANT_TEXT = {'WALE': 'the LES model WALE, 64 cells each way', 'WALE_32': 'the LES model WALE, 32 cells each way', 'Smagorinsky_32': 'the LES model of Smagorinsky, 32 cells each way',
                'WALE_linear': 'WALE, 64 cells each way, plain linear scheme for the velocity (cut cells only)', 'WALE_32_linear': 'WALE, 32 cells each way, plain linear scheme', 'laminar_32_linear': 'no model, 32 cells each way, plain linear scheme',
                'kEqn_32': 'the LES model with an equation for the energy of the small eddies, 32 cells each way', 'laminar_32': 'no model, 32 cells each way: what the cells and the scheme do alone'}
MESH_TEXT = '3D box of 3.1416 m, cells 0.0491 m (64 each way), no layers; the extra runs that compare the models: 0.0982 m (32 each way)'
BOUNDARIES = 'all six sides: symmetry'
NUMERICS = 'transient, backward in time, step 0.01 s, 2 outer loops in each step; velocity: LUST, three quarters linear and one quarter upwind of second order (what the GUI writes for LES with "accurate"); extra runs: plain linear, chosen in its list of schemes'
FIGURE = 'Loss of energy over time: minus the slope of the mean kinetic energy, from fields saved every 0.2 s.'
NOTES = '''Both meshes pass, with nearly the same curve: the kind of mesh does not matter here, because the box has only flat sides.
**The energy goes a little too early.** Between 3 and 7 s the runs lose up to about half as much again as the calculation that resolves all eddies, and the peak comes 0.45 s too soon (5.1 %, the limit is 6 %). The later loss is then too small.
**That comes from the size of the cells, not from the LES model.** The extra runs have half the cells each way. At 5.4 s all of them lose about twice as much energy as they should, and each misses at least one of the two limits: with WALE, with Smagorinsky, with the equation for the energy of the small eddies, and also without any model. The models add 5 to 15 % to the loss at that time. Do not use this flow with 32 cells each way.
**The scheme.** The plan of the case says linear for the velocity. The GUI writes LUST for LES (one quarter upwind), and the first runs used that; they are the ones that count. A run with plain linear (chosen in the GUI's list of schemes) passes as well: the peak is 5.8 % too high and 4.2 % too early.
**Time.** The run with cut cells took 15 minutes on 8 cores, the snapped one 23 minutes on a PC that was busy with other runs. The memory was steady in all runs, with every model.'''


def spec(variant, kind):
    model, coarse = variant.split('_')[0], '_32' in variant
    linear = [('add', {'file': 'system/fvSchemes', 'path': ['divSchemes', 'div(phi,U)'], 'value': 'Gauss linear'})] if variant.endswith('_linear') else []
    return {'form': '3D', 'ops': [G.box([0, 0, 0], [np.pi] * 3, ['sym'] * 6)], 'types': {'sym': 'symmetry'}, 'mesh': {'maxCellSize': np.pi / (32 if coarse else 64)}, 'cores': 4 if coarse else 8, 'threads': 4, 'limitMinutes': 40,
            'setup': [('physics.time', 'transient'), ('physics.turbulence', model), ('physics.rho', 1.0), ('physics.mu', 1 / 1600), ('boundaries.sym.role', 'symmetry'),
                      ('add', {'start': 'formula', 'field': 'U', 'text': 'sin(x)*cos(y)*cos(z), -cos(x)*sin(y)*cos(z), 0'}),
                      ('numerics.timeScheme', 'backward'), ('numerics.accuracy', 'accurate'), ('numerics.pressureCorrectors', 2), ('numerics.outerCorrectors', 2), ('run.endTime', 12.0), ('run.deltaT', 0.01),
                      ('run.adjustTimeStep', False), ('run.writeInterval', 0.2)] + linear,
            'view': {'field': 'U', 'normal': [0, 0, 1], 'whole': [0, np.pi, 0, np.pi], 'detail': [0, 0.6, 0, 0.6]}}


def post(ctx):
    from scipy.interpolate import CubicSpline
    _, vol = ctx.cells()
    t, e = [], []
    for x in ['0'] + [y for y in ctx.times if float(y) > 0]:
        u = ctx.field(x, 'U')
        t.append(float(x)), e.append(float(((u ** 2).sum(1) * vol).sum() / vol.sum() / 2))
    g = np.linspace(0, t[-1], 601)
    d = -CubicSpline(t, e)(g, 1)
    i = int(d.argmax())
    r = ctx.data_file('tgv_re1600_n128.csv')
    ref = float(np.interp(t[-1], r['t'], r['E']))
    return {'values': {'peak_dissipation': float(d[i]), 't_peak': float(g[i])}, 'more': {'energy at the start (exact 0.125)': e[0], 'energy left at the end (all eddies resolved: %.4f)' % ref: e[-1]},
            'curves': {'E': {'x': t, 'y': e}, 'eps': {'x': g[::5], 'y': d[::5]}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    d = PH.csv(PH.ROOT / 'references/data/tgv_re1600_n128.csv')
    RP.reference(ax, d['t'], d['minus_dEdt'], label='all eddies resolved (spectral)')
    look = {'WALE_linear': ('#009E73', 'WALE, 64, plain linear, cut cells', 'cut'), 'WALE_32': ('#56B4E9', 'WALE, 32 cells each way, snapped', 'snapped'),
            'laminar_32': ('0.5', 'no model, 32 cells each way, snapped', 'snapped')}
    for (v, k), q in res.items():
        if v == 'WALE':
            RP.curve(ax, q, 'eps', k, every=(0 if k == 'cut' else 5, 10), label='WALE, ' + RP.STYLE[k]['label'])
        elif v in look and k == look[v][2]:
            RP.curve(ax, q, 'eps', k, label=look[v][1], color=look[v][0], marker='', lw=1.2)
    ax.set_xlabel('time (s)'), ax.set_ylabel('loss of energy (m2/s3)'), ax.set_xlim(0, 12)
    ax.legend(frameon=False, fontsize=8)
