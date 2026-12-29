"""Cylinder swinging in a filled round vessel: added mass and damping."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Cylinder swinging in a filled vessel'
ABOUT = '''A cylinder of radius 50 mm swings to and fro (2 mm, 1 Hz) in the middle of a round vessel of radius 100 mm full of liquid. The force of the liquid has a part in
step with the acceleration (added mass) and a part in step with the speed (damping); both are known from the linear theory. The mesh moves with the cylinder.'''
VARIANTS = ['main']
MESH_TEXT = 'one cell thick, cells 1.25 mm (40 across the gap), no layers; the cells between cylinder and vessel stretch'
BOUNDARIES = 'vessel: wall; cylinder: "a body given by its walls", travel to and fro 2 mm along x, 1 Hz'
NOTES = '''The first run with cut cells blew up within 5 steps (velocities of 60 m/s instead of 0.013 m/s), also when the mesh stood still and only the wall turned. Where the wall
runs along the grid, the flat mesh had a few cells that met in one point like slices of a cake (non-orthogonality 78 degrees). The tool that makes the flat mesh now puts such slices together
again; the run here is on a mesh made anew, with the same numerics as the snapped one.'''
FIGURE = 'Force of the liquid on the cylinder, per metre, over the last period.'
RI, RHO, NU, F, A = 0.05, 1000.0, 4e-4, 1.0, 0.002
CA, DAMP = 2.424145, 65.84433
T = 0.01


def fluid(t=T):
    return {'form': 'flat', 'flatten': {'thickness': t}, 'ops': G.two_sides(G.annulus_slab(RI, 0.1, t)), 'types': dict(M.SIDES, inner='wall', outer='wall'), 'mesh': {'maxCellSize': 0.00125},
            'view': {'field': 'U', 'whole': [-0.1, 0.1, -0.1, 0.1], 'detail': [0.03, 0.06, 0.01, 0.04]}}


BASE = [('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.rho', RHO), ('physics.mu', RHO * NU), ('monitors.forcePatches', ['inner']), ('numerics.timeScheme', 'backward'),
        ('numerics.accuracy', 'accurate')]
NUMERICS = 'transient, backward in time, Courant number at most 0.5, 400 steps a period; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate")'


def spec(variant, kind):
    return dict(fluid(), cores=4, limitMinutes=40, setup=BASE + [
        ('physics.rotation', True), ('physics.rotationMethod', 'walls'), ('physics.rotationPatches', ['inner']), ('physics.rotationAxis', [0, 0, 1]), ('physics.rotationOrigin', [0, 0, 0]),
        ('physics.rotationMotion', 'oscillating'), ('physics.rotationAmplitude', 0.0), ('physics.rotationTravelAmplitude', [A, 0, 0]), ('physics.rotationTravelFrequency', F), ('boundaries.outer.motion', 'stationary'),
        ('numerics.outerCorrectors', 2), ('run.endTime', 4.0), ('run.deltaT', 0.0025), ('run.adjustTimeStep', False), ('run.writeInterval', 4.0)])


def post(ctx):
    f = ctx.monitor()['forces']
    t, fx = np.array(f['time']), np.array(f['Fx']) / T
    w = t > t[-1] - 1 / F
    t, fx, om = t[w], fx[w], 2 * np.pi * F
    # place A sin(om t): force = Ca m A om^2 sin(om t) - c A om cos(om t)
    m = np.stack([np.sin(om * t), np.cos(om * t), np.ones_like(t)], 1)
    s, c, _ = np.linalg.lstsq(m, fx, rcond=None)[0]
    return {'values': {'added_mass_coefficient': s / (RHO * np.pi * RI ** 2 * A * om ** 2), 'damping': -c / (A * om)}, 'curves': {'F': {'x': t - t[0], 'y': fx}}}


def figure(ax, res):
    import report as RP
    t, om = np.linspace(0, 1, 200), 2 * np.pi * F
    RP.reference(ax, t, CA * RHO * np.pi * RI ** 2 * A * om ** 2 * np.sin(om * t) - DAMP * A * om * np.cos(om * t), label='linear theory')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'F', k, every=(0 if k == 'cut' else 20, 40))
    ax.set_xlabel('time (s)'), ax.set_ylabel('force per metre (N/m)')
    ax.legend(frameon=False)
