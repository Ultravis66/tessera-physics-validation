"""Shear-thinning liquid driven through a pipe by a pressure difference."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Shear-thinning liquid in a pipe'
ABOUT = '''A liquid that gets thinner the faster it is sheared (power law with exponent 0.5: polymer solutions, paint) is pushed through a pipe by a pressure difference.
Its profile is flatter than that of water, and the flow grows with the square of the pressure difference, so an error in the viscosity shows up doubled.'''
VARIANTS = ['main']
MESH_TEXT = 'pipe of 20 mm diameter and 20 mm length, cells 0.8 mm (25 across), 3 wall layers with ratio 1.2'
BOUNDARIES = 'both ends: pressure outlet with backflow "Allow backflow", pressure difference 0.028 m2/s2 times the density; wall: no slip'
NUMERICS = 'transient until steady (3 s, step 2 ms), started at the mean speed, linearUpwind (GUI "balanced")'
NOTES = '''The GUI version used here has no field of its own for a viscosity that depends on the shear. The law comes from its list "Any OpenFOAM model": the stress model generalisedNewtonian and the viscosity powerLaw. The second alone is not enough: the run then stops at once.
**The largest viscosity (nuMax) must not be set far above what the flow needs.** On the axis nothing is sheared, so the law gives an endless viscosity there and nuMax decides. With 1 m2/s, 10 000 times the value near the wall, the run blew up within the first 0.2 s in both meshes. With 0.01 m2/s and nothing else changed it is the result above. The cap then acts only within 1.4 % of the radius from the axis.
First tries that are not shown: steady flow with the relaxation the GUI starts with (0.7) and nuMax 1 was still growing evenly after 4000 iterations (71 % and 79 % of the exact flow); with relaxation 0.95 it blew up. So the case marches in time now and starts at the mean speed. Steady flow with the lower cap was not tried.
With pressure given at both ends the flow is developed over the whole pipe, so one diameter of length is enough. The GUI warns that nothing drives the flow, which is not so here: the pressure difference does.'''
FIGURE = 'Speed across the middle of the pipe; black: exact profile.'
R, L, N, KK, K, RHO = 0.01, 0.02, 0.5, 1e-3, 1.4142136, 1000.0


def spec(variant, kind):
    return {'form': '3D', 'ops': G.pipe(R, L), 'types': {'wall': 'wall', 'inlet': 'patch', 'outlet': 'patch'}, 'mesh': dict({'maxCellSize': 0.0008}, **M.layers(kind, 'wall', 3, 1.2, 0.00015)),
            'cores': 2, 'threads': 2, 'limitMinutes': 20,
            'setup': [('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.rho', RHO), ('physics.mu', RHO * 1e-4), ('boundaries.inlet.role', 'pressureOutlet'), ('boundaries.inlet.backflow', 'allow'), ('boundaries.inlet.p', RHO * K * L),
                      ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.outlet.backflow', 'allow'),
                      ('add', {'table': 'laminar', 'name': 'generalisedNewtonian', 'values': {'viscosityModel': 'powerLaw'}}),
                      ('add', {'table': 'generalisedNewtonianViscosityModel', 'name': 'powerLaw', 'values': {'k': KK, 'n': N, 'nuMin': 1e-8, 'nuMax': 0.01}}),
                      ('initial.U', [0.1, 0, 0]), ('run.endTime', 3.0), ('run.deltaT', 2e-3), ('run.adjustTimeStep', False), ('run.writeInterval', 1.0)],
            'monitors': [{'kind': 'probe', 'name': 'axis', 'field': 'U', 'point': [L / 2, 1e-5, 1e-5]}],
            'view': {'field': 'U:x', 'normal': [0, 0, 1], 'whole': [0, L, -R, R], 'meshNormal': [1, 0, 0], 'detail': [0.002, 0.0102, 0.002, 0.0102]}}


def post(ctx):
    r = np.linspace(-0.98, 0.98, 99) * R
    u = ctx.probe('U:x', np.stack([np.full_like(r, L / 2), r * np.cos(0.3), r * np.sin(0.3)], 1))
    q = abs(ctx.dat('flow_outlet')[-1, 1])
    mean = (q / RHO if q > 1e-4 else q) / (np.pi * R * R)
    return {'values': {'u_mean': mean, 'u_max_over_u_mean': ctx.mon('axis')[-1, 1] / mean}, 'curves': {'u': {'x': r * 1000, 'y': u}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    ref = PH.csv(PH.ROOT / 'references/data/pipe_power_law.csv')
    r, u = ref['r_m'] * 1000, ref['u']
    RP.reference(ax, np.r_[-r[::-1], r], np.r_[u[::-1], u], label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'u', k, every=(0 if k == 'cut' else 4, 8))
    ax.set_xlabel('distance from the axis (mm)'), ax.set_ylabel('speed (m/s)')
    ax.legend(frameon=False)
