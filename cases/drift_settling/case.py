"""A suspension that settles in a closed column (drift flux)."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Settling suspension'
ABOUT = '''A closed column holds water with 10 % of fine solids, evenly mixed. The solids sink, and a sharp front between clear water and suspension moves down from the top.
Its speed is the sinking speed of the solids at 10 %, known from the settling law that the model is given (Kynch 1952). The case tests whether the front stays sharp and moves at the right speed.'''
VARIANTS = ['main']
MESH_TEXT = 'column of 100 mm diameter and 200 mm height, cells 5 mm, no wall layers'
BOUNDARIES = 'closed all round; the side wall lets the mixture slip'
NUMERICS = 'transient, flow "Settling mixture" (drift flux), law "simple" with 1 mm/s for a grain by itself and exponent 2, laminar'
NOTES = '''The height of the front is where the mean share of solids over a layer of 5 mm crosses 5 %, half of the start value. Its speed is the slope of a straight line through the heights saved every 10 s from 20 to 100 s; the first 20 s are left out, in which the front forms.
**The front falls at the right speed on both meshes, but it stays sharp only with cut cells.** Its width, from 9 % to 1 % of solids, is 9 to 11 mm there (two cells) from 20 to 100 s. On the snapped mesh it grows from 18 to 25 mm, and the bed at the bottom has a heap in the middle, as the pictures show.
Both runs have slow currents that the exact, one-dimensional solution does not have (a few mm/s on average, against 0.57 mm/s of the front). On the snapped mesh the cells are not all of the same height, which may set them off; that was not tested. All solids are still there at the end.
The solids gather at the bottom. How dense they get there was not compared with anything.'''
FIGURE = 'Height of the front (share of solids 5 %); black: exact.'
R, H, RC, RD, A0, A, V = 0.05, 0.2, 1000.0, 2000.0, 0.1, 2.0, 1e-3
SPEED = RC / (A0 * RD + (1 - A0) * RC) * V * 10**(-A * A0)


def spec(variant, kind):
    d = 'px.driftflux.'
    return {'form': '3D', 'ops': G.tank(R, H), 'types': {'wall': 'wall', 'bottom': 'wall', 'top': 'wall'}, 'mesh': {'maxCellSize': 0.005}, 'cores': 3, 'threads': 2, 'limitMinutes': 25,
            'setup': [('physics.flow', 'driftflux'), ('physics.turbulence', 'laminar'), (d + 'rhoSolids', RD), (d + 'rhoLiquid', RC), (d + 'law', 'simple'), (d + 'given', 'speed'), (d + 'speed', V), (d + 'a', A),
                      (d + 'fill', 'uniform'), (d + 'alpha', A0), ('boundaries.wall.motion', 'slip'), ('initial.U', [0, 0, 0]), ('run.endTime', 100.0), ('run.writeInterval', 10.0)],
            'view': {'field': 'alpha.solids', 'label': 'share of solids', 'unit': '-', 'normal': [0, -1, 0], 'whole': [-R, R, 0, H], 'meshNormal': [0, 0, 1], 'detail': [0.0, 0.052, 0.0, 0.052], 'range': [0, 0.2]}}


def post(ctx):
    c, vol = ctx.cells()
    edges = np.linspace(0, H, 41)
    layer = np.clip(np.digitize(c[:, 2], edges) - 1, 0, 39)
    w = np.bincount(layer, vol, 40)
    mid = np.bincount(layer, vol * c[:, 2], 40) / w
    t, z = [], []
    for name in ctx.times:
        if float(name) <= 0:
            continue
        a = np.bincount(layer, vol * ctx.field(name, 'alpha.solids'), 40) / w
        i = int(np.nonzero(a > A0 / 2)[0].max())
        t.append(float(name))
        z.append(H if i == 39 else mid[i] + (a[i] - A0 / 2) / (a[i] - a[i + 1]) * (mid[i + 1] - mid[i]))
    t, z = np.array(t), np.array(z)
    use = t >= 20
    return {'values': {'interface_speed': -np.polyfit(t[use], z[use], 1)[0]}, 'more': {'solids at the end over the start': '%.5f' % ((ctx.field(ctx.times[-1], 'alpha.solids') * vol).sum() / vol.sum() / A0)},
            'curves': {'front': {'x': t, 'y': z * 1000}}}


def figure(ax, res):
    import report as RP
    t = np.linspace(0, 100, 50)
    RP.reference(ax, t, 1000 * (H - SPEED * t), label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'front', k, ls='none', every=1)
    ax.set_xlabel('time (s)'), ax.set_ylabel('height of the front (mm)')
    ax.legend(frameon=False)
