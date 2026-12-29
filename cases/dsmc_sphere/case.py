"""A ball in a very thin gas: dsmcFoam."""
import numpy as np
import shapes as G
import foamfile as F

TITLE = 'Ball in a very thin gas'
ABOUT = '''Argon so thin that its atoms fly 100 ball diameters between two hits streams past a ball of 0.4 m at five times the thermal speed. No flow equations hold there; dsmcFoam follows a sample of the atoms.
Each atom that hits the ball leaves it with the temperature of the wall. The drag of such a "free molecular" flow is known exactly: drag coefficient 2.316.'''
VARIANTS = ['main']
MESH_TEXT = '3D box of 2 m round the ball, cells 0.1 m, 0.05 m at the ball (8 across), no layers'
BOUNDARIES = 'the six sides of the box: free stream (1767 m/s, 300 K); ball: diffuse wall of 300 K'
NUMERICS = 'dsmcInitialise, then dsmcFoam: about 160 000 particles, steps of 10 microseconds to 15 ms (13 passages of the box), averaged from 3 ms on'
NOTES = '''Both runs come out 1.5 % low. Part of that is the shape: with cells of 0.05 m the ball is a body of 300 to 400 flat faces, and its frontal area is 1.7 % (cut) and 0.6 % (snapped) smaller than that of the true ball,
which the drag coefficient is worked out with.

dsmcFoam has no form in the GUI: its files (those of OpenFOAM's tutorial, with the patches, the gas and the walls of this case) are typed into the file editor; dsmcInitialise and dsmcFoam are started with
"Run a program..." (Mesh tab). The drag is the force dsmcFoam's own field gives, added up by the function object "forces".
Its entry for the averaged force is "fD" in OpenFOAM 14; the tutorial still writes "fDName", which is passed over without a word: the forces are then those of single time steps and jump by 30 %.'''
FIGURE = 'Drag coefficient of the ball, averaged from 3 ms on to the time shown.'
RB, KB, MASS, D, T, SR = 0.2, 1.380649e-23, 6.63e-26, 4.17e-10, 300.0, 5.0
U = SR * np.sqrt(2 * KB * T / MASS)
N = 1 / (np.sqrt(2) * np.pi * D ** 2 * 100 * 2 * RB)
START, END = 0.003, 0.015


def spec(variant, kind):
    fields = ('rhoN', 'rhoM', 'dsmcRhoN', 'momentum', 'linearKE', 'internalE', 'iDof', 'q', 'fD')
    per = lambda flow, ball: {'flow': flow, 'ball': ball}                   # noqa: E731
    zero = 'type zeroGradient;'
    files = {**F.field('boundaryT', '0 0 0 1 0 0 0', '0', per('type fixedValue; value uniform %g;' % T, 'type fixedValue; value uniform %g;' % T)),
             **F.field('boundaryU', '0 1 -1 0 0 0 0', '(0 0 0)', per('type fixedValue; value uniform (%.6g 0 0);' % U, 'type noSlip;')),
             **F.field('momentum', '1 -2 -1 0 0 0 0', '(0 0 0)', per(zero, zero)), **F.field('fD', '1 -1 -2 0 0 0 0', '(0 0 0)', per(zero, 'type calculated; value uniform (0 0 0);')),
             **F.field('q', '1 0 -3 0 0 0 0', '0', per(zero, 'type calculated; value uniform 0;'))}
    for n, dim in (('rhoN', '0 -3 0 0 0 0 0'), ('dsmcRhoN', '0 -3 0 0 0 0 0'), ('iDof', '0 -3 0 0 0 0 0'), ('rhoM', '1 -3 0 0 0 0 0'), ('linearKE', '1 -1 -2 0 0 0 0'), ('internalE', '1 -1 -2 0 0 0 0')):
        files.update(F.field(n, dim, '0', per(zero, zero)))
    files.update({**F.file('constant/dsmcProperties', '''nEquivalentParticles            %.6g;
WallInteractionModel            MaxwellianThermal;
BinaryCollisionModel            LarsenBorgnakkeVariableHardSphere;
LarsenBorgnakkeVariableHardSphere { Tref 273; relaxationCollisionNumber 5.0; }
InflowBoundaryModel             FreeStream;
FreeStream { numberDensities { Ar %.6g; } }
typeIdList                      (Ar);
moleculeProperties { Ar { mass %g; diameter %g; internalDegreesOfFreedom 0; omega 0.81; } }''' % (N * 8 / 160000, N, MASS, D)),
                  **F.file('system/dsmcInitialiseDict', 'numberDensities { Ar %.6g; }\ntemperature     %g;\nvelocity        (%.6g 0 0);' % (N, T, U)),
                  **F.control('dsmcFoam', END, 1e-5, END / 6, '''
functions
{
    mean
    {
        type            fieldAverage;
        libs            ("libfieldFunctionObjects.so");
        startTime       %g;
        writeControl    writeTime;
        fields          (%s);
        mean            on;
        prime2Mean      off;
        base            time;
    }
    drag
    {
        type            forces;
        libs            ("libforces.so");
        startTime       %g;
        writeControl    timeStep;
        writeInterval   50;
        patches         (ball);
        directForceDensity true;
        fD              fDMean;
        CofR            (0 0 0);
        log             off;
    }
}
''' % (START, ' '.join(fields), START + 5e-5)),
                  **F.file('system/fvSchemes', '\n'.join('%s { default none; }' % n for n in ('ddtSchemes', 'gradSchemes', 'divSchemes', 'laplacianSchemes', 'interpolationSchemes', 'snGradSchemes'))),
                  **F.file('system/fvSolution', 'solvers { }')})
    ops = [G.box([-1, -1, -1], [1, 1, 1], ['flow'] * 6), G.ball(RB, 'ball')]
    return {'form': '3D', 'ops': ops, 'types': {'flow': 'patch', 'ball': 'wall'}, 'mesh': {'maxCellSize': 0.1, 'localRefinement': {'ball': {'cellSize': 0.05}}},
            'cores': 1, 'threads': 2, 'limitMinutes': 25, 'files': files, 'programs': [('dsmcInitialise', {}), ('dsmcFoam', {})],
            'view': {'field': 'rhoNMean', 'label': 'atoms per volume, mean', 'unit': '1/m3', 'normal': [0, 0, 1], 'whole': [-1, 1, -1, 1], 'detail': [-0.4, 0.4, -0.4, 0.4], 'range': [0, 2 * N]}}


def post(ctx):
    f = ctx.dat('drag')
    t = f[:, 0]
    f = f[:, 1:4] + f[:, 4:7]                                      # square to the wall + along it
    cd = f[:, 0] / (0.5 * N * MASS * U ** 2 * np.pi * RB ** 2)
    half = len(cd) // 2
    return {'values': {'Cd': cd[-1]}, 'more': {'force across the stream over the drag': np.hypot(f[-1, 1], f[-1, 2]) / f[-1, 0], 'change of the mean over the second half of the run (%)': 100 * (cd[-1] / cd[half] - 1)},
            'curves': {'cd': {'x': t * 1000, 'y': cd}}}


def figure(ax, res):
    import report as RP
    ax.axhline(2.315527, color='k', lw=1.2, label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'cd', k, every=(0 if k == 'cut' else 4, 8))
    ax.set_xlabel('time (ms)'), ax.set_ylabel('mean drag coefficient (-)'), ax.set_ylim(2.1, 2.5)
    ax.legend(frameon=False)
