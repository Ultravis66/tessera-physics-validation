"""Graetz problem: laminar pipe flow heated by a wall at a fixed temperature."""
import numpy as np
import more_shapes as M

TITLE = 'Heat transfer in a laminar pipe, wall at a fixed temperature'
ABOUT = '''Water-like liquid (Reynolds number 20, Prandtl number 5) flows through a pipe of 20 mm. The first 0.1 m of the wall is as cold as the liquid,
so the flow is fully developed where the warm wall begins; from there the mean temperature and the heat transfer follow the series of Graetz and Nusselt.'''
VARIANTS = ['main']
EXTRA = ['long']
VARIANT_TEXT = {'long': 'run on to 2,500 steps to check the memory'}
MESH_TEXT = 'wedge of 2 degrees, one cell thick, cells 0.5 mm (20 over the radius), no wall layers'
BOUNDARIES = 'inlet: 0.001 m/s, 290 K; wall for x < 0: 290 K; wall from x = 0: 300 K; outlet: pressure'
NOTES = '''The section of the pipe is a rectangle in the wedge, so the wall runs along the grid: the cut mesh differs from the snapped one only by sliced cells of another height at the wall and the axis.'''
FIGURE = 'Share of the starting temperature difference that is left (mixed mean) over the distance from the start of the warm wall.'
R, U, TIN, TW, CP, RHO, KAPPA = 0.01, 0.001, 290.0, 300.0, 4000.0, 1000.0, 0.8


def spec(variant, kind):
    t = 0.002
    return {'info': variant == 'long', 'form': 'round', 'flatten': {'angle': 2.0}, 'ops': M.pipe_with_run_in(R, 0.1, 0.4, t), 'types': dict(M.SIDES, axis='symmetryPlane', wall='wall', runin='wall', inlet='patch', outlet='patch'),
            'mesh': {'maxCellSize': 0.0005}, 'cores': 2, 'limitMinutes': 15,
            'setup': [('physics.flow', 'compressible'), ('physics.densityLaw', 'constant'), ('physics.rho', RHO), ('physics.turbulence', 'laminar'), ('physics.mu', 1e-3),
                      ('physics.Cp', CP), ('physics.Pr', 5.0), ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', U), ('boundaries.inlet.T', TIN),
                      ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.runin.thermal', 'temperature'), ('boundaries.runin.T', TIN),
                      ('boundaries.wall.thermal', 'temperature'), ('boundaries.wall.T', TW), ('initial.T', TIN), ('initial.U', [U, 0, 0]),
                      ('numerics.residualTarget', 1e-7), ('run.iterations', 4000), ('run.writeEvery', 4000), ('run.steadyBand', 0.001)] + ([('run.steadyStop', False), ('numerics.residualTarget', 1e-14), ('run.iterations', 2500), ('run.writeEvery', 2500)] if variant == 'long' else []),
            'monitors': [{'kind': 'surface', 'name': 'Tout', 'patches': ['outlet'], 'field': 'T', 'operation': 'areaAverage'}],
            'view': {'field': 'T', 'whole': [-0.1, 0.4, 0, 0.01], 'detail': [-0.004, 0.008, 0, 0.0102], 'stretch': True, 'range': [290, 300]}}


def post(ctx):
    x = np.concatenate([np.linspace(0.002, 0.02, 10), np.linspace(0.03, 0.39, 37)])
    tb = np.array([ctx.plane_average('T', [a, 0, 0], [1, 0, 0], 'flux') for a in x])
    th = (tb - TW) / (TIN - TW)
    # the heat balance of the liquid between two sections gives the heat transfer: m cp dTb = h 2 pi R dx (Tw - Tb)
    a, b = (np.interp(v, x, np.log(th)) for v in (0.2, 0.3))
    h = -(b - a) / 0.1 * RHO * U * R * R * CP / (2 * R)
    return {'values': {'Nu_developed': h * 2 * R / KAPPA, 'theta_bulk(z=0.1)': float(np.interp(0.1, x, th))}, 'curves': {'theta': {'x': x, 'y': th}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    d = PH.csv(PH.ROOT / 'references/data/graetz.csv')
    x = d['x/(R Re Pr)'] * R * 100
    RP.reference(ax, x[x < 0.4], d['bulk_theta'][x < 0.4], label='Graetz-Nusselt series')
    for (v, k), q in res.items():
        if v != 'main':             # the longer runs lie on top of these
            continue
        RP.curve(ax, q, 'theta', k, every=(0 if k == 'cut' else 2, 4))
    ax.set_xlabel('distance from the start of the warm wall (m)'), ax.set_ylabel('(mean temperature - wall) / (inlet - wall)')
    ax.legend(frameon=False)
