"""Kirsch: a plate with a round hole, pulled."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Plate with a hole under tension'
ABOUT = '''A steel plate, ten hole diameters wide, is pulled with 10 kPa. At the edge of the hole, square to the pull, the stress is three times as high (Kirsch), 3.03 times for this
width (Heywood). One quarter is meshed, with symmetry on the two cuts.'''
VARIANTS = ['main']
MESH_TEXT = 'one cell thick (a slab first, then flattened); cells 0.1 m, 0.02 m at the hole of 1 m diameter (39 round the quarter)'
BOUNDARIES = 'the two cuts: symmetry; right: stress 10 kPa along x; top and hole: free; plane strain'
FIGURE = 'Stress along the pull above the hole, over the load; black: Kirsch for an endless plate, with its peak of 3.'
NOTES = '''The formula for the finite width, (2 + (1 - d/W)^3) / (1 - d/W), was checked on a teaching page of the Hong Kong Polytechnic University (stress concentration, with Heywood 1952 as its source); the book itself was not at hand.

The value at the edge is carried on to the wall from the cells next to it (a curve of second order through the first 0.1 m).'''
RH, LOAD, W = 0.5, 1e4, 5.0


def spec(variant, kind):
    return {'form': 'flat', 'flatten': {'thickness': 0.1}, 'ops': G.two_sides(G.quarter_plate(W, RH, 0.4)),
            'types': dict(M.SIDES, left='symmetryPlane', bottom='symmetryPlane', right='patch', top='patch', hole='wall'),
            'mesh': {'maxCellSize': 0.1, 'localRefinement': {'hole': {'cellSize': 0.02, 'refinementThickness': 0.3}}}, 'cores': 1, 'threads': 2, 'limitMinutes': 20,
            'setup': [('physics.flow', 'solidstress'), ('px.solidstress.E', 2e11), ('px.solidstress.nu', 0.3), ('px.solidstress.rho', 7850.0), ('boundaries.left.role', 'symmetry'),
                      ('boundaries.bottom.role', 'symmetry'), ('boundaries.right.role', 'wall'), ('boundaries.right.load', 'traction'), ('boundaries.right.traction', [LOAD, 0, 0]),
                      ('boundaries.top.role', 'wall'), ('boundaries.top.load', 'free'), ('boundaries.hole.load', 'free'), ('numerics.residualTarget', 1e-6), ('run.iterations', 10000), ('run.writeEvery', 10000)],
            'view': {'field': 'sigma:xx', 'label': 'stress along the pull', 'unit': 'Pa', 'whole': [0, 2.5, 0, 2.5], 'detail': [0, 0.8, 0.0, 0.8], 'range': [-1e4, 3e4]}}


def post(ctx):
    c, _ = ctx.cells()
    s = ctx.field(ctx.time, 'sigma')[:, 0] / LOAD
    near = (c[:, 0] < 0.06) & (c[:, 1] < RH + 0.1)
    y, x, v = c[near, 1] - RH, c[near, 0], s[near]
    a = np.linalg.lstsq(np.stack([np.ones_like(y), y, y ** 2, x ** 2], 1), v, rcond=None)[0]
    line = c[:, 0] < 0.021
    line &= c[:, 1] < 2.0
    i = np.argsort(c[line, 1])
    return {'values': {'sigma_xx_max/load': a[0]}, 'more': {'largest value in a cell / load': s.max()}, 'curves': {'s': {'x': c[line, 1][i], 'y': s[line][i]}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    d = PH.csv(PH.ROOT / 'references/data/plate_hole.csv')
    RP.reference(ax, d['y'], d['sigma_xx/sigma(x=0)'], label='Kirsch, endless plate')
    for (v, k), q in res.items():
        RP.curve(ax, q, 's', k, ls='none', every=(0 if k == 'cut' else 1, 2))
    ax.set_xlabel('distance from the middle of the hole, square to the pull (m)'), ax.set_ylabel('stress / load (-)')
    ax.legend(frameon=False)
