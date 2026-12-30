"""ERCOFTAC T3A: transition on a flat plate."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Flat plate T3A: laminar to turbulent'
ABOUT = '''Air with 3 % turbulence flows along a plate at 5.4 m/s. The boundary layer starts laminar and becomes turbulent along the plate; the wall friction was measured
(ERCOFTAC case T3A). The two transition models of the GUI are run for 3,000 iterations each, which also is their check for memory leaks.'''
VARIANTS = ['kOmegaSSTLM', 'kkLOmega']
PARTIAL = ['kkLOmega']
VARIANT_TEXT = {'kOmegaSSTLM': 'k-omega SST with transition (gamma-Re-theta)', 'kkLOmega': 'k-kL-omega'}
MESH_TEXT = 'one cell thick; cells 20 mm, 2.5 mm on the plate, 0.6 mm round its front edge, 18 wall layers, the first 0.05 mm (y+ below 1), growth 1.15'
BOUNDARIES = 'inlet: 5.4 m/s, intensity 3.3 %, eddy viscosity ratio 12; plate: wall; floor before the plate and top: symmetry; outlet: pressure'
FIGURE = 'Friction coefficient along the plate: measured (black dots) and computed.'
NOTES = '''The transition models are sensitive to the mesh at the front edge of the plate. A first mesh had 2.5 mm cells there. With it k-kL-omega on cut cells turned turbulent at 0.25 m
(-37.5 %, a miss) and the other three runs passed (k-kL-omega snapped 0.35 m; SST with transition 0.38 m cut, 0.48 m snapped). The runs here have 0.6 mm cells round the edge, for both mesh kinds.
k-kL-omega on cut cells now gives 0.28 m, 30 % too early and before the 295 mm where the measured friction was still falling: a miss. Snapped it gives 0.36 m. The onset is the place of the lowest friction, read in steps of 0.01 m (2.5 %).
k-kL-omega also overshoots the largest measured friction after the transition by 16 to 18 %.'''
U, RHO, MU = 5.4, 1.2, 1.8e-5


def spec(variant, kind):
    b = 'boundaries.inlet.'
    mesh = dict({'maxCellSize': 0.02, 'localRefinement': {'ramp': {'cellSize': 0.0025, 'refinementThickness': 0.01}},
                 'objectRefinements': {'edge': {'type': 'box', 'cellSize': 0.00065, 'centre': [0.01, 0, 0.04], 'lengthX': 0.06, 'lengthY': 0.012, 'lengthZ': 0.2}}}, **M.layers(kind, 'ramp', 18, 1.15, 5e-5))
    return {'form': 'flat', 'flatten': {'thickness': 0.02}, 'ops': G.two_sides(G.ramp(0.04, 1.7, 0.4, 0.08, 0.05)), 'mesh': mesh, 'cores': 4, 'threads': 4, 'limitMinutes': 40, 'featureAngle': 0.02,
            'types': dict(M.SIDES, inlet='patch', outlet='patch', bottom='symmetryPlane', top='symmetryPlane', ramp='wall'),
            'setup': [('physics.turbulence', variant), ('physics.holdTurbulence', False), ('physics.rho', RHO), ('physics.mu', MU), (b + 'role', 'velocityInlet'), (b + 'speed', U), (b + 'intensity', 0.033),
                      (b + 'turbulenceGiven', 'viscosityRatio'), (b + 'viscosityRatio', 12.0), ('boundaries.outlet.role', 'pressureOutlet'), ('initial.U', [U, 0, 0]),
                      ('initial.intensity', 0.033), ('initial.viscosityRatio', 12.0), ('monitors.forcePatches', ['ramp']),
                      ('numerics.residualTarget', 1e-9), ('run.steadyStop', False), ('run.iterations', 3000), ('run.writeEvery', 3000)],
            'view': {'field': 'U', 'whole': [-0.04, 1.7, 0, 0.05], 'detail': [0.0, 0.03, 0, 0.012], 'stretch': True}}


def post(ctx):
    ctx.ensure(['wallShearStress'])
    c, t = ctx.patch_cells('wallShearStress:x', 'ramp')
    i = np.argsort(c[:, 0])
    x, cf = c[i, 0], np.abs(t[i]) / (0.5 * RHO * U ** 2)
    grid = np.arange(0.01, 1.69, 0.01)
    mean = np.array([cf[np.abs(x - g) < 0.0075].mean() if (np.abs(x - g) < 0.0075).any() else np.nan for g in grid])
    w = (grid > 0.05) & (grid < 1.3) & np.isfinite(mean)
    k = np.argmin(mean[w])
    return {'values': {'x_onset': grid[w][k], 'Cf(1.095 m)': cf[np.abs(x - 1.095) < 0.01].mean()}, 'curves': {'cf': {'x': grid[np.isfinite(mean)], 'y': mean[np.isfinite(mean)]}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    d = PH.csv(PH.ROOT / 'references/data/t3a_expt.csv')
    RP.reference(ax, d['x_mm'] / 1000, d['Cf'] * 1000, points=True, label='measured')
    for (v, k), q in res.items():
        q = dict(q, curves={'cf': {'x': q['curves']['cf']['x'], 'y': np.array(q['curves']['cf']['y']) * 1000}})
        RP.curve(ax, q, 'cf', k, every=(5 if k == 'cut' else 12, 16), label='%s, %s' % (RP.STYLE[k]['label'], {'kOmegaSSTLM': 'SST with transition', 'kkLOmega': 'k-kL-omega'}[v]),
                 marker={'kOmegaSSTLM': RP.STYLE[k]['marker'], 'kkLOmega': '^' if k == 'cut' else 'v'}[v])
    ax.set_ylim(0, 8), ax.set_xlabel('distance from the front edge (m)'), ax.set_ylabel('friction coefficient x 1000 (-)')
    ax.legend(frameon=False)
