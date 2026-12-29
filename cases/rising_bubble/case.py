"""Hysing benchmark, test case 1: rising bubble in 2D."""
import numpy as np
import shapes as G
import more_shapes as M
import two_fluids as V

TITLE = 'Rising bubble (benchmark of Hysing)'
ABOUT = '''A light bubble of 0.5 m rises in a heavier liquid, in 2D. Surface tension holds it together; it flattens and reaches a steady speed. Three research codes
agree on speed, place and shape to better than 0.5 %.'''
VARIANTS = ['main']
MESH_TEXT = 'one cell thick, cells 6.3 mm (80 over the bubble), no layers'
BOUNDARIES = 'bottom and top: walls; left and right: slip walls'
NOTES = '''The shape passes, speed and place miss, by the same amount on both meshes. It is not the mesh: the same problem on a plain mesh of squares made with OpenFOAM's own blockMesh
gives the same speed error (-3.8 % with 6.25 mm squares, -2.3 % with 12.5 mm; side calculations, not part of the results). Finer squares make it worse, not better.
The reason found there is the setting that keeps the surface sharp (interface compression 1, the usual value and what the GUI fills in). With 0.25 the speed error falls from -3.8 to -1.7 % on 6.25 mm
and from -2.3 to -1.1 % on 12.5 mm squares, where the place is then -1.15 % (tolerance 1 %). Half the time step gives -1.9 %, three outer corrections -1.8 %, PLIC -2.2 %, another scheme for the velocity -2.3 %.
The results here keep the usual value: choosing the setting that fits the answer would not be a test.

Earlier steps: with the time step left to the Courant number (steps of 5 ms) the bubble was 9 to 10 % too slow; that is longer than surface tension allows (about 2.6 ms on 12.5 mm cells). The GUI now limits
the step by itself. With 12.5 mm cells the speed was within 3 % (-2.1 % cut, -1.9 % snapped) and the place was not (-1.3 and -1.4 %).
The evaluation of the shape was changed after the first results: the 0.5 line was drawn through triangles, which makes it zigzag. On a perfect circle that gave 0.977 instead of 1; drawn through squares it
gives 0.998. This moved the shape from -2.2 to -0.4 % (cut) and from -2.1 to -0.5 % (snapped), from a miss to a pass.
The evaluation was corrected on 2026-12-29: it now takes the centres of the cells as OpenFOAM works them out (before, they were up to 0.5 mm off in 3 cells of the cut mesh, less in the snapped one). No number moved by that.
Both runs were made again with a newer Tessera that gives the cells the bubble cuts at the start their true share, instead of all or nothing: speed and place moved by less than 0.1 %.'''
FIGURE = 'Rise speed of the bubble over time; black: the largest speed of the reference and its time.'


def spec(variant, kind):
    return {'form': 'flat', 'flatten': {'thickness': 0.00625}, 'ops': [G.box([0, 0, 0], [1, 2, 0.03125], ['left', 'right', 'bottom', 'top', 'back', 'front'])],
            'types': dict(M.SIDES, left='wall', right='wall', bottom='wall', top='wall'), 'mesh': {'maxCellSize': 0.00625}, 'cores': 4, 'limitMinutes': 60,
            'setup': V.base(1000.0, 10.0, 100.0, 1.0, 24.5, [0, -0.98, 0]) + [('boundaries.left.motion', 'slip'), ('boundaries.right.motion', 'slip'), ('initial.fill', 'level'), ('initial.fillLevel', 3.0)] +
            V.region(1, 'cylinder', 'phase2', point1=[0.5, 0.5, -1], point2=[0.5, 0.5, 1], radius=0.25) +
            [('run.endTime', 3.0), ('run.deltaT', 1e-4), ('run.writeInterval', 0.025)],
            'view': {'field': 'U', 'whole': [0, 1, 0, 2], 'detail': [0, 0.2, 0, 0.15], 'contour': 'alpha.water'}}


def post(ctx):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    c, vol = ctx.cells()
    t, v, y, circ = [], [], [], []
    # the cells away from the walls stand in rows and columns: put them in a table, so that the 0.5 line is drawn through squares (through triangles it zigzags and comes out up to 2 % too long)
    inside = (np.abs(c[:, 0] - 0.5) < 0.47) & (np.abs(c[:, 1] - 1) < 0.95)
    row = lambda q: np.cumsum(np.r_[0, np.diff(np.sort(q)) > 0.002])[np.argsort(np.argsort(q))]
    i, j = row(c[inside, 0]), row(c[inside, 1])
    order = np.lexsort((i, j))
    xs, ys = [np.bincount(n, q) / np.bincount(n) for n, q in ((i, c[inside, 0]), (j, c[inside, 1]))]
    assert len(order) == len(xs) * len(ys), 'the cells do not form a table'
    for s in ctx.times:
        if float(s) == 0:
            continue
        g = (1 - ctx.field(s, 'alpha.water')) * vol
        t.append(float(s)), v.append((g * ctx.field(s, 'U')[:, 1]).sum() / g.sum()), y.append((g * c[:, 1]).sum() / g.sum())
        # shape: circumference of the circle of the same area over the length of the 0.5 line
        f = plt.figure()
        cs = f.gca().contour(xs, ys, ctx.field(s, 'alpha.water')[inside][order].reshape(len(ys), len(xs)), [0.5])
        seg = max(cs.allsegs[0], key=len)
        plt.close(f)
        area = 0.5 * abs(np.sum(seg[:-1, 0] * seg[1:, 1] - seg[1:, 0] * seg[:-1, 1]))
        circ.append(2 * np.sqrt(np.pi * area) / np.hypot(*np.diff(seg, axis=0).T).sum())
    t, v, y, circ = map(np.array, (t, v, y, circ))
    k = np.argmax(v)
    return {'values': {'v_max': v[k], 'y_c(3 s)': np.interp(3.0, t, y), 'circularity_min': circ[t > 0.2].min()}, 'more': {'time of the largest speed (s), reference 0.92': t[k]},
            'curves': {'v': {'x': t, 'y': v}, 'y': {'x': t, 'y': y}, 'c': {'x': t, 'y': circ}}}


def figure(ax, res):
    import report as RP
    ax.axhline(0.2417, color='k', lw=1)
    ax.plot([0.9213], [0.2417], 'ko', mfc='none', ms=10, label='reference: largest speed')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'v', k, every=(0 if k == 'cut' else 6, 12))
    ax.set_xlabel('time (s)'), ax.set_ylabel('rise speed (m/s)'), ax.set_ylim(0, 0.27)
    ax.legend(frameon=False)
