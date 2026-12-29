"""Womersley: pulsating laminar pipe flow."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Pulsating pipe flow'
ABOUT = '''The pressure at one end of a short pipe swings to and fro as a cosine, the other end stays at 0. The liquid follows late and with a profile that is flat in the middle
(Womersley number 4). Speed on the axis, its delay and the flow rate are known exactly.'''
VARIANTS = ['main']
EXTRA = ['long']
VARIANT_TEXT = {'long': 'the same with a pipe three times as long, everything read in the middle of it (a check of what the open ends do, not part of the judged case)'}
MESH_TEXT = '3D pipe of 20 mm, 20 mm long; cells 0.8 mm (25 across) and 3 wall layers, the first 0.15 mm, growth 1.2'
BOUNDARIES = 'inlet: pressure outlet with p = 0.4 Pa x cos(2 pi t / 3.927 s); outlet: 0 Pa; both let flow in; wall'
NUMERICS = 'transient, backward in time, Courant number at most 0.5, 400 steps a period; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate")'
NOTES = '''**Why the cut cells miss.** The liquid moves about 10 mm to and fro, half the length of this pipe, so what leaves at an open end comes back in. OpenFOAM lets it come back with the speed the cells at the end have
at that moment, and small differences there grow from period to period: at the peak of the pressure the speed on the axis is even from the inlet to three quarters of the pipe and then falls from 2.3 to 1.0 mm/s at the outlet (snapped: from 2.4 to 2.1).
In a pipe three times as long, read in its middle, both meshes with the same cells stay within the tolerances (cut cells -1.5 % and -0.9 %, "long" above). So it is the open ends of the short pipe, which the cut cells upset more, not the cells at the wall.

Amplitude and delay come from a sine fitted to the last of three periods. The GUI warns that nothing drives the flow (it looks for an inlet); the run was started all the same.'''
FIGURE = 'Speed on the axis over the last period, and (on the right) the profile at the end of the run, where the pressure is at its peak again.'
PANELS = 2
R, K, RHO, NU = 0.01, 0.02, 1000.0, 1e-5
LENGTH = {'main': 0.02, 'long': 0.06}
OM = 16 * NU / R ** 2
T = 2 * np.pi / OM


def exact(r, t):
    import scipy.special as sp
    lam = 1j ** 1.5 * 4
    return np.real(K / (1j * OM) * (1 - sp.jv(0, lam * np.asarray(r) / R) / sp.jv(0, lam)) * np.exp(1j * OM * np.asarray(t)))


def spec(variant, kind):
    dt, L = T / 400, LENGTH[variant]
    return {'form': '3D', 'ops': G.pipe(R, L), 'types': {'wall': 'wall', 'inlet': 'patch', 'outlet': 'patch'}, 'mesh': dict({'maxCellSize': 0.0008}, **M.layers(kind, 'wall', 3, 1.2, 0.00015)),
            'cores': 2 if variant == 'main' else 3, 'threads': 2, 'limitMinutes': 30,
            'setup': [('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.rho', RHO), ('physics.mu', RHO * NU),
                      ('boundaries.inlet.role', 'pressureOutlet'), ('boundaries.inlet.backflow', 'allow'), ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.outlet.backflow', 'allow'),
                      ('add', {'vary': 'boundaries.inlet.p', 'time': {'kind': 'sine', 'mean': 0, 'amplitude': RHO * K * L, 'frequency': 1 / T, 'start': -T / 4}}),
                      ('initial.U', [0, 0, 0]), ('numerics.timeScheme', 'backward'), ('numerics.accuracy', 'accurate'), ('numerics.outerCorrectors', 1), ('numerics.pressureCorrectors', 3),
                      ('run.endTime', 3 * T), ('run.deltaT', dt), ('run.adjustTimeStep', False), ('run.writeInterval', 3 * T)],
            'monitors': [{'kind': 'probe', 'name': 'axis', 'field': 'U', 'point': [L / 2, 1e-5, 1e-5]}],
            'view': {'field': 'U:x', 'normal': [0, 0, 1], 'whole': [0, L, -R, R], 'meshNormal': [1, 0, 0], 'detail': [0.002, 0.0102, 0.002, 0.0102]}}


def wave(t, y):
    """(amplitude, phase in degrees against the pressure) of the last period."""
    w = t > t[-1] - T * 0.9999
    m = np.stack([np.cos(OM * t[w]), np.sin(OM * t[w]), np.ones(w.sum())], 1)
    a, b, _ = np.linalg.lstsq(m, y[w], rcond=None)[0]
    return float(np.hypot(a, b)), float(np.degrees(np.arctan2(-b, a)))


def post(ctx):
    a, L = ctx.mon('axis'), LENGTH[ctx.variant]
    t, u = a[:, 0], a[:, 1]
    f = ctx.dat('flow_outlet')
    amp, phase = wave(t, u)
    q, qp = wave(f[:, 0], f[:, 1])
    if abs(q) > 1e-4:                               # a mass flow
        q /= RHO
    w = t > t[-1] - T
    r = np.linspace(-0.97, 0.97, 79) * R
    p = np.stack([np.full_like(r, L / 2), r * np.cos(0.3), r * np.sin(0.3)], 1)
    return {'values': {'u_centre_amplitude': amp, 'u_centre_phase': phase, 'Q_amplitude': q}, 'more': {'phase of the flow rate (deg), exact %.2f' % QPHASE: round(qp, 2)},
            'curves': {'axis': {'x': (t[w] - t[w][0]) / T, 'y': u[w] * 1000}, 'profile': {'x': r * 1000, 'y': ctx.probe('U:x', p) * 1000}}}


def _qphase():
    import scipy.special as sp
    lam = 1j ** 1.5 * 4
    return float(np.degrees(np.angle(K / (1j * OM) * (1 - 2 * sp.jv(1, lam) / (lam * sp.jv(0, lam))))))


QPHASE = _qphase()


def figure(ax, res):
    import report as RP
    s = np.linspace(0, 1, 200)
    RP.reference(ax[0], s, exact(0, s * T) * 1000, label='exact')
    r = np.linspace(-R, R, 200)
    RP.reference(ax[1], r * 1000, exact(np.abs(r), 0) * 1000, label='exact')
    for (v, k), q in ((i, q) for i, q in res.items() if i[0] == 'main'):
        RP.curve(ax[0], q, 'axis', k, every=(0 if k == 'cut' else 20, 40))
        RP.curve(ax[1], q, 'profile', k, every=(0 if k == 'cut' else 3, 6))
    ax[0].set_xlabel('time / period'), ax[0].set_ylabel('speed on the axis (mm/s)')
    ax[1].set_xlabel('distance from the axis (mm)'), ax[1].set_ylabel('speed at the peak of the pressure (mm/s)')
    ax[0].legend(frameon=False)
