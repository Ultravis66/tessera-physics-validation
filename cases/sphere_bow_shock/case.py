"""Bow shock in front of a ball."""
import math

import numpy as np

import more_shapes as M

TITLE = 'Bow shock in front of a ball'
ABOUT = '''A ball flies at two and three times the speed of sound. The air cannot get out of the way in time and piles up in a shock that stands a little in front of the ball. How far in
front is known from wind tunnels, and how high the pressure gets at the nose is known exactly.'''
VARIANTS = ['m3fine', 'm2']
EXTRA = ['m3']                                          # the mesh study: the first mesh at Mach 3
NAMES = {'m3fine': 'Mach 3', 'm2': 'Mach 2', 'm3': 'Mach 3, coarser mesh'}
VARIANT_TEXT = {'m3fine': 'cells 0.05 mm in front of the nose', 'm2': 'cells 0.1 mm in front of the nose', 'm3': 'cells 0.1 mm in front of the nose and twice the time step, for the mesh study'}
MESH_TEXT = 'wedge one cell thick around the line of flight, front side of the ball and a little more; ball radius 10 mm; cells 0.05 mm (Mach 3) or 0.1 mm (Mach 2) in front of the nose, 0.2 mm in the rest of the shock layer, 0.4 mm outside'
FIGURE = 'Pressure on the line through the nose. Dotted: place of the shock by the fit to wind tunnel data.'
NOTES = '''No viscosity, as in the computation it is compared with. The time step is fixed: with the automatic step OpenFOAM's shockFluid counts the two side faces of the wedge as if sound crossed them.

**Mesh study at Mach 3.** The first mesh had cells of 0.1 mm in front of the nose: with cut cells the pressure at the nose came out 1.2 % too low, and 1 % is allowed. With cells half as big and half the time step both kinds of mesh are 0.3 to 0.4 % too low and pass, so that is the result shown.

The shock stands 5 to 8 % further out than the fit to the wind tunnel data. The other computation without viscosity named below found the same: 0.218 of the radius at Mach 3 and 0.354 at Mach 2, here 0.216 and 0.347.'''
R, P1, T1, G, RG = 0.010, 1e4, 220.0, 1.4, 287.05
MACH = {'m3': 3.0, 'm2': 2.0, 'm3fine': 3.0}
END, DT = 2.0e-4, 1.5e-8


def billig(m):
    return 0.143 * math.exp(3.24 / m ** 2)


def pitot(m):
    """Pressure at the nose over the pressure ahead: normal shock, then brought to rest (exact)."""
    return ((G + 1) * m * m / 2) ** (G / (G - 1)) * ((G + 1) / (2 * G * m * m - (G - 1))) ** (1 / (G - 1))


def spec(variant, kind):
    u = MACH[variant] * math.sqrt(G * RG * T1)
    x1, y1 = 0.004, 0.036
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                            # noqa: E731
    top = math.acos(x1 / R)
    rows = [dict(kind='start', x=x1, y=R * math.sin(top), patch='outlet'), line(x1, y1, 'outlet'), line(-0.018, y1, 'inlet'), line(-0.018, 0, 'inlet'), line(-R, 0, 'axis')] + [
        line(R * math.cos(a), R * math.sin(a), 'ball') for a in np.linspace(math.pi, top, 121)[1:]]
    box = lambda size, x0, x, y: {'type': 'box', 'cellSize': size, 'centre': [(x0 + x) / 2, 0, 0.0008], 'lengthX': x - x0, 'lengthY': 2 * y, 'lengthZ': 0.01}       # noqa: E731
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': [['add_outline', dict(rows=rows, thickness=0.0016)]], 'types': dict(M.SIDES, axis='symmetryPlane', ball='wall', inlet='patch', outlet='patch'),
            'mesh': {'maxCellSize': 0.0004, 'objectRefinements': {'nose': box(0.00005 if variant == 'm3fine' else 0.0001, -0.0145, -0.008, 0.005), 'layer': box(0.0002, -0.015, 0.005, 0.026)}},
            'cores': 4, 'threads': 4, 'limitMinutes': 75,
            'setup': [('physics.flow', 'supersonic'), ('physics.time', 'transient'), ('physics.inviscid', True), ('physics.fluid', 'air'), ('boundaries.inlet.role', 'supersonicInlet'), ('boundaries.inlet.velocity', [u, 0, 0]),
                      ('boundaries.inlet.p', P1), ('boundaries.inlet.T', T1), ('boundaries.outlet.role', 'supersonicOutlet'),
                      ('initial.U', [u, 0, 0]), ('initial.p', P1), ('initial.T', T1), ('run.endTime', END), ('run.deltaT', DT / 2 if variant == 'm3fine' else DT), ('run.adjustTimeStep', False), ('run.writeInterval', END / 10)],
            'view': {'field': 'Ma', 'origin': [0, 0, 0], 'whole': [-0.018, 0.004, 0, 0.034], 'detail': [-0.0145, -0.008, 0, 0.005]}}


def post(ctx):
    m = MACH[ctx.variant]
    x = np.arange(-0.0175, -R, 0.00002)
    pts = np.stack([x, 0 * x + 0.00008, 0 * x], 1)
    half = P1 * (1 + (1 + 2 * G / (G + 1) * (m * m - 1))) / 2                      # half way up the jump of a normal shock
    away, nose = [], []
    for t in ctx.times[-4:]:
        p = np.asarray(ctx.at_time(t).probe('p', pts), float)
        i = int(np.argmax(p > half))
        away.append((-R - (x[i - 1] + (half - p[i - 1]) / (p[i] - p[i - 1]) * (x[i] - x[i - 1]))) / R)
        nose.append(p[-3:].max() / P1)
    return {'values': {'standoff_over_R': float(np.mean(away)), 'nose_pressure': float(np.mean(nose))},
            'more': {'the shock still moves by (last four moments, in R)': float(np.ptp(away))}, 'curves': {'p': {'x': x / R, 'y': p / P1}}}


def figure(ax, res):
    import report as RP
    for i, ((v, k), q) in enumerate(res.items()):
        RP.curve(ax, q, 'p', k, every=(3 * i, 24), label='%s, Mach %g%s' % ('cut cells' if k == 'cut' else 'snapped', MACH[v], ', coarser mesh' if v == 'm3' else ''), alpha=0.5 if v == 'm3' else 1)
    for v in ('m3fine', 'm2'):
        ax.axvline(-1 - billig(MACH[v]), color='k', lw=1, ls=':', label='fit to measurements' if v == 'm3fine' else None)
    ax.set_xlim(-1.6, -1), ax.set_xlabel('distance from the middle of the ball / radius'), ax.set_ylabel('pressure / pressure ahead')
    ax.legend(frameon=False)
