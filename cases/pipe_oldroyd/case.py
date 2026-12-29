"""Start of the flow of an elastic liquid in a pipe (Oldroyd-B)."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Elastic liquid set in motion in a pipe'
ABOUT = '''A liquid with elasticity (a thin solvent with dissolved polymer, relaxation time 0.1 s) stands still in a pipe when a pressure difference is switched on. The polymer needs time to build up its stress,
so the liquid first shoots past its final speed by a factor of 2.5, swings back and then settles. The exact solution is a series.'''
VARIANTS = ['main']
MESH_TEXT = 'pipe of 20 mm diameter and 20 mm length, cells 0.8 mm (25 across), no wall layers'
BOUNDARIES = 'both ends: pressure outlet with backflow "Allow backflow", pressure difference 0.016 m2/s2 times the density from time 0 on; wall: no slip'
NUMERICS = 'transient, step 0.2 ms, second order in time (backward), laminar stress model "Maxwell" with the solvent as the ordinary viscosity'
NOTES = '''The GUI has no field of its own for elastic liquids. The model comes from its list "Any OpenFOAM model" (Laminar stress model, Maxwell).
**The stress at the open ends had to be set by hand in that list.** The first runs took the condition the solver set-up writes by itself (inletOutlet with the value 0): liquid that comes in then carries no stress and needs a while to build it up again.
It moves about 2 mm in one relaxation time, a tenth of this short pipe, so the resistance was too small. Those runs missed: overshoot -10.5 / -10.2 %, final speed +12.8 / +11.8 % (cut cells / snapped).
With zeroGradient at both ends, and nothing else changed, the results above come out. The exact solution is for an endless pipe, where the stress is the same all along, and that is what zeroGradient says; so the change makes the case fit its reference, it does not tune the result.
The time of the overshoot is 2.6 to 3.1 % early in both meshes (tolerance 5 %). No finer mesh or step was run to find out why.'''
FIGURE = 'Speed on the axis after the pressure is switched on; black: exact.'
R, L, NUS, NUM, LAM, K, RHO = 0.01, 0.02, 1e-4, 9e-4, 0.1, 0.8, 1000.0


def spec(variant, kind):
    return {'form': '3D', 'ops': G.pipe(R, L), 'types': {'wall': 'wall', 'inlet': 'patch', 'outlet': 'patch'}, 'mesh': {'maxCellSize': 0.0008},
            'cores': 3, 'threads': 2, 'limitMinutes': 40,
            'setup': [('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.rho', RHO), ('physics.mu', RHO * NUS), ('boundaries.inlet.role', 'pressureOutlet'), ('boundaries.inlet.backflow', 'allow'),
                      ('boundaries.inlet.p', RHO * K * L), ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.outlet.backflow', 'allow'),
                      ('add', {'table': 'laminar', 'name': 'Maxwell', 'values': {'nuM': NUM, 'lambda': LAM}}),
                      ('add', {'table': 'fvPatchField', 'name': 'zeroGradient', 'field': 'sigma', 'patch': 'inlet', 'values': {}}), ('add', {'table': 'fvPatchField', 'name': 'zeroGradient', 'field': 'sigma', 'patch': 'outlet', 'values': {}}),
                      ('initial.U', [0, 0, 0]), ('numerics.timeScheme', 'backward'), ('numerics.accuracy', 'accurate'), ('numerics.outerCorrectors', 2),
                      ('run.endTime', 1.5), ('run.deltaT', 2e-4), ('run.adjustTimeStep', False), ('run.writeInterval', 1.5)],
            'monitors': [{'kind': 'probe', 'name': 'axis', 'field': 'U', 'point': [L / 2, 1e-5, 1e-5]}],
            'view': {'field': 'U:x', 'normal': [0, 0, 1], 'whole': [0, L, -R, R], 'meshNormal': [1, 0, 0], 'detail': [0.002, 0.0102, 0.002, 0.0102]}}


def post(ctx):
    a = ctx.mon('axis')
    t, u = a[:, 0], a[:, 1]
    steady = u[t > 1.4].mean()
    i = int(np.argmax(u))
    j = slice(max(0, i - 25), i + 26)
    c = np.polyfit(t[j] - t[i], u[j], 2)                              # (the top of the first swing, between the steps)
    top, at = c[2] - c[1]**2 / (4 * c[0]), t[i] - c[1] / (2 * c[0])
    k = np.unique(np.linspace(0, len(t) - 1, 400).astype(int))
    return {'values': {'overshoot': top / steady, 't_overshoot': at, 'u_centre_steady': steady}, 'curves': {'u': {'x': t[k], 'y': u[k]}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    ref = PH.csv(PH.ROOT / 'references/data/pipe_oldroyd.csv')
    RP.reference(ax, ref['t'], ref['u_centre'], label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'u', k, every=(0 if k == 'cut' else 12, 24))
    ax.set_xlabel('time (s)'), ax.set_ylabel('speed on the axis (m/s)')
    ax.legend(frameon=False)
