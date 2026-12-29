"""Sound in a round flat can: the first ring mode."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Ringing of a round air-filled can'
ABOUT = '''A flat round can (radius 0.1 m) is filled with air; in the middle the pressure is 100 Pa higher at the start. The bump sets off ring waves that run to and fro. The lowest tone follows from the
speed of sound and the first zero of the Bessel function J1: 2075 Hz.'''
VARIANTS = ['main']
MESH_TEXT = 'one cell thick (a slab first, then flattened), cells 2.5 mm (80 across), no layers'
BOUNDARIES = 'wall: slips, no heat'
NUMERICS = 'transient, backward in time, fixed step of 1.5e-6 s (sound crosses 0.2 of a cell); velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate")'
FIGURE = 'Spectrum of the pressure in the middle. The two black lines are the exact first and second tone.'
NOTES = '''The tone is read from the peak of the spectrum of 10 ms (Hann window, parabola through the peak).'''
A = 0.1
C0 = np.sqrt(1.4 * 8314.462618 / 28.96 * 288.15)
F1, F2 = 3.8317060 * C0 / 2 / np.pi / A, 7.0155867 * C0 / 2 / np.pi / A


def spec(variant, kind):
    return {'form': 'flat', 'flatten': {'thickness': 0.0025}, 'ops': [G.cyl([0, 0, 0], [0, 0, 0.01], A, 'outer', ['back', 'front'])], 'types': dict(M.SIDES, outer='wall'), 'mesh': {'maxCellSize': 0.0025},
            'cores': 2, 'threads': 2, 'limitMinutes': 25,
            'setup': [('physics.flow', 'compressible'), ('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.molWeight', 28.96), ('physics.Cp', 3.5 * 8314.462618 / 28.96), ('boundaries.outer.motion', 'slip'),
                      ('initial.p', 101325.0), ('initial.T', 288.15), ('initial.U', [0, 0, 0]),
                      ('add', {'start': 'shape', 'entry': 'bump', 'shape': {'type': 'cylinder', 'point1': [0, 0, -1], 'point2': [0, 0, 1], 'radius': 0.03}, 'set': {'p': '101425'}}),
                      ('numerics.timeScheme', 'backward'), ('numerics.accuracy', 'accurate'), ('numerics.outerCorrectors', 2), ('run.endTime', 0.01), ('run.deltaT', 1.5e-6), ('run.adjustTimeStep', False), ('run.writeInterval', 0.0025)],
            'monitors': [{'kind': 'probe', 'name': 'middle', 'field': 'p', 'point': [1e-4, 1e-4, 0.00125]}],
            'view': {'field': 'p', 'whole': [-A, A, -A, A], 'detail': [0.04, 0.102, 0.04, 0.102]}}


def post(ctx):
    a = ctx.mon('middle')
    t, p = a[:, 0], a[:, 1]
    dt = 1.5e-6
    g = np.arange(t[0], t[-1], dt)
    y = np.interp(g, t, p)
    y = (y - y.mean()) * np.hanning(len(y))
    n = 2 ** 18
    s = np.abs(np.fft.rfft(y, n))
    f = np.fft.rfftfreq(n, dt)
    peaks = []
    for lo, hi in ((1000, 2900), (2900, 5000)):
        w = np.where((f > lo) & (f < hi))[0]
        i = w[np.argmax(s[w])]
        q = np.polyfit(f[i - 3:i + 4] - f[i], s[i - 3:i + 4], 2)
        peaks.append(f[i] - q[1] / 2 / q[0])
    w = f < 6000
    # how much of the tone is left: swing in the first and the last 1.5 ms
    k = max(1, int(w.sum() // 400))
    return {'values': {'f01': peaks[0]}, 'more': {'second tone (Hz), exact %.1f' % F2: peaks[1]}, 'curves': {'s': {'x': f[w][::k], 'y': s[w][::k] / s[w].max()}, 'p': {'x': t[::10] * 1000, 'y': p[::10]}}}


def figure(ax, res):
    import report as RP
    for i, f in enumerate((F1, F2)):
        ax.axvline(f, color='k', lw=1.2, label='exact' if not i else None)
    for (v, k), q in res.items():
        RP.curve(ax, q, 's', k, every=(0 if k == 'cut' else 10, 20))
    ax.set_xlabel('frequency (Hz)'), ax.set_ylabel('strength of the pressure swing (largest = 1)')
    ax.legend(frameon=False)
