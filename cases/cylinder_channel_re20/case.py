"""DFG benchmark 2D-1: cylinder in a channel, Re 20, steady."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Cylinder in a channel, Re 20'
ABOUT = '''A cylinder of 0.1 m stands a little off the middle of a channel 0.41 m high; the inflow is a parabola with a mean speed of 0.2 m/s. The flow is
laminar and steady. Drag, the very small lift and the pressure difference between front and back are known to many digits.'''
VARIANTS = ['main']
MESH_TEXT = 'one cell thick; cells 12.5 mm, 3.1 mm near the cylinder, 0.8 mm on it (128 over the diameter), 3 wall layers'
NOTES = '''The lift is only 0.2 % of the drag: it comes from the cylinder standing 5 mm off the middle. With 1.6 mm cells on the cylinder (half as fine) the cut mesh gave
Cd 5.576 (-0.1 %), pressure difference -0.4 % and lift 0.0135 (+27 %, a miss); the snapped mesh Cd +0.1 %, pressure difference -0.9 %, lift +7 %.
The pressure on the wall jumps up and down between neighbouring faces where the wall lies askew to the grid. It hardly touches the forces. Largest jump: 0.010 Pa snapped and 0.020 Pa cut,
of 0.13 Pa in all. On the cut mesh it sits at 45 degrees, where the tool that makes the flat mesh had joined 31 small cells above the layers into uneven ones. An earlier cut run was meant to have layers
but had none (the height of the first layer was missing, and the mesher then makes none); it gave Cd -0.1 %, lift -0.4 % and pressure difference -0.5 %. So the layers do not make this case better.'''
FIGURE = 'Pressure along the cylinder, from the front (0 degrees) over the top (90) to the back (180) and round the lower side; black: the reference pressure difference between front and back, drawn from the value at the front of the snapped run.'
PEAK, UMEAN = 0.3, 0.2


def mesh(kind, wall=0.0008, layers=3):
    return dict({'maxCellSize': 0.0125, 'localRefinement': {'cylinder': {'cellSize': wall, 'refinementThickness': 0.01}},
            'objectRefinements': {'near': {'type': 'box', 'cellSize': 0.0032, 'centre': [0.3, 0.2, 0.025], 'lengthX': 0.5, 'lengthY': 0.26, 'lengthZ': 0.2},
                                  'channel': {'type': 'box', 'cellSize': 0.0063, 'centre': [0.6, 0.205, 0.025], 'lengthX': 1.3, 'lengthY': 0.5, 'lengthZ': 0.2}}}, **(M.layers(kind, 'cylinder', layers, 1.2, 1.6e-4) if layers else {}))


def parabola(peak):
    """0/U with the profile at the inlet: u = 4 peak y (H - y) / H^2, as OpenFOAM's fixedProfile"""
    import re
    H = 0.41
    entry = 'inlet\n    {\n        type            fixedProfile;\n        profile         polynomial ((0 0 0) (%.10g 0 0) (%.10g 0 0));\n' \
            '        direction       (0 1 0);\n        origin          0;\n        value           uniform (0 0 0);\n    }' % (4 * peak / H, -4 * peak / H ** 2)

    def edit(text):
        new, n = re.subn(r'\binlet\s*\{[^}]*\}', entry, text, count=1)
        assert n == 1
        return new
    return edit


SHAPE = G.two_sides(G.slab_cylinder([0, 0, 0], [2.2, 0.41, 0.05], [0.2, 0.2], 0.05))
TYPES = dict(M.SIDES, inlet='patch', outlet='patch', bottom='wall', top='wall', cylinder='wall')


def spec(variant, kind):
    return {'form': 'flat', 'flatten': {'thickness': 0.05}, 'ops': SHAPE, 'types': TYPES, 'mesh': mesh(kind), 'cores': 4, 'limitMinutes': 15, 'threads': 4,
            'setup': [('physics.turbulence', 'laminar'), ('physics.rho', 1.0), ('physics.mu', 1e-3), ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', UMEAN),
                      ('boundaries.outlet.role', 'pressureOutlet'), ('initial.U', [UMEAN, 0, 0]), ('monitors.forcePatches', ['cylinder']), ('monitors.referenceArea', 0.1 * 0.05),
                      ('monitors.referenceLength', 0.1), ('monitors.dragDirection', [1, 0, 0]), ('monitors.liftDirection', [0, 1, 0]),
                      ('numerics.accuracy', 'accurate'), ('numerics.residualTarget', 1e-6), ('run.iterations', 5000), ('run.writeEvery', 5000)],
            'hand': [('0/U', parabola(PEAK), 'parabolic velocity over the inlet (OpenFOAM: fixedProfile)')],
            'view': {'field': 'U', 'whole': [0, 1.2, 0, 0.41], 'detail': [0.145, 0.185, 0.225, 0.255]}}


def post(ctx):
    f = ctx.monitor()['forces']
    q = 0.5 * UMEAN ** 2 * 0.1 * 0.05
    c, p = ctx.patch_cells('p', 'cylinder')
    a = np.degrees(np.arctan2(c[:, 1] - 0.2, -(c[:, 0] - 0.2))) % 360          # 0 at the front, over the top
    i = np.argsort(a)
    a, p = a[i], p[i]
    at = lambda w: float(np.interp(w, np.r_[a[-1] - 360, a, a[0] + 360], np.r_[p[-1], p, p[0]]))       # noqa: E731
    return {'values': {'Cd': np.mean(f['Fx'][-20:]) / q, 'Cl': np.mean(f['Fy'][-20:]) / q, 'dp_front_rear': at(0) - at(180)}, 'curves': {'p': {'x': a, 'y': p}}}


def figure(ax, res):
    import report as RP
    s = res.get(('main', 'snapped')) or next(iter(res.values()))
    front = s['curves']['p']['y'][0]
    ax.plot([0, 180], [front, front - 0.11752016697], 'kD', mfc='none', ms=8, label='reference: difference front to back')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'p', k, every=(0 if k == 'cut' else 6, 13))
    ax.set_xlabel('angle from the front (degrees)'), ax.set_ylabel('pressure on the cylinder (Pa)'), ax.set_xticks(range(0, 361, 45))
    ax.legend(frameon=False)
