"""Stirred tank with a six-bladed disc turbine."""
import math

import numpy as np

import shapes as G

TITLE = 'Stirred tank (Rushton turbine)'
ABOUT = '''The classic mixer of the chemical industry: a disc with six upright blades in a tank with four baffles on the wall. One number, the power number, tells how much power it
takes at any size and speed.'''
VARIANTS = ['main']
MESH_TEXT = 'full tank of 288 mm, turbine of 96 mm; cells 5 mm, 1.25 mm at the blades, no wall layers'
NOTES = '''For information only: the measured value (4.99) could be read only second-hand, on a page of a simulation company that quotes Gimbun et al. 2012. The thickness of the blades, which changes
the number, is not given there; 2 mm was taken. The turning is modelled with a rotating frame in a drum round the turbine, with the blades standing at one place between the baffles.'''
FIGURE = 'Power number over the iterations. Black: measured value (second-hand).'
T, D, RPM, RHO, MU = 0.288, 0.096, 188.4, 998.2, 1.002e-3
N = RPM / 60


def spec(variant, kind):
    z, th = T / 3, 0.002
    ops = [['add_box', dict(min=[D / 4, -th / 2, z - D / 10], max=[D / 2, th / 2, z + D / 10], name='turbine')], ['pattern', dict(patches=['turbine'], count=6, axis='z')],
           G.cyl([0, 0, z - th / 2], [0, 0, z + th / 2], 0.036, 'disc', None, 96), G.uni(['turbine'], ['disc']), G.cyl([0, 0, z], [0, 0, T + 0.05], 0.005, 'shaft', None, 32), G.uni(['turbine', 'disc'], ['shaft']),
           ['rotate', dict(axis='z', angle=15, origin=[0, 0, 0])],
           ['add_box', dict(min=[T / 2 - T / 10, -0.0015, -0.02], max=[T / 2 + 0.02, 0.0015, T + 0.02], name='baffles')], ['pattern', dict(patches=['baffles'], count=4, axis='z')],
           G.cyl([0, 0, 0], [0, 0, T], T / 2, 'tank', ['bottom', 'surface'], 192), G.sub(['tank', 'bottom', 'surface'], ['baffles']), G.sub(['tank', 'bottom', 'surface', 'baffles'], ['turbine', 'disc', 'shaft'])]
    p = 'physics.rotation'
    return {'ops': ops, 'run': with_zone, 'info': True, 'types': {'turbine': 'wall', 'disc': 'wall', 'shaft': 'wall', 'baffles': 'wall', 'tank': 'wall', 'bottom': 'wall', 'surface': 'symmetryPlane'},
            'mesh': {'maxCellSize': 0.005, 'localRefinement': {'turbine': {'cellSize': 0.00125, 'refinementThickness': 0.003}, 'disc': {'cellSize': 0.00125, 'refinementThickness': 0.003}, 'baffles': {'cellSize': 0.0025, 'refinementThickness': 0.004}},
                     'objectRefinements': {'jet': {'type': 'box', 'cellSize': 0.0025, 'centre': [0, 0, z], 'lengthX': 0.15, 'lengthY': 0.15, 'lengthZ': 0.05}}},
            'cores': 14, 'threads': 14, 'limitMinutes': 60,
            'setup': [('physics.turbulence', 'kOmegaSST'), ('physics.rho', RHO), ('physics.mu', MU), (p, True), (p + 'Zone', 'drum'), (p + 'Axis', [0, 0, 1]), (p + 'Origin', [0, 0, 0]), (p + 'Rpm', RPM)] +
                     [('boundaries.%s.motion' % w, 'frame') for w in ('turbine', 'disc')] + [('boundaries.shaft.motion', 'rotating'), ('boundaries.shaft.axis', [0, 0, 1]), ('boundaries.shaft.rpm', RPM)] +
                     [('monitors.forcePatches', ['turbine', 'disc', 'shaft']), ('run.iterations', 2500), ('run.writeEvery', 2500), ('run.steadyStop', False)],
            'view': {'field': 'U', 'normal': [0, 1, 0], 'u': [1, 0, 0], 'origin': [0, 0.0005, 0], 'whole': [-0.144, 0.144, 0, 0.288], 'detail': [0.02, 0.06, 0.076, 0.116], 'range': [0, 0.9]}}


def with_zone(gui, folder, spec, kind, res):
    import bench as PH
    tank = PH.make_mesh(gui, folder, dict(spec, name='tank'), kind, res)
    s = gui.mesh_step(tank, folder / 'case', 'zone', {'name': 'drum', 'kind': 'cell', 'where': 'cylinder', 'point1': [0, 0, T / 3 - 0.022], 'point2': [0, 0, T / 3 + 0.022], 'radius': 0.072}, 8)
    res['mesh'].update(PH.read_status(s), status=s)
    return folder / 'case'


def post(ctx):
    f = ctx.monitor()['forces']
    t = np.array(f['time'])
    m = np.array(f['Mz'])
    np_ = np.abs(m) * 2 * math.pi * N / (RHO * N ** 3 * D ** 5)
    k = len(t) // 5
    return {'values': {'power_number': float(np_[-k:].mean())}, 'more': {'the number still moves by (last fifth of the run, %)': 100 * float(np.ptp(np_[-k:]) / np_[-k:].mean())},
            'curves': {'np': {'x': t[::5], 'y': np_[::5]}}}


def figure(ax, res):
    import report as RP
    for (v, k), q in res.items():
        RP.curve(ax, q, 'np', k, marker=None)
    ax.axhline(4.99, color='k', lw=1.2, label='measured (second-hand)')
    ax.set_ylim(0, 8), ax.set_xlabel('iteration'), ax.set_ylabel('power number')
    ax.legend(frameon=False)
