"""Nusselt: a water film running down a rod."""
import numpy as np
import shapes as G

TITLE = 'Water film running down a rod'
ABOUT = '''Water runs down the outside of a rod of 40 mm, 0.02 kg/s over each metre of the rim. A laminar film with a smooth surface is 0.183 mm thick (Nusselt 1916). The rod is meshed
first; the mesh of the film is one layer of cells drawn out of its wall, so it takes over the cut or snapped faces of that wall.'''
VARIANTS = ['main']
EXTRA = ['coarse']
VARIANT_TEXT = {'coarse': 'cells of 4 mm on the rod'}
MESH_TEXT = 'rod of 40 mm, 300 mm long, cells 2 mm, no layers; the film: one layer of cells 0.5 mm deep on its wall'
BOUNDARIES = 'upper rim: 0.02 kg/(s m) comes in; lower rim: runs off; wall under the film'
FIGURE = 'Thickness of the film along the rod: mean round the rod (lines) and every cell (dots) at the end. The run on cut cells of 2 mm did not get there (its picture below is from 1 s).'
NOTES = '''OpenFOAM's own wall friction for a film makes it 12.6 % too thin on any mesh; the GUI puts that right with a viscosity written 1.5 times as large ("Friction on the wall: laminar film (put right)",
the default). The result here tests that together with the mesh.

**Why the run on cut cells breaks off.** With cells of 4 mm both mesh kinds give the exact thickness ("coarse" above). With 2 mm the film on the cut mesh gets waves (0.1 to 0.35 mm thick) as soon as its front runs down; when it reaches the
lower rim at 1.4 s, spikes grow in the thin sliced cells there, the time step falls below a microsecond and the solver stops at 1.94 s. What was tried on copies of the case:

- One core in place of two: stops at the same time. Five outer loops with relaxation, as the GUI advises for this mesh, or a quarter of the Courant number: the same waves.
- Without surface tension the run goes on to the end, but the waves stay (0.02 to 0.56 mm). So surface tension in the smallest cells is part of the breakdown, not the cause of the waves.
- The snapped mesh, started with a film that is uneven by 30 % at random: the unevenness grows while it runs down (0.11 to 0.31 mm), leaves at the lower rim, and the smooth film of 0.183 mm is left.

So this film makes waves out of any disturbance, as real films on upright walls do; even snapped cells do not disturb it, coarse cells damp it, but fine cut cells of uneven size disturb it all the time. The exact value holds for the smooth film only.
For a film take snapped cells, or cut cells not finer than needed. The film's cut mesh also fails one mesh check (skewness 4.4, one layer drawn out of thin wall faces); the GUI warns of its slanted faces.'''
R, H, GA, REF = 0.02, 0.3, 0.02, 0.0001832194


def spec(variant, kind):
    p = 'px.film.'
    return {'form': '3D', 'run': film_mesh, 'ops': [G.cyl([0, 0, 0], [0, 0, H], R, 'rod', ['bottom', 'top'])], 'types': {'rod': 'wall', 'bottom': 'patch', 'top': 'patch'}, 'mesh': {'maxCellSize': 0.004 if variant == 'coarse' else 0.002},
            'cores': 2, 'threads': 2, 'limitMinutes': 25,
            'setup': [(p + 'gravity', [0, 0, -9.81]), (p + 'start', 1e-4), ('boundaries.top.role', 'filmInlet'), ('boundaries.top.filmFlow', GA), ('boundaries.bottom.role', 'filmOutlet'),
                      ('run.endTime', 3.0), ('run.deltaT', 1e-4), ('run.maxCo', 0.2), ('run.writeInterval', 1.0)],
            'view': {'field': 'delta', 'label': 'thickness of the film', 'unit': 'm', 'normal': [0, 0, 1], 'whole': [-0.021, 0.021, -0.021, 0.021], 'detail': [0.0, 0.021, 0.0, 0.021]}}


def film_mesh(gui, folder, spec, kind, res):
    """The rod is meshed, then "Make the film's mesh" makes the case of the film beside it."""
    import bench as PH
    rod = PH.make_mesh(gui, folder, dict(spec, run=None), kind, res)
    c = {'case': str(rod)}
    for path, value in [('physics.flow', 'film'), ('px.film.wall', 'rod'), ('px.film.side', 'outside'), ('px.film.depth', 5e-4)]:
        gui.post('solve/set', dict(c, path=path, value=value))
    res['mesh']['rod'] = dict(PH.read_status(res['mesh']['status']))
    res['mesh']['filmText'] = gui.post('solve/physics', dict(c, module='film', action='make'))['done']
    rod.rename(folder / 'rod')
    (folder / 'case_film').rename(folder / 'case')              # (the runner looks for the case under this name)
    t = (folder / 'case' / 'STATUS').read_text().strip() if (folder / 'case' / 'STATUS').exists() else PH.check(folder / 'case')
    res['mesh'].update(PH.read_status(t), status=t)
    return folder / 'case'


def post(ctx):
    c, vol = ctx.cells()
    d = ctx.field(ctx.time, 'delta')
    w = (c[:, 2] > 0.02) & (c[:, 2] < H - 0.02)
    mean = (d[w] * vol[w]).sum() / vol[w].sum()
    i = np.argsort(c[:, 2])
    g = np.linspace(0.005, H - 0.005, 59)
    y = np.array([d[np.abs(c[:, 2] - v) < 0.0026].mean() for v in g])
    k = i[::max(1, len(i) // 600)]
    h = ctx.dat('film_volAverage')
    return {'values': {'thickness': mean}, 'more': {'thinnest and thickest cell away from the rims (mm)': '%.4f, %.4f' % (d[w].min() * 1e3, d[w].max() * 1e3),
                                                    'change of the mean thickness over the last second (%)': 100 * (h[-1, 1] / np.interp(h[-1, 0] - 1, h[:, 0], h[:, 1]) - 1)},
            'curves': {'mean': {'x': H - g, 'y': y * 1e3}, 'cells': {'x': H - c[k, 2], 'y': d[k] * 1e3}}}


def figure(ax, res):
    import report as RP
    ax.axhline(REF * 1e3, color='k', lw=1.2, label='Nusselt')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'cells', k, ls='none', marker='.', ms=2, every=1, label='_')
        RP.curve(ax, q, 'mean', k, every=(0 if k == 'cut' else 4 if v == 'main' else 2, 8), label='%s, %s' % (RP.STYLE[k]['label'], '2 mm' if v == 'main' else '4 mm'), color='#56B4E9' if (v, k) == ('coarse', 'snapped') else RP.STYLE[k]['color'])
    ax.set_xlabel('distance from the upper rim (m)'), ax.set_ylabel('thickness of the film (mm)'), ax.set_ylim(0.15, 0.21)
    ax.legend(frameon=False)
