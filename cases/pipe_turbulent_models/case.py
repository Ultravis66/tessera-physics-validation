"""Turbulent pipe flow, Re 100 000, five RAS models."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Turbulent pipe, Re 100 000: the RAS models'
ABOUT = '''Water flows at 1 m/s through a smooth pipe of 0.1 m. The pressure drop of the developed flow is known from measurements (Prandtl's friction law,
friction factor 0.0180). The same meshes are run with five turbulence models, all with wall functions. The speed on the axis is reported without a verdict.'''
VARIANTS = ['kOmegaSST', 'kEpsilon', 'realizableKE', 'RNGkEpsilon', 'SpalartAllmaras']
VARIANT_TEXT = {'kOmegaSST': 'k-omega SST', 'kEpsilon': 'standard k-epsilon', 'realizableKE': 'realizable k-epsilon', 'RNGkEpsilon': 'RNG k-epsilon', 'SpalartAllmaras': 'Spalart-Allmaras'}
EXTRA = ['SpalartAllmarasFine', 'SpalartAllmarasFineLong']
VARIANT_TEXT['SpalartAllmarasFine'] = 'Spalart-Allmaras, cells half as large (first cell as before), for information'
VARIANT_TEXT['SpalartAllmarasFineLong'] = 'as the one before, run on to 4,000 steps to check the memory'
MESH_TEXT = 'wedge of 2 degrees, one cell thick, 10 m long; cells 5 mm (10 over the radius) with 2 wall layers, first cell 1.7 mm (centre at y+ 40)'
NOTES = '''The section of the pipe is a rectangle in the wedge, so the wall runs along the grid: the cut mesh differs from the snapped one only by the layers (offset layers against the planner) and by sliced cells at the axis.

Spalart-Allmaras misses by 6 % on both meshes. With cells half as large and the same height of the first cell it gives +5.7 % (cut) and +4.7 % (snapped), so the mesh is a small part of it.
An earlier run with small cells and a lower first cell gave +4.4 % (cut) and +9.9 % (snapped): with wall functions this model depends on the height of the first cell. The miss stays.

Memory: the run of Spalart-Allmaras with small cut cells was marked LEAK? (1.4 MB per 100 steps over 1,424 steps). The raw readings jump between 762 and 815 MB, but the lowest level does not rise.
The same case run on to 4,000 steps is steady (-0.5 MB per 100 steps; lowest reading 763 MB near step 1,000 and 762 MB at the end). So this was a false alarm of the test, not a leak.'''
MEMORY_NOTE = 'pipe_turbulent_models SpalartAllmarasFine cut was marked LEAK? over 1,424 steps. Run on to 4,000 steps (SpalartAllmarasFineLong) it is steady, and its lowest reading does not rise: a false alarm.'
FIGURE = 'Friction factor of each model against the friction law (black) with the tolerance of 5 % (grey).'
D, U, RHO, MU, F = 0.1, 1.002, 998.2, 1.002e-3, 0.018


def spec(variant, kind):
    b = 'boundaries.inlet.'
    long, variant = variant.endswith('Long'), variant.replace('Long', '')
    fine, variant = variant.endswith('Fine'), variant.replace('Fine', '')
    return {'info': fine, 'form': 'round', 'flatten': {'angle': 2.0}, 'ops': G.half_pipe(0.05, 10.0, 0.01 if fine else 0.02), 'types': dict(M.SIDES, axis='symmetryPlane', wall='wall', inlet='patch', outlet='patch'),
            'mesh': dict({'maxCellSize': 0.0025 if fine else 0.005}, **M.layers(kind, 'wall', 1 if fine else 2, 1.2, 0.0017)), 'cores': 4, 'limitMinutes': 30, 'threads': 4,
            'setup': [('physics.turbulence', variant), ('physics.fluid', 'water'), (b + 'role', 'velocityInlet'), (b + 'speed', U), (b + 'intensity', 0.05), (b + 'lengthScale', 0.007),
                      ('boundaries.outlet.role', 'pressureOutlet'), ('initial.U', [U, 0, 0]), ('numerics.residualTarget', 1e-6), ('run.iterations', 4000 if long else 5000), ('run.writeEvery', 4000 if long else 5000)] + ([('run.steadyStop', False), ('numerics.residualTarget', 1e-12)] if long else []),
            'monitors': [{'kind': 'surface', 'name': 'pin', 'patches': ['inlet'], 'field': 'p', 'operation': 'areaAverage'}],
            'view': {'field': 'U', 'whole': [0, 10, 0, 0.05], 'detail': [5, 5.06, 0, 0.0505], 'stretch': True}}


def post(ctx):
    x = np.linspace(0.5, 9.5, 37)
    p = np.array([ctx.plane_average('p', [a + 0.0011, 0, 0], [1, 0, 0]) for a in x])
    f = (np.interp(6, x, p) - np.interp(8, x, p)) / 2.0 * D / (0.5 * RHO * U ** 2)
    pts, conn, cd = ctx.plane([8.0011, 0, 0], [1, 0, 0], cells=False)
    u, r = np.asarray(ctx.values(cd, 'U:x')), np.hypot(pts[:, 1], pts[:, 2])
    i = np.argsort(r)
    c, yp = ctx.patch_cells('yPlus', 'wall') if False else (None, None)
    return {'values': {'friction_factor': f, 'u_centre_over_bulk': u[i[:3]].mean() / U}, 'curves': {'u': {'x': r[i], 'y': u[i] / U}, 'p': {'x': x, 'y': p}}}


def figure(ax, res):
    ax.axhspan(0.95 * F, 1.05 * F, color='#e9e8e2', zorder=0)
    ax.axhline(F, color='k', lw=1.2, label='friction law')
    import report as RP
    for k in ('snapped', 'cut'):
        s = RP.STYLE[k]
        pts = [(i + (0.1 if k == 'cut' else -0.1), next((q['value'] for q in res[(v, k)]['comparison'] if q['name'] == 'friction_factor'), None)) for i, v in enumerate(VARIANTS) if (v, k) in res]
        pts = [q for q in pts if q[1]]
        ax.plot([q[0] for q in pts], [q[1] for q in pts], ls='none', marker=s['marker'], color=s['color'], mfc='none', ms=9, mew=1.8, label=s['label'])
    ax.set_xticks(range(len(VARIANTS)))
    ax.set_xticklabels(['k-omega\nSST', 'k-epsilon', 'realizable\nk-epsilon', 'RNG\nk-epsilon', 'Spalart-\nAllmaras'])
    ax.set_ylabel('friction factor (-)'), ax.set_ylim(0.015, 0.021)
    ax.legend(frameon=False)
