"""Laminar pipe flow heated by an even heat flux."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Heat transfer in a laminar pipe, even heat flux'
ABOUT = '''The same liquid and pipe as in the case with a wall at a fixed temperature (Reynolds number 20, Prandtl number 5), but every part of the wall gives
100 W/m2. Far from the inlet the wall is warmer than the liquid by a fixed amount, which is the Nusselt number 48/11, and the liquid warms up by the heat given over its heat capacity.'''
VARIANTS = ['main']
MESH_TEXT = 'wedge of 2 degrees, one cell thick, cells 0.5 mm (20 over the radius), no wall layers'
BOUNDARIES = 'inlet: 0.001 m/s (parabola), 290 K; wall: 100 W/m2 into the liquid; outlet: pressure'
NUMERICS = 'steady SIMPLE, linearUpwind (GUI "balanced"), stop when the monitors are steady (0.001 % over 300 iterations)'
NOTES = '''The Heat list of a wall of a flow has "adiabatic" and "fixed temperature", no heat flux. The flux is set here with "Any OpenFOAM condition..." (externalTemperature, q = 100 W/m2),
which is a step of the GUI too.'''
FIGURE = 'Wall temperature and mixed mean temperature of the liquid along the pipe; black: exact (heat balance, and 48/11 far from the inlet).'
R, L, U, TIN, Q, CP, RHO, KAPPA = 0.01, 0.4, 0.001, 290.0, 100.0, 4000.0, 1000.0, 0.8


def spec(variant, kind):
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': G.half_pipe(R, L, 0.002), 'types': dict(M.SIDES, axis='symmetryPlane', wall='wall', inlet='patch', outlet='patch'),
            'mesh': {'maxCellSize': 0.0005}, 'cores': 2, 'threads': 2, 'limitMinutes': 15,
            'setup': [('physics.flow', 'compressible'), ('physics.densityLaw', 'constant'), ('physics.rho', RHO), ('physics.turbulence', 'laminar'), ('physics.mu', 1e-3),
                      ('physics.Cp', CP), ('physics.Pr', 5.0), ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', U), ('boundaries.inlet.profile', 'laminar'), ('boundaries.inlet.T', TIN),
                      ('boundaries.outlet.role', 'pressureOutlet'), ('add', {'table': 'fvPatchField', 'name': 'externalTemperature', 'field': 'T', 'patch': 'wall', 'values': {'q': 'uniform %g' % Q, 'value': 'uniform %g' % TIN}}),
                      ('initial.T', TIN), ('initial.U', [U, 0, 0]), ('numerics.residualTarget', 1e-7), ('run.iterations', 6000), ('run.writeEvery', 6000), ('run.steadyBand', 0.001)],
            'monitors': [{'kind': 'surface', 'name': 'Tout', 'patches': ['outlet'], 'field': 'T', 'operation': 'areaAverage'}],
            'view': {'field': 'T', 'whole': [0, 0.4, 0, 0.01], 'detail': [0, 0.012, 0, 0.0102], 'stretch': True, 'range': [290, 293]}}


def post(ctx):
    x = np.linspace(0.01, 0.39, 39)
    tb = np.array([ctx.plane_average('T', [a, 0, 0], [1, 0, 0], 'flux') for a in x])
    c, t = ctx.patch_cells('T', 'wall')
    i = np.argsort(c[:, 0])
    tw = np.interp(x, c[i, 0], t[i])
    nu = Q * 2 * R / KAPPA / (tw - tb)
    # out minus in: the inlet is at 290 K, the outlet from the flow through its faces
    co, to, area = ctx.patch_cells('T', 'outlet', areas=True)
    _, uo = ctx.patch_cells('U:x', 'outlet')
    out = (to * uo * area).sum() / (uo * area).sum()
    return {'values': {'Nu_developed': float(np.interp(0.24, x, nu)), 'dT_bulk': out - TIN}, 'curves': {'wall': {'x': x, 'y': tw}, 'bulk': {'x': x, 'y': tb}, 'Nu': {'x': x, 'y': nu}}}


def figure(ax, res):
    import report as RP
    x = np.linspace(0, L, 50)
    RP.reference(ax, x, TIN + 2.0 * x / L, label='exact')
    RP.reference(ax, x[x > 0.1], TIN + 2.0 * x[x > 0.1] / L + Q * 2 * R / KAPPA / (48 / 11), label=None)
    for (v, k), q in res.items():
        RP.curve(ax, q, 'wall', k, every=(0 if k == 'cut' else 2, 4))
        RP.curve(ax, q, 'bulk', k, every=(0 if k == 'cut' else 2, 4), label='_')
    ax.text(0.2, 292.0, 'wall', ha='right'), ax.text(0.3, 291.2, 'liquid, mixed mean', ha='left')
    ax.set_xlabel('distance from the inlet (m)'), ax.set_ylabel('temperature (K)')
    ax.legend(frameon=False)
