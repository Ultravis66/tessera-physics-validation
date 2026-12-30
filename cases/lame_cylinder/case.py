"""Lame: a thick pipe under pressure, and with a hot inside."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Thick pipe under pressure; the same with a hot inside'
ABOUT = '''A steel pipe (radius 0.1 m inside, 0.2 m outside) that cannot get longer. Once with 100 bar inside, once without pressure but 100 K hotter inside than outside.
Hoop stress and widening follow the formulas of Lame, the thermal stress those of Timoshenko and Goodier.'''
VARIANTS = ['pressureFine', 'thermalFine']
EXTRA = ['pressure', 'thermal']
STUDY = ['pressure', 'thermal']                                    # the coarse end of the mesh study
PICTURE_OF = 'pressureFine'
NAMES = {'pressureFine': 'pressure', 'thermalFine': 'thermal', 'pressure': 'pressure, coarse mesh', 'thermal': 'thermal, coarse mesh'}
VARIANT_TEXT = {'pressureFine': '100 bar inside, cells 2.5 mm', 'thermalFine': 'inside 400 K, outside 300 K, no pressure, cells 2.5 mm',
                'pressure': '100 bar inside, cells 5 mm', 'thermal': 'the hot inside, cells 5 mm'}
MESH_TEXT = 'a quarter of the ring, one cell thick (a slab first, then flattened), cells 2.5 mm (40 through the wall); coarse mesh of the study: 5 mm (20 through the wall)'
BOUNDARIES = 'inner: pressure 100 bar (or 400 K); outer: free (300 K); the two cuts: symmetry; plane strain'
NOTES = '''**Cut cells need 2.5 mm cells here (40 through the wall).** With 5 mm the hoop stress at the bore came out 3.3 % too low, outside the tolerance of 3 %; with cells half as large it is 1.6 %. Snapped cells pass with both. The tolerance was fixed before any run and was not changed; the coarse runs stay below as a mesh study.

| mesh | cells | hoop stress, 100 bar | hoop stress, hot inside |
|---|---|---|---|
| cut cells, 5 mm | 947 | -3.3 %, too coarse | +4.0 % |
| cut cells, 2.5 mm | 3,790 | -1.6 % | +2.0 % |
| snapped, 5 mm | 878 | +0.02 % | +0.7 % |
| snapped, 2.5 mm | 3,635 | -0.3 % | +0.5 % |

**Where the error sits.** In the row of cells at the bore: on the coarse cut mesh their hoop stress is up to 1.3 MPa too low (thermal: up to 14 MPa too weak); the cells further in and the widening of the bore are right.
Cut cells at a curved wall give a stress there of first order only, snapped cells do better. For peak stresses at a wall take snapped cells, or smaller cut ones.

A quarter is meshed because nothing would hold a whole ring in its place. The hoop stress at the bore is carried on to the wall by a curve of second order through the first four cells.'''
FIGURE = 'Hoop stress through the wall: under pressure (left) and with the hot inside (right).'
PANELS = 2
A, B, P, E, NU, AL, DT = 0.1, 0.2, 1e7, 2e11, 0.3, 1.2e-5, 100.0


def exact(r, variant):
    if variant.startswith('pressure'):
        return P * A * A / (B * B - A * A) * (1 + B * B / r ** 2)
    k = E * AL * DT / 2 / (1 - NU) / np.log(B / A)
    return k * (1 - np.log(B / r) - A * A / (B * B - A * A) * (1 + B * B / r ** 2) * np.log(B / A))


def spec(variant, kind):
    pressure, h = variant.startswith('pressure'), 0.0025 if variant.endswith('Fine') else 0.005
    ops = G.two_sides(G.annulus_slab(A, B, 0.02)) + [['cut_plane', dict(axis='x', position=0.0, keep='+', cap=True, name='cutx', type='symmetryPlane')],
                                                      ['cut_plane', dict(axis='y', position=0.0, keep='+', cap=True, name='cuty', type='symmetryPlane')]]
    s = [('physics.flow', 'solidstress'), ('px.solidstress.E', E), ('px.solidstress.nu', NU), ('px.solidstress.rho', 7850.0), ('boundaries.cutx.role', 'symmetry'), ('boundaries.cuty.role', 'symmetry')]
    if pressure:
        s += [('boundaries.inner.load', 'pressure'), ('boundaries.inner.pressureLoad', P)]
    else:
        s += [('px.solidstress.thermal', True), ('px.solidstress.alpha', AL), ('px.solidstress.T0', 300.0), ('px.solidstress.Cp', 500.0), ('px.solidstress.kappa', 45.0), ('initial.T', 300.0),
              ('boundaries.inner.thermal', 'temperature'), ('boundaries.inner.T', 300.0 + DT), ('boundaries.outer.thermal', 'temperature'), ('boundaries.outer.T', 300.0)]
    return {'form': 'flat', 'flatten': {'thickness': 0.005}, 'ops': ops, 'types': dict(M.SIDES, cutx='symmetryPlane', cuty='symmetryPlane', inner='wall', outer='wall'), 'mesh': {'maxCellSize': h},
            'cores': 1, 'threads': 2, 'limitMinutes': 20, 'only': ['sigma_theta_inner', 'u_r_inner'] if pressure else ['sigma_theta_inner_thermal'],
            'setup': s + [('numerics.residualTarget', 1e-7), ('run.iterations', 60000), ('run.writeEvery', 60000)],
            'view': {'field': 'sigmaEq', 'label': 'von Mises stress', 'unit': 'Pa', 'whole': [0, 0.205, 0, 0.205], 'detail': [0.06, 0.12, 0.06, 0.12]}}


def post(ctx):
    c, _ = ctx.cells()
    r, th = np.hypot(c[:, 0], c[:, 1]), np.arctan2(c[:, 1], c[:, 0])
    s = ctx.field(ctx.time, 'sigma')
    xx, xy, yy = s[:, 0], s[:, 1], s[:, 3]
    hoop = xx * np.sin(th) ** 2 + yy * np.cos(th) ** 2 - 2 * xy * np.sin(th) * np.cos(th)
    near = r < A + (0.01 if ctx.variant.endswith('Fine') else 0.02)
    a = np.polyfit(r[near] - A, hoop[near], 2)
    g = np.linspace(A + 0.0025, B - 0.0025, 20)
    y = np.array([hoop[np.abs(r - v) < 0.0025].mean() for v in g])
    out = {'curves': {'hoop': {'x': g, 'y': y / 1e6}}, 'more': {'largest difference of a cell from the formula (MPa)': np.abs(hoop - exact(r, ctx.variant)).max() / 1e6}}
    if ctx.variant.startswith('thermal'):
        return dict(out, values={'sigma_theta_inner_thermal': a[-1]})
    f, ux, area = ctx.patch_cells('D:x', 'inner', areas=True)
    _, uy = ctx.patch_cells('D:y', 'inner')
    rf = np.hypot(f[:, 0], f[:, 1])
    return dict(out, values={'sigma_theta_inner': a[-1], 'u_r_inner': ((ux * f[:, 0] + uy * f[:, 1]) / rf * area).sum() / area.sum()})


def figure(ax, res):
    import report as RP
    r = np.linspace(A, B, 100)
    for i, v in enumerate(VARIANTS):
        RP.reference(ax[i], r, exact(r, v) / 1e6, label='exact')
        for k in ('snapped', 'cut'):
            if (v, k) in res:
                RP.curve(ax[i], res[(v, k)], 'hoop', k, every=(0 if k == 'cut' else 1, 2))
        ax[i].set_xlabel('radius (m)'), ax[i].set_ylabel('hoop stress (MPa)')
    ax[0].legend(frameon=False)
