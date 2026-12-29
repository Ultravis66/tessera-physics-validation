"""A drop of a third liquid on the boundary between two others."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Drop of one liquid between two others'
ABOUT = '''A round column of a third liquid sits on the boundary between two others. All three weigh the same and pull at each other equally hard, so at rest the three boundaries meet at 120 degrees and the column has become a lens of two arcs.
Its length follows from its area alone (Neumann's triangle).'''
VARIANTS = ['main']
EXTRA = ['aligned', 'unshifted', 'coarse']
VARIANT_TEXT = {'main': 'cells 10 mm', 'aligned': 'cells 10 mm, cut cells only: start shapes moved by 3.33 mm in x and y, so that the boundary of the two liquids lies on cell faces', 'unshifted': 'cells 10 mm, cut cells only: "Grid shift" 0 instead of 0.333 in the mesh settings, so that the same boundary lies on cell faces', 'coarse': 'cells 20 mm'}
MESH_TEXT = 'slice one cell thick, 1 m x 0.7 m, cells 10 mm'
BOUNDARIES = 'walls all round'
NUMERICS = 'transient, three liquids of 1 kg/m3 and 0.08 Pa s, 1 N/m between each two (numbers chosen so that the lens comes to rest within seconds), no gravity'
NOTES = '''Both meshes miss the tolerance of 5 %: the lens is 5.5 % (snapped) and 15.5 % (cut cells) too short. Two things add up.
**The tips are blunt.** The three liquids should meet in a sharp corner of 120 degrees. The solver smears each boundary over two or three cells, so the thin ends of the lens are lost. This is the 5.5 %. Cells twice as large give 6.4 %, so finer cells help only slowly.
**The place in the grid matters more than the kind of mesh.** The two outer liquids meet along y = 0. In the snapped mesh cell faces lie there. In the cut mesh the grid is shifted by a third of a cell, and the boundary runs through a row of cells: the lens turns out lopsided, too short, and still changes its length at the end of the run.
Checked with a third set-up ("aligned"): the same cut mesh, but the start shapes moved by a third of a cell, so that the boundary lies on cell faces. The lens is then 5.4 % too short, as on the snapped mesh.
**What to do about it:** set "Grid shift" to 0 in the mesh settings (fourth set-up, "unshifted"). The boundary then lies on cell faces without moving anything, and the lens is 5.5 % too short. That is the advice for liquids that rest on each other with cut cells.
The rough start is not the reason. The main runs were repeated with a newer Tessera that gives each cell which a start shape cuts its true share of the liquid, instead of all or nothing: 15.5 % too short instead of 15.6 % with cut cells, 5.5 % as before with snapped ones. So it is the run itself that treats a flat boundary inside a row of cells worse than one on cell faces. "aligned" and "coarse" are from the older version.
In none of the runs do the liquids come to rest: false currents of 4 to 9 cm/s stay at the boundaries, a known weakness of this way to calculate surface tension. The area of the lens is kept to the last digit.
The extra set-ups were made after the first result was seen. The results that count are the first ones.'''
FIGURE = 'Outline of the lens (share of its liquid 0.5) at the end; black: the two arcs that meet at 120 degrees.'
R0, LEN = 0.15, 0.4154916
ARC = LEN / 2 / math.sin(math.pi / 3)


def place(variant):
    return 0.01 / 3 if variant == 'aligned' else 0.0


def spec(variant, kind):
    h, s = 0.02 if variant == 'coarse' else 0.01, place(variant)
    p, r = 'px.multiphase_vof.', 'px.surface.regions.'
    fluids = [q for i, n in enumerate(('lower', 'upper', 'lens'), 1) for q in ((p + 'phases.r%d.name' % i, n), (p + 'phases.r%d.rho0' % i, 1.0), (p + 'phases.r%d.mu' % i, 0.08))]
    return {'form': 'flat', 'flatten': {'thickness': 0.01}, 'ops': [G.box([-0.5, -0.35, 0], [0.5, 0.35, 4 * h], ['wall', 'wall', 'wall', 'wall', 'back', 'front'])], 'types': dict(M.SIDES, wall='wall'), 'mesh': dict({'maxCellSize': h}, **({'rootBoxShift': 0.0} if variant == 'unshifted' else {})),
            'cores': 2, 'threads': 2, 'limitMinutes': 45,
            'setup': [('physics.flow', 'multiphase_vof'), ('physics.turbulence', 'laminar'), ('physics.gravity', [0, 0, 0])] + fluids
                     + [(p + 'sigma_r1_r2', 1.0), (p + 'sigma_r1_r3', 1.0), (p + 'sigma_r2_r3', 1.0), (p + 'base', 'r2'), ('initial.fill', 'none'), ('initial.U', [0, 0, 0]),
                        ('+surface.regions', 'box'), (r + 'r1.fluid', 'r1'), (r + 'r1.min', [-1, -1, -1]), (r + 'r1.max', [1, s, 1]),
                        ('+surface.regions', 'cylinder'), (r + 'r2.fluid', 'r3'), (r + 'r2.point1', [s, s, -1]), (r + 'r2.point2', [s, s, 1]), (r + 'r2.radius', R0),
                        ('run.endTime', 3.0), ('run.writeInterval', 0.25)],
            'view': {'field': 'alpha.lens', 'label': 'share of the lens liquid', 'unit': '-', 'whole': [-0.5, 0.5, -0.35, 0.35], 'detail': [0.1, 0.3, -0.07, 0.07], 'range': [0, 1], 'ticks': 3}}


def cross(s, a):
    """Where a falls through 0.5 for the last time."""
    i = np.where((a[:-1] >= 0.5) & (a[1:] < 0.5))[0]
    return s[i[-1]] + (a[i[-1]] - 0.5) / (a[i[-1]] - a[i[-1] + 1]) * (s[i[-1] + 1] - s[i[-1]]) if len(i) else np.nan


def reach(ctx, time, angle):
    s, o = np.linspace(0, 0.3, 601), place(ctx.variant)
    c, z = np.array([math.cos(angle), math.sin(angle)]), float(ctx.cells()[0][0, 2])
    return cross(s, ctx.at_time(time).probe('alpha.lens', np.stack([o + s * c[0], o + s * c[1], 0 * s + z], 1)))


def post(ctx):
    late = [x for x in ctx.times if float(x) > 0][-6:]
    fast = float(np.linalg.norm(ctx.field(late[-1], 'U'), axis=1).max())
    span = [reach(ctx, x, 0.0) + reach(ctx, x, math.pi) for x in late]
    ang = np.radians(np.arange(0, 360, 6.0))
    r = np.array([reach(ctx, late[-1], a) for a in ang])
    thick = reach(ctx, late[-1], math.pi / 2) + reach(ctx, late[-1], -math.pi / 2)
    return {'values': {'lens_length': span[-1]}, 'more': {'highest speed at the end, exact 0 (m/s)': '%.3f' % fast, 'length at the last six saved times (m)': ', '.join('%.4f' % x for x in span), 'thickness in the middle (m), exact %.4f' % (2 * ARC * (1 - math.cos(math.pi / 3))): '%.4f' % thick},
            'curves': {'edge': {'x': r * np.cos(ang), 'y': r * np.sin(ang)}}}


def figure(ax, res):
    import report as RP
    a = np.linspace(-math.pi / 3, math.pi / 3, 100)
    x, y = ARC * np.sin(a), ARC * (np.cos(a) - math.cos(math.pi / 3))
    RP.reference(ax, np.r_[x, x[::-1]], np.r_[y, -y[::-1]], label='arcs at 120 degrees')
    for (v, k), q in res.items():
        if v == 'main':
            RP.curve(ax, q, 'edge', k, ls='none', every=(0 if k == 'cut' else 1, 2))
    ax.set_aspect('equal'), ax.set_xlabel('x (m)'), ax.set_ylabel('y (m)')
    ax.legend(frameon=False, loc='center')
