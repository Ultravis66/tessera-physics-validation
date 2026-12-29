"""Conjugate heat transfer: heat through a thick pipe wall into laminar flow."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Heat through a pipe wall into the flow'
ABOUT = '''A glass pipe (inside radius 10 mm, wall 5 mm) is heated evenly on the outside; the heat goes through the wall into laminar flow. In the developed part the
temperature difference between the outside and the liquid is known: the logarithm law in the wall and Nusselt number 48/11 inside.'''
VARIANTS = ['main']
MESH_TEXT = '3D; fluid cells 1 mm with 3 wall layers; the wall is added in the GUI ("solid behind walls"), 5 cells thick, joined face to face'
BOUNDARIES = 'inlet 0.001 m/s, 300 K; outside of the pipe 1000 W/m2; ends of the wall insulated'
FIGURE = 'Temperature of the outer surface and mean temperature of the liquid along the pipe, over the inlet temperature.'
R, RO, L, U, T0, Q, CP, RHO = 0.01, 0.015, 0.4, 0.001, 300.0, 1000.0, 4000.0, 998.2


def spec(variant, kind):
    o = 'solids.solid.boundaries.wall_top.'
    return {'form': '3D', 'run': fluid_and_wall, 'ops': G.pipe(R, L), 'types': {'wall': 'wall', 'inlet': 'patch', 'outlet': 'patch'}, 'mesh': dict({'maxCellSize': 0.001}, **M.layers(kind, 'wall', 3, 1.2, 2e-4)),
            'cores': 4, 'threads': 4, 'limitMinutes': 60,
            'setup': [('physics.flow', 'compressible'), 
                       ('physics.densityLaw', 'constant'), ('physics.rho', RHO), ('physics.turbulence', 'laminar'), ('physics.mu', 1e-3), ('physics.Cp', CP), ('physics.Pr', 5.0),
                      ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', U), ('boundaries.inlet.T', T0), ('boundaries.outlet.role', 'pressureOutlet'),
                      ('initial.T', T0), ('initial.U', [U, 0, 0]), ('solids.solid.T', T0), (o + 'thermal', 'flux'), (o + 'q', Q),
                      ('numerics.residualTarget', 1e-8), ('run.iterations', 6000), ('run.writeEvery', 6000), ('run.steadyBand', 0.001)],
            'monitors': [{'kind': 'surface', 'name': 'Tout', 'patches': ['outlet'], 'field': 'T', 'operation': 'areaAverage'}, {'kind': 'volume', 'name': 'Tsolid', 'region': 'solid', 'field': 'T', 'operation': 'volAverage'}],
            'view': {'field': 'T', 'normal': [0, 0, 1], 'whole': [0, 0.4, -0.01, 0.01], 'meshNormal': [1, 0, 0], 'detail': [0, 0.0105, 0, 0.0105], 'stretch': True}}


def fluid_and_wall(gui, folder, spec, kind, res):
    import bench as PH
    case, res['mesh']['surface'] = gui.geometry(spec['ops'], folder, 'fluid')
    m = dict(spec['mesh'], renameBoundary={'newPatchNames': {k: {'type': v} for k, v in spec['types'].items()}})
    if kind == 'cut':
        m['cutCell'] = {'enabled': True}
    gui.settings(case, m)
    t = gui.mesh(case, spec['threads'])
    q = PH.read_status(t)
    res['mesh'].update(verdict=q['verdict'], cells=q['cells'], maxSkewness=q['maxSkewness'], maxNonOrthogonality=q.get('maxNonOrthogonality'), status=t)
    r = gui.post('solve/add_solid', {'case': str(case), 'patches': ['wall'], 'thickness': RO - R, 'layers': 5, 'material': 'glass', 'name': 'case', 'folder': str(folder)})
    res['mesh'].update(solidCells=r['cells'], joinedFaceToFace=r['conformal'])
    if not r['meshOK']:
        res['mesh']['verdict'] = 'FAIL solid: ' + str(res['mesh']['verdict'])
    return folder / 'case'


def post(ctx):
    x = np.linspace(0.02, 0.38, 19) + 0.0003
    tb = np.array([ctx.plane_average('T', [a, 0, 0], [1, 0, 0], 'flux') for a in x])
    c, t, a = ctx.patch_cells('T', 'solid:wall_top', areas=True)
    tw = np.array([(t[w] * a[w]).sum() / a[w].sum() for w in (np.abs(c[:, 0] - v) < 0.004 for v in x)])
    b = np.polyfit(x[4:16], tb[4:16], 1)
    j = (x > 0.2) & (x < 0.28)
    out = ctx.plane_average('T', [L - 0.0004, 0, 0], [1, 0, 0], 'flux')
    taken = RHO * U * np.pi * R ** 2 * CP * (out - T0)
    return {'values': {'dT_outer_minus_bulk': (tw - tb)[j].mean(), 'heat_balance': taken / (a.sum() * Q)}, 'more': {'rise of the bulk temperature (K/m)': b[0]},
            'curves': {'bulk': {'x': x, 'y': tb - T0}, 'outer': {'x': x, 'y': tw - T0}}}


def figure(ax, res):
    import report as RP
    x = np.array([0, L])
    rise = Q * 2 * np.pi * RO / (RHO * U * np.pi * R ** 2 * CP) * x
    RP.reference(ax, x, rise, label='exact')
    ax.plot(x, rise + 14.67573, color='k', lw=1.2)
    for (v, k), q in res.items():
        RP.curve(ax, q, 'outer', k, every=(0 if k == 'cut' else 1, 3), label=RP.STYLE[k]['label'] + ', outer surface')
        RP.curve(ax, q, 'bulk', k, every=(0 if k == 'cut' else 1, 3), label=RP.STYLE[k]['label'] + ', liquid', lw=0.9)
    ax.set_xlabel('distance from the inlet (m)'), ax.set_ylabel('temperature above the inlet (K)')
    ax.legend(frameon=False)
