"""Cylinder on a spring in a filled vessel, moved by the flow."""
import importlib.util
from pathlib import Path

import numpy as np

_s = importlib.util.spec_from_file_location('osc', Path(__file__).resolve().parents[1] / 'oscillating_cylinder' / 'case.py')
O = importlib.util.module_from_spec(_s)
_s.loader.exec_module(O)

TITLE = 'Cylinder on a spring, moved by the liquid'
ABOUT = '''The same cylinder and vessel, but now the cylinder hangs on a spring and is free to move along x. It gets a push of 0.02 m/s; the liquid slows the swing
(from 1.5 Hz in a vacuum to 0.99 Hz) and damps it. The liquid that moves along weighs more than the cylinder, which is a hard test for the coupling.'''
VARIANTS = ['main']
MESH_TEXT = O.MESH_TEXT
BOUNDARIES = 'vessel: wall; cylinder: moved by the flow, 15.708 kg and spring 1395.3 N/m per metre of length'
NOTES = '''The liquid pushes back on every correction of the cylinder's acceleration, so the corrections inside a time step have to be relaxed. The GUI does this by itself for a light body
(factor 0.71 here). Earlier runs with the usual 0.9 gave the same on cut cells (frequency +0.1 %, decrement +0.4 %), and with 0.5 set by hand on the snapped mesh (-0.1 %, +1.1 %).'''
FIGURE = 'Place of the cylinder over time; black: decay and frequency of the theory, drawn through the second peak of the snapped run.'
MASS, K, FD, DEC = 15.707963, 1395.3, 0.990043, 0.9678624
NUMERICS = 'transient, backward in time, Courant number at most 0.5; velocity: LUST, three quarters linear and one quarter upwind of second order, with limited slopes (what the GUI writes for "accurate")'


def spec(variant, kind):
    t = O.T
    return dict(O.fluid(), cores=4, limitMinutes=60, setup=O.BASE + [
        ('physics.bodyMotion', True), ('physics.bodyKind', 'walls'), ('physics.bodyPatches', ['inner']), ('physics.bodyMass', MASS * t), ('physics.bodyCentre', [0, 0, 0]),
        ('physics.bodyInertia', [1e-3, 1e-3, 1e-3]), ('physics.bodyFreeX', True), ('physics.bodyFreeY', False), ('physics.bodyFreeZ', False), ('physics.bodyTurnX', False), ('physics.bodyTurnY', False),
        ('physics.bodyTurnZ', False), ('physics.bodyVelocity', [0.02, 0, 0]), ('physics.bodyRestraints', True), ('physics.bodySpringStiffness', K * t), ('physics.bodyRemesh', False),
        ('physics.bodyInner', 0.005), ('physics.bodyOuter', 0.045), ('numerics.outerCorrectors', 5), ('run.endTime', 4.0), ('run.deltaT', 0.0025), ('run.adjustTimeStep', False), ('run.writeInterval', 4.0)])


def post(ctx):
    import run as RUN
    s = RUN.body_log_states(ctx.case)
    t, x = np.array([q[0] for q in s]), np.array([q[1][0] for q in s])
    peaks = []
    for i in range(1, len(x) - 1):                      # peaks and valleys, through three points
        if (x[i] - x[i - 1]) * (x[i + 1] - x[i]) <= 0 and abs(x[i]) > 1e-6:
            c = np.polyfit(t[i - 1:i + 2] - t[i], x[i - 1:i + 2], 2)
            d = -c[1] / (2 * c[0])
            peaks.append((t[i] + d, np.polyval(c, d)))
    pt, px = np.array(peaks[1:6]).T                    # without the first: the liquid still remembers the start
    period = 2 * np.polyfit(np.arange(len(pt)), pt, 1)[0]
    dec = -2 * np.polyfit(np.arange(len(px)), np.log(np.abs(px)), 1)[0]
    k = slice(None, None, 4)
    return {'values': {'f_damped': 1 / period, 'log_decrement': dec}, 'curves': {'x': {'x': t[k], 'y': x[k] * 1000}, 'peaks': {'x': [p[0] for p in peaks], 'y': [p[1] * 1000 for p in peaks]}}}


def figure(ax, res):
    import report as RP
    q = res.get(('main', 'snapped')) or next(iter(res.values()))
    t0, x0 = q['curves']['peaks']['x'][1], q['curves']['peaks']['y'][1]
    t = np.linspace(t0, 4, 300)
    d = DEC * FD
    RP.reference(ax, t, x0 * np.exp(-d * (t - t0)) * (np.cos(2 * np.pi * FD * (t - t0)) + d / (2 * np.pi * FD) * np.sin(2 * np.pi * FD * (t - t0))), label='linear theory')
    for (v, k), r in res.items():
        RP.curve(ax, r, 'x', k, every=(0 if k == 'cut' else 20, 40))
    ax.set_xlabel('time (s)'), ax.set_ylabel('place of the cylinder (mm)')
    ax.legend(frameon=False)
