"""Flow through a pipe filled with porous matter."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Pipe filled with porous matter'
ABOUT = '''A pipe is filled with porous matter (resistance after Darcy) and the liquid also sticks to the wall. In the middle the speed is even; near the wall it falls to zero over about a fifth of the
radius (Brinkman). Profile and flow rate are known exactly for a given pressure drop.'''
VARIANTS = ['main']
MESH_TEXT = '3D pipe of 20 mm, 20 mm long; cells 0.5 mm (40 across) and 3 wall layers, the first 0.1 mm, growth 1.2'
BOUNDARIES = 'both ends: pressure outlet that lets flow in; inlet 0.778 Pa, outlet 0 Pa; wall'
NOTES = '''The porous zone is a box round the whole pipe ("Zone of cells (box)") with "Porous zone" in it: d 2.5e5 1/m2, f 0.'''
FIGURE = 'Speed over the diameter in the middle of the pipe.'
R, L, RHO, NU, D, K = 0.01, 0.02, 1000.0, 1e-5, 2.5e5, 0.03890162


def spec(variant, kind):
    porous = {'type': 'DarcyForchheimer', 'cellZone': 'filling', 'd': '(%g %g %g)' % (D, D, D), 'f': '(0 0 0)',
              'coordinateSystem': '{\n    type            cartesian;\n    origin          (0 0 0);\n    coordinateRotation { type axesRotation; e1 (1 0 0); e2 (0 1 0); }\n}'}
    return {'form': '3D', 'ops': G.pipe(R, L), 'types': {'wall': 'wall', 'inlet': 'patch', 'outlet': 'patch'}, 'mesh': dict({'maxCellSize': 0.0005}, **M.layers(kind, 'wall', 3, 1.2, 0.0001)),
            'cores': 3, 'threads': 3, 'limitMinutes': 20,
            'setup': [('physics.turbulence', 'laminar'), ('physics.rho', RHO), ('physics.mu', RHO * NU), ('boundaries.inlet.role', 'pressureOutlet'), ('boundaries.inlet.backflow', 'allow'), ('boundaries.inlet.p', RHO * K * L),
                      ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.outlet.backflow', 'allow'),
                      ('add', {'table': 'zoneGenerator', 'name': 'box', 'entry': 'filling', 'values': {'zoneType': 'cell', 'box': '(-1 -1 -1) (1 1 1)'}}),
                      ('add', {'table': 'fvModel', 'name': 'porosityForce', 'entry': 'porous', 'values': {'porosityForceCoeffs/' + k: v for k, v in porous.items()}}),
                      ('initial.U', [0, 0, 0]), ('numerics.residualTarget', 1e-7), ('run.iterations', 1500), ('run.writeEvery', 1500), ('run.steadyBand', 0.01)],
            'monitors': [{'kind': 'probe', 'name': 'axis', 'field': 'U', 'point': [L / 2, 1e-5, 1e-5]}],
            'view': {'field': 'U:x', 'normal': [0, 0, 1], 'whole': [0, L, -R, R], 'meshNormal': [1, 0, 0], 'detail': [0.002, 0.0102, 0.002, 0.0102]}}


def post(ctx):
    r = np.linspace(-0.98, 0.98, 99) * R
    u = ctx.probe('U:x', np.stack([np.full_like(r, L / 2), r * np.cos(0.3), r * np.sin(0.3)], 1))
    q = abs(ctx.dat('flow_outlet')[-1, 1])
    mean = (q / RHO if q > 1e-4 else q) / (np.pi * R * R)
    return {'values': {'u_mean': mean, 'u_max_over_u_mean': ctx.mon('axis')[-1, 1] / mean}, 'curves': {'u': {'x': r * 1000, 'y': u * 1000}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    d = PH.csv(PH.ROOT / 'references/data/pipe_brinkman.csv')
    RP.reference(ax, np.r_[-d['r_m'][::-1], d['r_m']] * 1000, np.r_[d['u'][::-1], d['u']] * 1000, label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'u', k, every=(0 if k == 'cut' else 4, 8))
    ax.set_xlabel('distance from the axis (mm)'), ax.set_ylabel('speed (mm/s)')
    ax.legend(frameon=False, loc='lower center')
