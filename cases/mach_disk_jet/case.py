"""Mach disk of an underexpanded jet."""
import math

import numpy as np

import more_shapes as M

TITLE = 'Shock diamonds: the Mach disk of a jet'
ABOUT = '''Air leaves a round nozzle at the speed of sound with much more pressure than the air outside. It overshoots, gets very thin and fast, and is stopped by a flat round
shock across the jet: the Mach disk, the bright spot in rocket and jet exhausts. Its distance from the nozzle follows a simple measured law.'''
VARIANTS = ['npr10', 'npr6']
VARIANT_TEXT = {'npr10': 'total pressure 10 times the outer pressure', 'npr6': 'total pressure 6 times the outer pressure'}
MESH_TEXT = 'wedge one cell thick; nozzle radius 5 mm; cells 0.2 mm in the jet up to 35 mm from the mouth, 0.8 mm outside'
FIGURE = 'Mean pressure along the axis of the jet. Dotted: place of the Mach disk by the measured law.'
NOTES = '''The time step is fixed (0.05 microseconds, Courant number about 0.3 in the jet). The automatic step of the solver came out 20 to 60 times shorter: OpenFOAM's shockFluid counts
the two side faces of the wedge as if sound crossed them, and at the axis these are a few micrometres apart.
A first set-up had the plane beside the nozzle open at a fixed pressure. The jet draws air in there, and with a fixed static pressure this inflow ran away after 0.3 ms (cut cells). The plane is now a wall
(a flange, 5 mm behind the mouth). A fixed static pressure at the far end failed too, when the first swirl of the jet passed it after 0.4 ms. The outer side and the far end now let still air in at its total pressure.'''
DE, PA, T0, G, R = 0.01, 1e5, 300.0, 1.4, 287.05
NPR = {'npr10': 10.0, 'npr6': 6.0}
END = 1.6e-3


def spec(variant, kind):
    p, T = 0.528282 * NPR[variant] * PA, T0 / 1.2
    u = math.sqrt(G * R * T)
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                            # noqa: E731
    rows = [dict(kind='start', x=-0.005, y=0, patch='axis'), line(0.08, 0, 'axis'), line(0.08, 0.04, 'outlet'), line(-0.005, 0.04, 'side'), line(-0.005, 0.007, 'flange'),
            line(0, 0.007, 'nozzle'), line(0, 0.005, 'nozzle'), line(-0.005, 0.005, 'nozzle'), line(-0.005, 0, 'inlet')]
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': [['add_outline', dict(rows=rows, thickness=0.0032)]], 'types': dict(M.SIDES, axis='symmetryPlane', nozzle='wall', flange='wall', inlet='patch', outlet='patch', side='patch'),
            'mesh': {'maxCellSize': 0.0008, 'objectRefinements': {'jet': {'type': 'box', 'cellSize': 0.0002, 'centre': [0.015, 0.01, 0.0016], 'lengthX': 0.042, 'lengthY': 0.024, 'lengthZ': 0.02}}},
            'cores': 4, 'threads': 4, 'limitMinutes': 40,
            'setup': [('physics.flow', 'supersonic'), ('physics.time', 'transient'), ('physics.inviscid', True), ('physics.fluid', 'air'), ('boundaries.inlet.role', 'supersonicInlet'), ('boundaries.inlet.velocity', [u, 0, 0]),
                      ('boundaries.inlet.p', p), ('boundaries.inlet.T', T), ('boundaries.outlet.role', 'totalPressureInlet'), ('boundaries.outlet.p0', PA), ('boundaries.outlet.T0', T0), ('boundaries.side.role', 'totalPressureInlet'), ('boundaries.side.p0', PA), ('boundaries.side.T0', T0),
                      ('initial.U', [0, 0, 0]), ('initial.p', PA), ('initial.T', T0), ('run.endTime', END), ('run.deltaT', 5e-8), ('run.adjustTimeStep', False), ('run.writeInterval', END / 32)],
            'view': {'field': 'Ma', 'origin': [0, 0, 0], 'whole': [-0.005, 0.045, 0, 0.02], 'detail': [-0.003, 0.007, 0, 0.009]}}


def post(ctx):
    x = np.arange(0.0005, 0.035, 0.0001)
    pts = np.stack([x, 0 * x + 0.00015, 0 * x], 1)
    rows, place = [], []
    for t in ctx.times:
        if float(t) < END / 2 - 1e-9:
            continue
        p = np.asarray(ctx.at_time(t).probe('p', pts), float)
        rows.append(p)
        near = x > 0.6 * (NPR[ctx.variant] / 2.4) ** 0.5 * DE                       # past the mouth, where the pressure only falls
        place.append(x[:-1][near[:-1]][np.argmax(np.diff(p)[near[:-1]])])
    return {'values': {'x_disk_over_D': float(np.mean(place)) / DE}, 'more': {'the disk moves to and fro by (standard deviation, in D)': float(np.std(place)) / DE,
                                                                             'moments in the mean': len(place), 'mean of the first and of the second half of them (in D)': '%.3f and %.3f' % tuple(float(np.mean(q)) / DE for q in (place[:len(place) // 2], place[len(place) // 2:]))},
            'curves': {'p': {'x': x / DE, 'y': np.mean(rows, 0) / PA}}}


def figure(ax, res):
    import report as RP
    for i, ((v, k), q) in enumerate(res.items()):
        RP.curve(ax, q, 'p', k, every=(3 * i, 24), label='%s, pressure ratio %g' % ('cut cells' if k == 'cut' else 'snapped', NPR[v]), alpha=1 if v == 'npr10' else 0.5)
    for v in VARIANTS:
        ax.axvline((NPR[v] / 2.4) ** 0.5, color='k', lw=1, ls=':', label='measured law' if v == 'npr10' else None)
    ax.set_yscale('log'), ax.set_xlabel('distance from the mouth / diameter'), ax.set_ylabel('pressure / outer pressure')
    ax.legend(frameon=False)
