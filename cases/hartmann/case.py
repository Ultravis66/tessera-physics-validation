"""Hartmann flow: liquid metal between two plates in a magnetic field: mhdFoam."""
import numpy as np
import shapes as G
import more_shapes as M
import foamfile as F

TITLE = 'Liquid metal in a magnetic field'
ABOUT = '''A conducting liquid flows between two insulating plates, a magnetic field stands square to them (Hartmann number 20). The field brakes the middle and leaves only thin layers at the walls:
the speed in the middle is 1.053 times the mean, where it is 1.5 times without the field.'''
VARIANTS = ['main']
MESH_TEXT = 'one cell thick (a slab first, then flattened); 20 x 2 m, cells 0.1 m and 5 wall layers, the first 8 mm, growth 1.3'
BOUNDARIES = 'inlet: 1 m/s, even; outlet: pressure 0; plates: wall, field 20 T square to them'
NUMERICS = 'mhdFoam, linear, Euler in time to a steady state (2 s, step 2.5 ms)'
NOTES = '''mhdFoam is a solver of its own without a form in the GUI: its files (those of OpenFOAM's tutorial "hartmann", with the patches of this mesh) are typed into the file editor and it is started with
"Run a program..." (Mesh tab).'''
FIGURE = 'Speed over the gap 15 m behind the inlet.'


def spec(variant, kind):
    flat = {'back|front': 'type empty;'}
    zero, fixed = 'type zeroGradient;', 'type fixedValue; value uniform %s;'
    files = {**F.field('U', '0 1 -1 0 0 0 0', '(0 0 0)', dict({'inlet': fixed % '(1 0 0)', 'outlet': zero, 'wall': 'type noSlip;'}, **flat)),
             **F.field('p', '0 2 -2 0 0 0 0', '0', dict({'inlet|wall': zero, 'outlet': fixed % '0'}, **flat)),
             **F.field('B', '1 0 -2 0 0 -1 0', '(0 20 0)', dict({'inlet|outlet': zero, 'wall': fixed % '(0 20 0)'}, **flat)),
             **F.field('pB', '1 1 -3 0 0 -1 0', '0', dict({'inlet|outlet': fixed % '0', 'wall': zero}, **flat)),
             **F.file('constant/physicalProperties', 'rho             1;\nnu              1;\nmu              1;\nsigma           1;'),
             **F.control('mhdFoam', 2, 0.0025, 2),
             **F.file('system/fvSchemes', 'ddtSchemes { default Euler; }\ngradSchemes { default Gauss linear; }\ndivSchemes\n{\n    default none;\n    div(phi,U) Gauss linear;\n    div(phiB,U) Gauss linear;\n    div(phi,B) Gauss linear;\n'
                      '    div(phiB,((2*DBU)*B)) Gauss linear;\n}\nlaplacianSchemes { default Gauss linear corrected; }\ninterpolationSchemes { default linear; }\nsnGradSchemes { default corrected; }'),
             **F.file('system/fvSolution', 'solvers\n{\n    p { solver PCG; preconditioner DIC; tolerance 1e-07; relTol 0.05; }\n    pFinal { $p; relTol 0; }\n    pB { $p; tolerance 1e-06; relTol 0; }\n    pBFinal { $pB; relTol 0; }\n'
                      '    "(U|B).*" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-07; relTol 0; }\n}\nPISO { nCorrectors 3; nNonOrthogonalCorrectors 0; }\nBPISO { nCorrectors 3; }')}
    ops = G.two_sides([G.box([0, -1, 0], [20, 1, 0.4], ['inlet', 'outlet', 'wall', 'wall', 'sides', 'sides'])])
    return {'form': 'flat', 'flatten': {'thickness': 0.1}, 'ops': ops, 'types': dict(M.SIDES, inlet='patch', outlet='patch', wall='wall'), 'mesh': dict({'maxCellSize': 0.1}, **M.layers(kind, 'wall', 5, 1.3, 0.008)),
            'cores': 1, 'threads': 2, 'limitMinutes': 15, 'files': files, 'programs': [('mhdFoam', {})],
            'view': {'field': 'U:x', 'whole': [0, 20, -1, 1], 'detail': [14, 15, -1.02, 0], 'stretch': True, 'range': [0, 1.1]}}


def post(ctx):
    z = ctx.cells()[0][0, 2]
    y = np.linspace(-0.995, 0.995, 200)
    mean = ctx.plane_average('U:x', [15, 0, 0], [1, 0, 0])
    u = ctx.probe('U:x', np.stack([0 * y + 15, y, 0 * y + z], 1)) / mean
    a = ctx.probe('U:x', [[10, 0.0, z], [15, 0.0, z]])
    return {'values': {'u_centre/u_mean': float(np.interp(0, y, u))}, 'more': {'mean speed 15 m behind the inlet (m/s), 1 comes in': mean, 'change of the speed on the axis from 10 to 15 m (%)': 100 * (a[1] / a[0] - 1)},
            'curves': {'u': {'x': y, 'y': u}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    d = PH.csv(PH.ROOT / 'references/data/hartmann.csv')
    RP.reference(ax, d['y/a'], d['u/u_mean(Ha=20)'], label='exact')
    y = np.linspace(-1, 1, 100)
    ax.plot(y, 1.5 * (1 - y ** 2), color='0.6', lw=1, ls=':', label='without a field')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'u', k, every=(0 if k == 'cut' else 5, 10))
    ax.set_xlabel('distance from the middle / half the gap (-)'), ax.set_ylabel('speed / mean speed (-)')
    ax.legend(frameon=False, loc='lower center')
