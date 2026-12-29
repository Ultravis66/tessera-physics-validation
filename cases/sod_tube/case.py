"""Sod's shock tube, in a round pipe."""
import numpy as np
import shapes as G

TITLE = 'Shock tube in a round pipe'
ABOUT = '''A pipe is filled with air of 1 bar on the left and 0.1 bar on the right. At the start the wall between them is gone: a shock runs to the right, an expansion to the left. After 0.6 ms
the exact solution of the Riemann problem (Sod's case) is known everywhere.'''
VARIANTS = ['main']
MESH_TEXT = '3D pipe of 100 mm, 1 m long, cells 5 mm (200 along the pipe), no layers'
BOUNDARIES = 'all walls slip'
FIGURE = 'Density along the axis at 0.6 ms.'
NOTES = '''Density and pressure are averages over the cells within 12 mm of the axis, section by section (5 mm, one cell). The step between the two gases is spread over about 10 cells, the shock over 3;
with the scheme of second order that is usual. The GUI warns that nothing drives the flow (it looks for an inlet); the run was started all the same.'''
R_AIR = 8314.462618 / 28.96
S = 554.0803
T1, T2 = 3e-4, 6e-4


def spec(variant, kind):
    return {'form': '3D', 'ops': [G.cyl([-0.5, 0, 0], [0.5, 0, 0], 0.05, 'wall', ['left', 'right'])], 'types': {'wall': 'wall', 'left': 'wall', 'right': 'wall'}, 'mesh': {'maxCellSize': 0.005},
            'cores': 3, 'threads': 3, 'limitMinutes': 25,
            'setup': [('physics.flow', 'supersonic'), ('physics.inviscid', True), ('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.molWeight', 28.96), ('physics.Cp', 3.5 * R_AIR),
                      ('initial.p', 1e4), ('initial.T', 1e4 / 0.125 / R_AIR), ('initial.U', [0, 0, 0]),
                      ('add', {'start': 'shape', 'entry': 'driver', 'shape': {'type': 'box', 'min': [-1, -1, -1], 'max': [0, 1, 1]}, 'set': {'p': '100000', 'T': '%.8g' % (1e5 / R_AIR)}}),
                      ('run.endTime', T2), ('run.deltaT', 1e-7), ('run.adjustTimeStep', True), ('run.maxCo', 0.2), ('run.writeInterval', T1)],
            'view': {'field': 'p', 'normal': [0, 0, 1], 'whole': [-0.5, 0.5, -0.05, 0.05], 'meshNormal': [1, 0, 0], 'detail': [0, 0.0505, 0, 0.0505]}}


def post(ctx):
    d = ctx.data_file('sod_tube.csv')
    c, vol = ctx.cells()
    p, t = ctx.field(ctx.time, 'p'), ctx.field(ctx.time, 'T')
    rho = p / R_AIR / t
    g = np.linspace(-0.4975, 0.4975, 200)                       # sections one cell long
    on = np.round((c[:, 0] + 0.4975) / 0.005).astype(int).clip(0, 199)
    axis = np.hypot(c[:, 1], c[:, 2]) < 0.012

    def mean(v, w):                                             # a snapped mesh leaves a section without a cell centre here and there: between its neighbours
        n = np.bincount(on[w], vol[w], 200)
        return np.interp(g, g[n > 0], np.bincount(on[w], (v * vol)[w], 200)[n > 0] / n[n > 0])
    ra, pa = mean(rho, axis), mean(p, axis)
    ref = np.array([np.interp(np.linspace(x - 0.0025, x + 0.0025, 11), d['x'], d['rho']).mean() for x in g])
    flat = (g > 0.05) & (g < 0.27)

    def front(time):                                            # where the pressure passes half way between plateau and rest
        q, tt = ctx.field(time, 'p'), None
        m = mean(q, axis)
        i = np.where((m > 20156.5) & (g > 0))[0].max()
        return g[i] + (m[i] - 20156.5) / (m[i] - m[i + 1]) * 0.005
    times = [x for x in ctx.times if float(x) > 0]
    a, b = front(times[0]), front(times[-1])
    spread = np.array([np.ptp(p[(on == i)]) for i in range(200)])
    return {'values': {'rho_L1_error': np.abs(ra - ref).mean(), 'p_star': pa[flat].mean(), 'shock_speed': (b - a) / (float(times[-1]) - float(times[0]))},
            'more': {'place of the shock at the end (m), exact %.4f' % (S * T2): b, 'largest pressure difference across the pipe on the plateau (Pa)': spread[flat].max()},
            'curves': {'rho': {'x': g, 'y': ra}, 'p': {'x': g, 'y': pa}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    d = PH.csv(PH.ROOT / 'references/data/sod_tube.csv')
    RP.reference(ax, d['x'], d['rho'], label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'rho', k, every=(0 if k == 'cut' else 5, 10))
    ax.set_xlabel('distance from the middle of the pipe (m)'), ax.set_ylabel('density (kg/m3)')
    ax.legend(frameon=False)
