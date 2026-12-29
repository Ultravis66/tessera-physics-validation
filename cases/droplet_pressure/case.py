"""Laplace pressure in a drop at rest."""
import numpy as np
import shapes as G
import two_fluids as V

TITLE = 'Drop at rest: the pressure inside'
ABOUT = '''A water drop of 4 mm floats in air without gravity. Surface tension raises the pressure inside by 2 sigma / R = 70 Pa. The curvature of the surface comes from the
phase fraction, so the solver also makes small false currents; their speed is reported.'''
VARIANTS = ['main']
MESH_TEXT = '3D box of 10 mm, cells 0.25 mm (8 over the radius), no layers; the drop touches no wall, so the two kinds differ only at the outside'
BOUNDARIES = 'all six sides open to the air'
NOTES = '''Both runs miss by about the same amount, 15 to 16 % too low, so the kind of mesh is not the reason. It is not the mesher either: an eighth of the drop on a plain mesh of
cubes made with OpenFOAM's own blockMesh gives the same (59.0 Pa with 0.25 mm cells; a side calculation, not part of the results). Tried there as well:
finer cells: 57.9 Pa with 0.5 mm, 59.0 with 0.25 mm, 61.2 with 0.17 mm, 61.5 with 0.125 mm (16 cells over the radius), still 12 % low, with false currents of about 0.27 m/s;
other schemes for the surface at 0.25 mm: PLIC 58.4, MPLIC 58.5, less compression (0.25 instead of 1) 62.3 Pa. None of them comes within the tolerance of 5 %.
The time step is not the reason: steps left to the Courant number, a fixed 0.02 ms and the GUI's own limit for surface tension (used here) all give 59 Pa. The place where the pressure is taken is not
the reason either: the figure shows it even inside and outside the drop, and this is a full ball in 3D, so 2 sigma / R holds. The cause is not proved. What is left, and likely, is the way the solver gets the curvature from the phase fraction.
For a small drop like this one, count on a pressure that is 10 to 15 % too low.
A smoother start does not help either: Tessera now gives the cells that the drop cuts at the start their true share of water, instead of all or nothing. The pressure went from 58.7 to 59.2 Pa (snapped) and from 59.2 to 59.1 Pa (cut cells). The runs shown have the new start.
The evaluation was corrected on 2026-12-29: it now takes the centres of the cells as OpenFOAM works them out (before, they were up to 0.03 mm off in 74 cells of the cut mesh, less in the snapped one). No number moved by that.'''
FIGURE = 'Pressure against the distance from the middle of the drop.'
R = 0.002


def spec(variant, kind):
    h = 0.005
    return {'form': '3D', 'ops': [G.box([-h] * 3, [h] * 3, ['far'] * 6)], 'types': {'far': 'patch'}, 'mesh': {'maxCellSize': 0.00025}, 'cores': 4, 'limitMinutes': 30,
            'setup': V.base(998.2, 1.002e-3, 1.225, 1.81e-5, 0.07, [0, 0, 0]) + [('boundaries.far.role', 'atmosphere'), ('initial.fill', 'none')] +
            V.region(1, 'sphere', 'phase1', centre=[0, 0, 0], radius=R) + [('run.endTime', 0.02), ('run.deltaT', 1e-6), ('run.writeInterval', 0.005)],
            'monitors': [{'kind': 'volume', 'name': 'umax', 'field': 'magU', 'operation': 'max'}, {'kind': 'probe', 'name': 'pmid', 'field': 'p', 'point': [0.0001, 0.0001, 0.0001]}],
            'view': {'field': 'p', 'normal': [0, 0, 1], 'whole': [-h, h, -h, h], 'detail': [-h, -h / 2, -h, -h / 2], 'contour': 'alpha.water'}}


def post(ctx):
    c, vol = ctx.cells()
    jumps = []
    for t in [x for x in ctx.times if float(x) >= 0.0099]:                 # the mean over the last saved times: the drop swings a little
        a, p, u = ctx.field(t, 'alpha.water'), ctx.field(t, 'p'), ctx.field(t, 'U')
        i, o = a > 0.99, a < 0.01
        jumps.append((p[i] * vol[i]).sum() / vol[i].sum() - (p[o] * vol[o]).sum() / vol[o].sum())
    r = np.linalg.norm(c, axis=1)
    g = np.linspace(0.0001, 0.0045, 45)
    y = [p[np.abs(r - v) < 0.0001].mean() if (np.abs(r - v) < 0.0001).any() else np.nan for v in g]
    um = ctx.mon('umax')[:, 1]
    return {'values': {'dp': np.mean(jumps), 'spurious_speed': um[len(um) // 2:].max()}, 'more': {'pressure jump at the saved times (Pa)': [round(float(j), 2) for j in jumps]},
            'curves': {'p': {'x': g * 1000, 'y': np.array(y)}}}


def figure(ax, res):
    import report as RP
    RP.reference(ax, [0, 2, 2, 4.5], [70, 70, 0, 0], label='exact (Young-Laplace)')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'p', k, every=(0 if k == 'cut' else 3, 6))
    ax.set_xlabel('distance from the middle (mm)'), ax.set_ylabel('pressure (Pa)')
    ax.legend(frameon=False)
