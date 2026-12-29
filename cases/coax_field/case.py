"""Electric field between two cylinders: electrostaticFoam."""
import numpy as np
import shapes as G
import more_shapes as M
import foamfile as F

TITLE = 'Electric field in a coaxial cable'
ABOUT = '''The inner conductor (radius 10 mm) of a cable is at 1000 V, the outer one (50 mm) at 0 V. Without charge between them the voltage falls with the logarithm of the radius; the field at the inner
conductor is 62.1 kV/m.'''
VARIANTS = ['main']
MESH_TEXT = 'one cell thick (a slab first, then flattened), cells 1 mm (63 round the inner conductor)'
BOUNDARIES = 'inner: 1000 V; outer: 0 V'
NUMERICS = 'electrostaticFoam, 40 steps (the voltage equation is solved once in each; the later ones settle the correction for slanted faces)'
NOTES = '''electrostaticFoam is a solver of its own without a form in the GUI: its files are typed into the file editor and it is started with "Run a program..." (Mesh tab).'''
FIGURE = 'Voltage over the radius: every cell.'
A, B, V = 0.01, 0.05, 1000.0


def spec(variant, kind):
    flat = {'back|front': 'type empty;'}
    files = {**F.field('phi', '1 2 -3 0 0 -1 0', '0', dict({'inner': 'type fixedValue; value uniform %g;' % V, 'outer': 'type fixedValue; value uniform 0;'}, **flat)),
             **F.field('rho', '0 -3 1 0 0 1 0', '0', dict({'inner|outer': 'type zeroGradient;'}, **flat)),
             **F.file('constant/physicalProperties', 'epsilon0        8.8541878128e-12;\nk               0;'),
             **F.control('electrostaticFoam', 40, 1, 40),
             **F.file('system/fvSchemes', 'ddtSchemes { default Euler; }\ngradSchemes { default leastSquares; }\ndivSchemes { default none; div(rhoFlux,rho) Gauss upwind; }\nlaplacianSchemes { default none; laplacian(phi) Gauss linear corrected; }\n'
                      'interpolationSchemes { default linear; }\nsnGradSchemes { default corrected; }'),
             **F.file('system/fvSolution', 'solvers\n{\n    phi { solver PCG; preconditioner DIC; tolerance 1e-12; relTol 0.001; }\n    rho { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-10; relTol 0; }\n}')}
    return {'form': 'flat', 'flatten': {'thickness': 0.001}, 'ops': G.two_sides(G.annulus_slab(A, B, 0.004)), 'types': dict(M.SIDES, inner='wall', outer='wall'), 'mesh': {'maxCellSize': 0.001},
            'cores': 1, 'threads': 2, 'limitMinutes': 10, 'files': files, 'programs': [('electrostaticFoam', {})],
            'view': {'field': 'phi', 'label': 'voltage', 'unit': 'V', 'whole': [-B, B, -B, B], 'detail': [0, 0.02, 0, 0.02]}}


def post(ctx):
    _, area, g = ctx.wall_gradient('phi', 'inner', V)
    a = np.radians(np.arange(0, 360, 5) + 1.0)
    p = ctx.probe('phi', np.stack([0.02 * np.cos(a), 0.02 * np.sin(a), 0 * a + ctx.cells()[0][0, 2]], 1))
    c, _ = ctx.cells()
    phi, r = ctx.field(ctx.time, 'phi'), np.hypot(c[:, 0], c[:, 1])
    i = np.argsort(r)[::max(1, len(r) // 400)]
    e = phi - V * np.log(B / r) / np.log(B / A)
    return {'values': {'E_inner': (g * area).sum() / area.sum(), 'phi(0.02 m)/V': p.mean() / V}, 'more': {'field on single faces of the inner conductor, lowest and highest (kV/m)': '%.1f, %.1f' % (g.min() / 1e3, g.max() / 1e3), 'largest error of a cell (V)': np.abs(e).max()},
            'curves': {'phi': {'x': r[i] * 1000, 'y': phi[i]}}}


def figure(ax, res):
    import report as RP
    r = np.linspace(A, B, 100)
    RP.reference(ax, r * 1000, V * np.log(B / r) / np.log(B / A), label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'phi', k, ls='none', every=(0 if k == 'cut' else 6, 12))
    ax.set_xlabel('radius (mm)'), ax.set_ylabel('voltage (V)')
    ax.legend(frameon=False)
