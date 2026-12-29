"""Prandtl-Meyer expansion, Mach 2 round a corner of 15 degrees, inviscid."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Mach 2 round a corner of 15 degrees'
ABOUT = '''Air at Mach 2 flows along a wall that falls away by 15 degrees. The flow turns through a fan of expansion waves, gets faster and thinner;
pressure and Mach number behind the fan follow exactly from the Prandtl-Meyer function.'''
VARIANTS = ['main']
MESH_TEXT = 'one cell thick, cells 6.3 mm, no layers (no friction)'
NOTES = '''The Mach number is taken as the mean over the even flow between the wall and the fan (20 to 70 % of the height). In a layer of a few cells on the
wall it is about 1.5 % lower on both meshes, although the pressure there is right: the corner makes a little heat in the first cells, and the flow carries it along the wall.
This is the numerics of the corner, the same for both mesh kinds. A first try with the probes 20 mm above the wall sat inside that layer and missed by 1.5 %.'''
FIGURE = 'Pressure on the wall over the pressure of the stream; the corner is at x = 0.'
P1, T1, TH, P21, M2 = 101325.0, 288.15, np.radians(15), 0.3930678, 2.598446
A1 = np.sqrt(1.4 * 287.05 * T1)


def spec(variant, kind):
    u = 2 * A1
    return {'form': 'flat', 'flatten': {'thickness': 0.00625}, 'ops': G.two_sides(G.expansion(0.3, 1.0, 0.6, 0.3, 0.05, 15.0)), 'mesh': {'maxCellSize': 0.00625},
            'types': dict(M.SIDES, solid='wall', ramp='wall', inlet='patch', outlet='patch', top='patch'), 'cores': 2, 'limitMinutes': 15,
            'setup': [('physics.flow', 'supersonic'), ('physics.inviscid', True), ('physics.fluid', 'air'), ('boundaries.inlet.role', 'supersonicInlet'), ('boundaries.inlet.velocity', [u, 0, 0]),
                      ('boundaries.inlet.p', P1), ('boundaries.inlet.T', T1), ('boundaries.outlet.role', 'supersonicOutlet'), ('boundaries.top.role', 'supersonicOutlet'),
                      ('boundaries.bottom.role', 'supersonicOutlet'),
                      ('initial.U', [u, 0, 0]), ('initial.p', P1), ('initial.T', T1), ('numerics.pseudoCo', 0.2), ('run.steadyBand', 0.002), ('run.iterations', 8000), ('run.writeEvery', 8000)],
            'monitors': [{'kind': 'surface', 'name': 'pramp', 'patches': ['ramp'], 'field': 'p', 'operation': 'areaAverage'}],
            'view': {'field': 'Ma', 'detail': [-0.08, 0.12, -0.06, 0.08]}}


def post(ctx):
    b = ctx.data.grid.GetBounds()
    z = 0.5 * (b[4] + b[5])
    out = []
    for name in ('solid', 'ramp'):
        c, p = ctx.patch_cells('p', name)
        out += list(zip(c[:, 0], p / P1))
    out = np.array(sorted(out))
    c, p, area = ctx.patch_cells('p', 'ramp', areas=True)
    w = (c[:, 0] > 0.5) & (c[:, 0] < 0.98)
    # the even flow between the wall and the last wave of the fan (22.6 degrees above the wall), from 20 to 70 % of that height
    x, share = (v.ravel() for v in np.meshgrid(np.linspace(0.6, 0.95, 30), np.linspace(0.2, 0.7, 11)))
    m = ctx.probe('Ma', np.stack([x, -x * np.tan(TH) + share * x * np.tan(np.arcsin(1 / M2)), np.full_like(x, z)], 1))
    x = np.linspace(0.6, 0.95, 30)
    near = ctx.probe('Ma', np.stack([x, -x * np.tan(TH) + 0.01, np.full_like(x, z)], 1))
    return {'values': {'p2_over_p1': (p[w] * area[w]).sum() / area[w].sum() / P1, 'M2': np.nanmean(m)}, 'more': {'Mach number 10 mm above the wall': np.nanmean(near)},
            'curves': {'p': {'x': out[:, 0], 'y': out[:, 1]}}}


def figure(ax, res):
    import report as RP
    RP.reference(ax, [-0.3, 0, 0, 1], [1, 1, P21, P21], label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'p', k, every=(0 if k == 'cut' else 4, 8))
    ax.set_xlabel('x (m)'), ax.set_ylabel('wall pressure / pressure of the stream (-)')
    ax.legend(frameon=False)
