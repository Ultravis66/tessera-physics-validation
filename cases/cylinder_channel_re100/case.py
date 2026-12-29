"""DFG benchmark 2D-2: cylinder in a channel, Re 100, vortex street."""
import importlib.util
from pathlib import Path

import numpy as np

_s = importlib.util.spec_from_file_location('re20', Path(__file__).resolve().parents[1] / 'cylinder_channel_re20' / 'case.py')
C20 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(C20)

TITLE = 'Cylinder in a channel, Re 100: vortex street'
ABOUT = '''The same channel and cylinder as at Re 20, with five times the speed (1 m/s in the mean): vortices leave the cylinder in turn from above and
below. Compared are the largest drag, the largest lift and the frequency, over the last periods.'''
VARIANTS = ['main']
MESH_TEXT = 'one cell thick; cells 12.5 mm, 3.1 mm near the cylinder, 1.6 mm on it (64 over the diameter), 3 wall layers, the first 0.32 mm'
NOTES = '''An earlier run with cut cells and no wall layers gave drag +0.3 %, lift -1.0 % and frequency -0.2 %: the layers are not what makes the case work.
A first look at a run that had been stopped after 3.6 s showed the lift 10 % too low; the vortices need about 4 s to reach their full strength, so the runs go to 7 s and the last 3 s count.

The film comes from an extra run with the same mesh settings and set-up, with recording on. It gave the same drag, lift and frequency to five digits; the results on this page are those of the first run.'''
MOVIE = 'speed over one beat of the vortices (a third of a second), about six times slower than real.'
FIGURE = 'Lift coefficient over the last second, shifted so that the runs start with the same phase; black: the largest value and the period of the reference.'
U = 1.0
NUMERICS = 'transient, backward in time, Courant number at most 0.5; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate")'


def spec(variant, kind):
    s = C20.spec(variant, kind)
    s['setup'] = [('physics.time', 'transient')] + [q for q in s['setup'] if not q[0].startswith(('run.', 'boundaries.inlet.speed', 'initial.', 'numerics.residual'))] + [
        ('boundaries.inlet.speed', U), ('initial.U', [U, 0, 0]), ('numerics.timeScheme', 'backward'), ('numerics.outerCorrectors', 2), ('numerics.pressureCorrectors', 2),
        ('run.endTime', 7.0), ('run.deltaT', 5e-4), ('run.adjustTimeStep', False), ('run.writeInterval', 7.0)]
    s['mesh'] = C20.mesh(kind, 0.0016, 3, 3.2e-4)
    s.update(cores=4, limitMinutes=60)
    s['view'] = dict(s['view'], whole=[0, 2.2, 0, 0.41])
    return s


def post(ctx):
    f = ctx.monitor()['forces']
    q = 0.5 * U ** 2 * 0.1 * 0.05
    t, cd, cl = np.array(f['time']), np.array(f['Fx']) / q, np.array(f['Fy']) / q
    w = t > t[-1] - 3
    t, cd, cl = t[w], cd[w], cl[w]
    m = 0.5 * (cl.max() + cl.min())
    up = [t[i] + (t[i + 1] - t[i]) * (m - cl[i]) / (cl[i + 1] - cl[i]) for i in range(len(t) - 1) if cl[i] < m <= cl[i + 1]]
    st = (len(up) - 1) / (up[-1] - up[0]) * 0.1 / U
    a = up[-1] - 3 * (up[-1] - up[-2])
    n = (t >= a) & (t <= up[-1])
    pick = np.linspace(a, up[-1], 200)
    return {'values': {'Cd_max': cd.max(), 'Cl_max': cl.max(), 'strouhal': st},
            'curves': {'cl': {'x': pick - a, 'y': np.interp(pick, t[n], cl[n])}, 'cd': {'x': pick - a, 'y': np.interp(pick, t[n], cd[n])}}}


def figure(ax, res):
    import report as RP
    T = 0.1 / 0.3019
    ax.axhline(0.986, color='k', lw=1, label='reference: largest lift')
    for i in range(1, 4):
        ax.axvline(i * T, color='k', lw=1, ls=':', label='reference: period' if i == 1 else None)
    for (v, k), q in res.items():
        RP.curve(ax, q, 'cl', k, every=(0 if k == 'cut' else 7, 14))
    ax.set_xlabel('time (s)'), ax.set_ylabel('lift coefficient (-)')
    ax.set_ylim(-1.1, 1.5), ax.legend(frameon=False, loc='upper center', ncol=2)
