"""A wire warmed by an electric current."""
import numpy as np
import shapes as G

TITLE = 'Wire warmed by a current'
ABOUT = '''A piece of wire (4 mm thick, 10 mm long) has 0.02 V between its ends. The current heats it evenly by 4 MW/m3; its surface is held at 300 K. The axis is then warmer by
q R^2 / (4 kappa) = 0.2 K, and the current is conductivity x field x section = 25.1 A.'''
VARIANTS = ['main']
MESH_TEXT = '3D wire, cells 0.2 mm (20 across), no layers'
BOUNDARIES = 'ends: 0.02 V and 0 V, no heat through them; wall: 300 K, insulated for the current'
FIGURE = 'Warming over the radius in the middle of the wire.'
NOTES = '''The current is added up over the faces of one end (conductivity x voltage difference to the cell / distance x area); that is the sum of the solver's own current field too.
The solver works the voltage out once, in the first step, with two passes. A run with eleven passes changed the current by 0.01 %. The solver has this model from OpenFOAM 14 on.'''
R, L, SIG, KAP, V = 0.002, 0.01, 1e6, 20.0, 0.02


def spec(variant, kind):
    return {'form': '3D', 'ops': G.pipe(R, L), 'types': {'wall': 'wall', 'inlet': 'patch', 'outlet': 'patch'}, 'mesh': {'maxCellSize': 0.0002}, 'cores': 1, 'threads': 2, 'limitMinutes': 15,
            'setup': [('physics.flow', 'solid'), ('px.solid.rho', 8000.0), ('px.solid.Cp', 500.0), ('px.solid.kappa', KAP), ('px.solid.source', 'electric'), ('px.solid.sigma', SIG),
                      ('boundaries.inlet.role', 'wall'), ('boundaries.outlet.role', 'wall'), ('boundaries.inlet.electric', 'voltage'), ('boundaries.inlet.V', V),
                      ('boundaries.outlet.electric', 'voltage'), ('boundaries.outlet.V', 0.0), ('boundaries.wall.thermal', 'temperature'), ('boundaries.wall.T', 300.0), ('initial.T', 300.0),
                      ('numerics.residualTarget', 1e-9), ('run.iterations', 400), ('run.writeEvery', 400)],
            'monitors': [{'kind': 'probe', 'name': 'axis', 'field': 'T', 'point': [L / 2, 1e-6, 1e-6]}],
            'view': {'field': 'T', 'normal': [1, 0, 0], 'u': [0, 1, 0], 'whole': [-0.0021, 0.0021, -0.0021, 0.0021], 'detail': [0, 0.0021, 0, 0.0021], 'ticks': 5}}


def post(ctx):
    r = np.linspace(0, 0.98, 50) * R
    p = np.stack([np.full_like(r, L / 2), r * np.cos(0.3), r * np.sin(0.3)], 1)
    t = ctx.probe('T', p) - 300
    _, area, g = ctx.wall_gradient('phi', 'inlet', V)
    _, area2, g2 = ctx.wall_gradient('phi', 'outlet', 0.0)
    return {'values': {'dT_axis': float(ctx.mon('axis')[-1, 1] - 300), 'current': SIG * (g * area).sum()}, 'more': {'current out of the other end (A)': -SIG * (g2 * area2).sum()}, 'curves': {'T': {'x': r * 1000, 'y': t}}}


def figure(ax, res):
    import report as RP
    r = np.linspace(0, R, 100)
    RP.reference(ax, r * 1000, SIG * (V / L) ** 2 / 4 / KAP * (R ** 2 - r ** 2), label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'T', k, every=(0 if k == 'cut' else 3, 6))
    ax.set_xlabel('distance from the axis (mm)'), ax.set_ylabel('warmer than the surface (K)')
    ax.legend(frameon=False)
