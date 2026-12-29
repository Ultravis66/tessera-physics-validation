"""Taylor-Green vortex in two dimensions, in a box turned by 20 degrees."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Decaying vortex in a turned box'
ABOUT = '''One vortex fills a square box of 1 m and slips along its sides. It dies away by viscosity only, keeping its shape: an exact solution of the Navier-Stokes equations. After 2.5 s 37.3 % of its
energy is left. The box is turned by 20 degrees against the grid, so the sides cut the cells at every place, and what the numerical scheme adds or takes away shows directly.'''
VARIANTS = ['h20', 'h10']
EXTRA = ['loops']
VARIANT_TEXT = {'h20': 'cells 0.02 m (50 across), time step 2 ms', 'h10': 'cells 0.01 m, time step 1 ms',
                'loops': 'as h20, with 3 outer loops in each time step in place of the 1 the GUI starts with'}
MESH_TEXT = 'one cell thick (a slab first, then flattened), no layers'
BOUNDARIES = 'all four sides: symmetry (slip)'
NUMERICS = 'transient, backward in time, Courant number 0.1; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate")'
FIGURE = 'Energy that is left over time (left), and how much more that is than the exact solution keeps (right).'
PANELS = 2
NOTES = '''**Why the vortex dies too slowly.** Half the cells and half the time step bring nothing: the energy stays 1 to 2 % too high (its rate of decay is 1.2 to 2.1 % too low). Trials on the coarse cut mesh show where it comes from:
a quarter of the time step gives -0.6 %, two outer loops -0.6 %, three -0.3 %; eight pressure corrections, purely linear convection, no slope limiter or Euler in time change nothing (-1.8 to -2.1 %). With one outer loop
the flow is carried along with the flux of the step before. That error is of first order in time, whatever the time scheme, and it adds energy; it goes with the time step over the cell size, so finer cells with the same Courant number do not help.
For a run that must keep its energy (decaying or oscillating flow, LES) set 2 or 3 outer loops, also at small Courant numbers. The cut mesh misses the limit by a hair with one loop and is well inside with three ("loops" above).'''
NU, ANG = 0.01, np.radians(20)
LAM = 4 * NU * np.pi ** 2


def spec(variant, kind):
    h = {'h10': 0.01}.get(variant, 0.02)
    c, s = '%.10f' % np.cos(ANG), '%.10f' % np.sin(ANG)
    xx, yy = 'pi*(%s*x + %s*y)' % (c, s), 'pi*(%s*y - %s*x)' % (c, s)
    u, v = 'sin(%s)*cos(%s)' % (xx, yy), 'cos(%s)*sin(%s)' % (xx, yy)
    start = '%s*%s + %s*%s, %s*%s - %s*%s, 0' % (c, u, s, v, s, u, c, v)
    return {'form': 'flat', 'flatten': {'thickness': 0.02}, 'ops': G.two_sides(G.tilted_box(1.0, 5 * h, 20.0)), 'types': dict(M.SIDES, wall='symmetry'), 'mesh': {'maxCellSize': h},
            'cores': 1 if h > 0.015 else 2, 'threads': 2, 'limitMinutes': 25,
            'setup': [('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.rho', 1.0), ('physics.mu', NU), ('boundaries.wall.role', 'symmetry'), ('add', {'start': 'formula', 'field': 'U', 'text': start}),
                      ('numerics.timeScheme', 'backward'), ('numerics.accuracy', 'accurate'), ('numerics.pressureCorrectors', 3), ('numerics.outerCorrectors', 3 if variant == 'loops' else 1), ('run.endTime', 2.5), ('run.deltaT', h / 10), ('run.adjustTimeStep', False), ('run.writeInterval', 0.25)],
            'view': {'field': 'U', 'whole': [-0.36, 0.95, -0.01, 1.3], 'detail': [-0.05, 0.25, -0.02, 0.28]}}


def post(ctx):
    _, vol = ctx.cells()
    t, e = [], []
    for x in ['0'] + [y for y in ctx.times if float(y) > 0]:
        u = ctx.field(x, 'U')
        t.append(float(x)), e.append(float(((u ** 2).sum(1) * vol).sum() / vol.sum() / 2))
    t, e = np.array(t), np.array(e)
    return {'values': {'E_end_over_E_start': e[-1] / e[0]}, 'more': {'energy at the start (exact 0.25)': e[0], 'rate of decay, error (%)': 100 * (-np.log(e[-1] / e[0]) / t[-1] / LAM - 1)}, 'curves': {'E': {'x': t, 'y': e / e[0]}}}


def figure(ax, res):
    import report as RP
    t = np.linspace(0, 2.5, 100)
    RP.reference(ax[0], t, np.exp(-LAM * t), label='exact')
    ax[1].axhline(0, color='k', lw=1.2)
    for (v, k), q in res.items():
        x, y = np.array(q['curves']['E']['x']), np.array(q['curves']['E']['y'])
        if v == 'h20':
            RP.curve(ax[0], q, 'E', k, every=(0 if k == 'cut' else 1, 2))
        ax[1].plot(x, 100 * (y / np.exp(-LAM * x) - 1), color=RP.STYLE[k]['color'], ls={'h20': '-', 'h10': '--', 'loops': ':'}[v], label='%s, %s' % (RP.STYLE[k]['label'], {'h20': '0.02 m', 'h10': '0.01 m', 'loops': '0.02 m, 3 loops'}[v]))
    ax[0].set_ylabel('energy / energy at the start (-)'), ax[1].set_ylabel('energy above the exact one (%)')
    for a in ax:
        a.set_xlabel('time (s)'), a.legend(frameon=False, fontsize=8 if a is ax[1] else None)
