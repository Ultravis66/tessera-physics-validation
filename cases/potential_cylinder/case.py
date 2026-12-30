"""Ideal flow round a cylinder: potentialFoam."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Ideal flow round a cylinder'
ABOUT = '''Flow without viscosity and without eddies round a cylinder of 1 m: the pressure on it is 1 - 4 sin^2, with -3 at the sides. OpenFOAM's potentialFoam solves one equation for it;
errors of the mesh at the wall show directly in the pressure.'''
VARIANTS = ['fine']
EXTRA = ['main']
STUDY = ['main']                                                   # the coarse end of the mesh study
PICTURE_OF = 'fine'
NAMES = {'fine': '', 'main': 'coarse mesh'}
VARIANT_TEXT = {'fine': 'Cells of 0.0125 m at the cylinder.', 'main': 'cells of 0.025 m at the cylinder'}
MESH_TEXT = 'one cell thick (a slab first, then flattened); 20 x 20 m, cells 0.4 m, 0.0125 m at the cylinder (about 250 round it); coarse mesh of the study: 0.025 m (126 round it)'
BOUNDARIES = 'inlet: 1 m/s; outlet: pressure 0; bottom, top: symmetry; cylinder: wall that slips'
NUMERICS = 'potentialFoam with 10 corrections for slanted faces'
FIGURE = 'Pressure coefficient round the cylinder, from the front (0 degrees) to the rear (180 degrees).'
NOTES = '''**This case needs 0.0125 m cells at the cylinder (about 250 round it).** With 0.025 m both meshes were outside the tolerance for the mean difference of the pressure coefficient (0.05); with cells half as large both are inside. The tolerance was fixed before any run and was not changed; the coarse runs stay below as a mesh study.

| mesh | cells | lowest pressure | mean difference round the cylinder | |
|---|---|---|---|---|
| coarse, snapped | 8,520 | -2.2 % | 0.063 | too coarse |
| coarse, cut cells | 7,959 | -0.1 % | 0.067 | too coarse |
| refined, snapped | 26,830 | -1.2 % | 0.037 | **pass** |
| refined, cut cells | 28,216 | -2.6 % | 0.033 | **pass** |

**Where the error comes from.** From the two flanks, ahead and behind (45 to 75 and 105 to 135 degrees): on the coarse meshes the speed next to the wall comes out up to 2.5 % too low there, and the pressure coefficient is 0.11 to 0.15 too high at 60 and 120 degrees.
The mean difference about halves with the cell size: an error of first order in the cells at the wall, on both kinds of mesh. The evaluation itself is not the cause: the exact speed put into the same coarse cells gives 0.005.

The Simulation tab uses potentialFoam only as a start for another run. Here it is a run of its own: the boundaries are set in the form ("Start from a potential flow" on, for its settings), the files written,
and potentialFoam started with "Run a program..." (Mesh tab) with its option -writep.

The pressure compared here comes from the speed (Bernoulli), carried on to the wall from the cells next to it. The pressure file that potentialFoam writes with -writep is another thing: it solves an equation
in which the pressure has no slope at the wall, which is not true on a curved wall, and gives -1.2 (snapped) and +0.8 (cut cells) at the sides of the cylinder where the exact value is -3. The program itself calls it "approximate"; do not use it for loads.'''


ANGLES = np.arange(0, 181, 5.0)


def spec(variant, kind):
    h = 0.025 if variant == 'main' else 0.0125
    return {'form': 'flat', 'flatten': {'thickness': 0.4}, 'ops': G.two_sides(G.slab_cylinder([-10, -10, 0], [10, 10, 1.6], (0, 0), 0.5)),
            'types': dict(M.SIDES, inlet='patch', outlet='patch', bottom='symmetryPlane', top='symmetryPlane', cylinder='wall'),
            'mesh': {'maxCellSize': 0.4, 'localRefinement': {'cylinder': {'cellSize': h, 'refinementThickness': 0.5}}}, 'cores': 1, 'threads': 2, 'limitMinutes': 10,
            'setup': [('physics.turbulence', 'laminar'), ('physics.rho', 1.0), ('physics.mu', 1e-3), ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', 1.0), ('boundaries.outlet.role', 'pressureOutlet'),
                      ('boundaries.cylinder.motion', 'slip'), ('initial.U', [1, 0, 0]), ('initial.potentialFlow', True), ('numerics.nonOrthCorrectors', 10)],
            'programs': [('potentialFoam', {'opt_writep': True})],
            'view': {'field': 'U', 'whole': [-2, 2, -2, 2], 'detail': [0, 0.7, 0, 0.7], 'range': [0, 2]}}


def at_wall(c, q, h):
    """1 - speed^2 carried on to the wall from the cells next to it, every 5 degrees."""
    s = np.hypot(c[:, 0], c[:, 1]) - 0.5
    th = np.degrees(np.arctan2(np.abs(c[:, 1]), -c[:, 0]))
    y = []
    for a in ANGLES:
        w = (s < 3.6 * h) & (np.abs(th - a) < 5)
        d, e = np.radians(th[w] - a), s[w]
        if a in (0, 180):                                           # both halves fall together there
            d = np.abs(d)
        y.append(np.linalg.lstsq(np.stack([np.ones_like(d), e, e * e, d, d * d, d * e], 1), q[w], rcond=None)[0][0])
    return np.array(y)


def post(ctx):
    h = 0.025 if ctx.variant == 'main' else 0.0125
    c, _ = ctx.cells()
    y = at_wall(c, 1 - (ctx.field(ctx.time, 'U') ** 2).sum(1), h)                  # Bernoulli
    z = c[:, 0] + 1j * c[:, 1]
    own = at_wall(c, 1 - np.abs(1 - 0.25 / z ** 2) ** 2, h)
    ref = 1 - 4 * np.sin(np.radians(ANGLES)) ** 2
    f, p, area = ctx.patch_cells('p', 'cylinder', areas=True)
    side = np.abs(np.degrees(np.arctan2(np.abs(f[:, 1]), -f[:, 0])) - 90) < 5
    return {'values': {'Cp_min': y[18], 'Cp_rms': float(np.sqrt(((y - ref) ** 2).mean()))},
            'more': {'Cp_rms of the exact speed put through the same evaluation': float(np.sqrt(((own - ref) ** 2).mean())), 'pressure coefficient at the side from the pressure file of the program (-writep)': (p * area)[side].sum() / area[side].sum() / 0.5}, 'curves': {'cp': {'x': ANGLES, 'y': y}}}


def figure(ax, res):
    import report as RP
    t = np.linspace(0, 180, 200)
    RP.reference(ax, t, 1 - 4 * np.sin(np.radians(t)) ** 2, label='exact')
    for (v, k), q in ((i, q) for i, q in res.items() if i[0] == 'fine'):
        RP.curve(ax, q, 'cp', k, ls='none', every=(0 if k == 'cut' else 1, 2))
    ax.set_xlabel('angle from the front (degrees)'), ax.set_ylabel('pressure coefficient (-)')
    ax.legend(frameon=False)
