"""Parshall flume: flow rate from one water level."""
import numpy as np

import two_fluids as V

TITLE = 'Parshall flume: how farms measure water'
ABOUT = '''A channel gets narrower, its floor drops and rises again. The water has to run through the narrow part as fast as it can, and then one reading of the water level in front
of it gives the flow rate. Thousands of canals are measured this way, with a formula of a standard (ISO 9826).'''
VARIANTS = ['q1', 'q2']
VARIANT_TEXT = {'q1': 'flow rate 1.0 m3/s', 'q2': 'flow rate 2.0 m3/s'}
MESH_TEXT = 'half of the flume (symmetry in the middle), 15.9 m long, throat 2.4 m wide; cells 100 mm in the water, 50 mm in the narrow part, 25 mm at the water line of the inlet, 200 mm in the air'
NOTES = '''The mesh is coarse: only 7 to 10 cells over the depth of water in the narrow part. With cells half this size one run would have taken more than 6 hours; it was stopped after 9 minutes, before it gave a result.

**The first pair at 1.0 m3/s let in too little water.** The formula gave 0.907 (cut cells) and 0.878 (snapped) of the flow set, but only 98 and 93 % of that water had come in. At this kind of inlet OpenFOAM spreads the flow over the faces by their share of water;
where the water line runs through coarse cells, part of the flow is air. The cells at the water line of the inlet are now 25 mm instead of 100 mm, and 98 to 100 % comes in. The limit and the way the number is taken are as before. The table shows the second pair.

**The misses at 1.0 m3/s stay.** The water stands 12 to 18 mm too low at the gauge, a fraction of one cell (100 mm there, 50 mm in the narrow part). At 2.0 m3/s, where the water is half as deep again, both meshes pass. All four runs stand too low, never too high; a finer mesh, which would show whether that goes away, was not run.'''
FIGURE = 'Water surface along the middle of the flume, with the floor. Black diamonds: level that belongs to the flow rate by the formula of the standard.'
Q, CREST, GAUGE = {'q1': 1.0, 'q2': 2.0}, 0.072, 6.44
YS = (0.1, 0.5, 0.9, 1.3)
END = 60.0
FLOOR = [(0, 0), (4, 0), (5.64, CREST), (8.04, CREST), (8.64, -0.158), (9.56, 0), (15.86, 0)]


def level(q):
    return (q / 6.004) ** (1 / 1.605)


def spec(variant, kind):
    top, q = 1.3, Q[variant]
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                    # noqa: E731
    plan = [dict(kind='start', x=0, y=0, patch='middle'), line(15.86, 0, 'middle'), line(15.86, 2.5, 'outlet')] + [line(x, y, 'walls') for x, y in ((11.86, 2.5), (9.56, 1.35), (8.64, 1.2), (8.04, 1.2), (5.64, 1.68), (4, 2.5), (0, 2.5))] + [line(0, 0, 'inlet')]
    side = [dict(kind='start', x=-1, y=0, patch='floor')] + [line(x, z, 'floor') for x, z in FLOOR + [(17, 0)]] + [line(17, top, 'e1'), line(-1, top, 'air'), line(-1, 0, 'e2')]
    box = lambda size, x0, x1, z0, z1: {'type': 'box', 'cellSize': size, 'centre': [(x0 + x1) / 2, 0, (z0 + z1) / 2], 'lengthX': x1 - x0, 'lengthY': 6, 'lengthZ': z1 - z0}      # noqa: E731
    h = CREST + level(q)
    return {'ops': [['add_outline', dict(rows=plan, thickness=3.0, plane='xy', place=-1.0)], ['rename_patch', dict(patch='back', name='b1')], ['rename_patch', dict(patch='front', name='b2')], ['add_outline', dict(rows=side, thickness=4.0, plane='xz', place=-0.5)], ['rename_patch', dict(patch='back', name='b3')], ['rename_patch', dict(patch='front', name='b4')],
                    ['boolean', dict(operation='intersection', a=['middle', 'outlet', 'walls', 'inlet', 'b1', 'b2'], b=['floor', 'air', 'e1', 'e2', 'b3', 'b4'])]],
            'types': {'middle': 'symmetryPlane', 'walls': 'wall', 'floor': 'wall', 'inlet': 'patch', 'outlet': 'patch', 'air': 'patch'},
            'mesh': {'maxCellSize': 0.2, 'objectRefinements': {'water': box(0.1, -1, 17, -0.3, h + 0.12), 'narrow': box(0.05, 5.6, 8.8, -0.3, h + 0.06), 'inlet': box(0.025, -1, 0.3, h - 0.2, h + 0.12)}},
            'cores': 14, 'threads': 14, 'limitMinutes': 75, 'featureAngle': 5,
            'setup': V.base(998.2, 1.002e-3, 1.2, 1.8e-5, 0.0, [0, 0, -9.81]) + [('physics.turbulence', 'kOmegaSST'), ('initial.fill', 'none')] + V.region(1, 'box', 'phase1', min=[-1, -1, -1], max=[7.5, 9, h]) +
                     [('boundaries.inlet.role', 'channelInlet'), ('boundaries.inlet.flow', q / 2), ('boundaries.inlet.levelGiven', 'free'), ('boundaries.outlet.role', 'channelOutlet'), ('boundaries.outlet.outlet', 'fall'),
                      ('boundaries.air.role', 'atmosphere'), ('run.endTime', END), ('run.deltaT', 0.002), ('run.maxCo', 1.0), ('run.surfaceStep', 'given'), ('run.maxDeltaT', 0.04), ('run.writeInterval', 10.0)],
            'view': {'field': 'U', 'normal': [0, -1, 0], 'u': [1, 0, 0], 'origin': [0, 0.03, 0], 'whole': [0, 15.86, -0.2, 0.8], 'detail': [7, 10, -0.2, 0.8], 'contour': 'alpha.water', 'stretch': True, 'range': [0, 4]}}


def surface(c, x, y):
    """Height of the water over the points (x, y): the depth filled with water in each column, plus the floor."""
    z = np.arange(-0.16, 1.2, 0.01)
    f = np.interp(x, *np.array(FLOOR).T)
    X, Z = np.meshgrid(x, z, indexing='ij')
    a = np.nan_to_num(np.asarray(c.probe('alpha.water', np.stack([X, 0 * X + y, Z], -1).reshape(-1, 3)), float)).reshape(X.shape)
    a[Z < f[:, None]] = 0
    part = np.clip((z[None, :] + 0.005 - f[:, None]) / 0.01, 0, 1)
    return f + (a * 0.01 * part).sum(1)


def post(ctx):
    q = Q[ctx.variant]
    late = ctx.times[-3:]
    h = [np.mean([surface(ctx.at_time(t), np.array([GAUGE]), y)[0] for y in YS]) - CREST for t in late]
    x = np.arange(0.05, 15.8, 0.05)
    flow = 6.004 * h[-1] ** 1.605
    w = ctx.dat('flow_inlet')
    came = float(-w[w[:, 0] > float(ctx.times[-1]) - 10, 1].mean() / 998.2 / (q / 2))
    return {'values': {'flow_by_formula_over_true': flow / q}, 'more': {'water that really came in, over the flow set (last 10 s)': came, 'level at the gauge (m)': float(h[-1]), 'change of the level over the last 10 s (mm)': 1000 * float(h[-1] - h[-2])},
            'curves': {'z': {'x': x, 'y': surface(ctx, x, 0.03)}}}


def figure(ax, res):
    import report as RP
    ax.fill_between(*np.array(FLOOR).T, -0.25, color='0.8')
    for i, ((v, k), q) in enumerate(res.items()):
        RP.curve(ax, q, 'z', k, every=(20 * i, 90), label='%s, %s' % ('cut cells' if k == 'cut' else 'snapped', VARIANT_TEXT[v]))
    RP.reference(ax, [GAUGE] * 2, [CREST + level(Q[v]) for v in VARIANTS], points=True, label='formula of the standard')
    ax.set_ylim(-0.25, 0.8), ax.set_xlabel('distance from the inlet (m)'), ax.set_ylabel('height (m)')
    ax.legend(frameon=False, fontsize=7)
