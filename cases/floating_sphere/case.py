"""A floating ball let go 30 mm above its rest place."""
import re
import numpy as np

import shapes as G
import two_fluids as V

TITLE = 'A ball bobbing on water'
ABOUT = '''A ball that floats half under water is lifted 30 mm and let go. It bobs up and down, makes rings of waves and comes to rest. Exactly this was measured with great care as a
test for wave energy machines.'''
MOVIE = 'at about half speed, water in yellow. One half is computed, the other half is its mirror image.'
VARIANTS = ['main']
MESH_TEXT = 'quarter of the ball, water 1.5 x 1.5 m and 0.9 m deep, 0.6 m of air (0.58 m snapped, 0.633 m cut cells, so that the water line falls between two rows of cells); cells 5 mm at the ball and at the water line up to 0.3 m from the middle, 10 mm at the water line up to 0.9 m from the middle, 40 mm elsewhere'
MOVIE = 'water and air in a cut through the ball, two seconds, about half as fast as real.'
NOTES = '''**A first pair of runs was thrown away.** The start fills whole cells with water, and far from the ball a row of 40 mm cells lay across the water line: the water there began 10 mm too high (snapped) or up to 25 mm too low (cut cells). The wave
from this trough reached the ball after 0.2 s and pushed it to and fro around a place 18 mm too low. Now a plane of the grid lies at the water line everywhere.
The runs cover 1.5 s, two periods, and not the 2 s first planned, because 2 s would have taken more than 90 minutes on this mesh.
On the snapped mesh a wind of up to 4 m/s builds up in the air just above the water, which is an artefact of the calculation (the ball never moves faster than 0.3 m/s). With the limit first set for the time step (Courant number 0.5) the step had shrunk to a fifth
at 0.5 s, so that run was stopped and started again with a limit of 2. The limit for the water line itself is separate (1) and was not changed. The run with cut cells was started with the limit of 0.5, but never came above 0.35. Up to 0.5 s the ball's height on the two meshes differed by less than 0.5 mm.
There are such false currents in the water too, at the water line far from the ball, where the cells are 40 mm. With cut cells the moving water holds 0.21 J at the end, more than the 0.08 J the quarter of the ball had to give (snapped: 0.07 J).
They stay far away and do not show in the ball's motion, which is nearly the same on both meshes; but do not read the waves far from the ball off these runs.'''
FIGURE = 'Height of the ball over its rest place. Black: linear theory of the paper (period 0.76 s, decay rate 0.695 1/s).'
R, MASS, DROP, LOW = 0.15, 7.056, 0.03, 0.0348


def spec(variant, kind):
    top = 0.58 if kind == 'snapped' else 0.6 + 0.1 / 3               # puts a grid plane at the water line for cells of every size (the grid is centred on the domain; cut cells shift it by a third)
    box = lambda size, x, zlo, zhi: {'type': 'box', 'cellSize': size, 'centre': [0, 0, (zlo + zhi) / 2], 'lengthX': 2 * x, 'lengthY': 2 * x, 'lengthZ': zhi - zlo}            # noqa: E731
    cut = {'kind': 'slice', 'field': 'alpha.water', 'origin': [0, 0.0005, 0], 'normal': [0, 1, 0], 'name': 'water'}
    return {'ops': [G.box([0, 0, -0.9], [1.5, 1.5, top], ['symx', 'far', 'symy', 'far', 'floor', 'air']), G.ball(R, 'ball', 192, (0, 0, DROP)), G.sub(['symx', 'far', 'symy', 'floor', 'air'], ['ball'])],
            'types': {'symx': 'symmetryPlane', 'symy': 'symmetryPlane', 'far': 'wall', 'floor': 'wall', 'air': 'patch', 'ball': 'wall'},
            'mesh': {'maxCellSize': 0.04, 'localRefinement': {'ball': {'cellSize': 0.005, 'refinementThickness': 0.02}},
                     'objectRefinements': {'near': box(0.005, 0.3, -0.04, 0.04), 'line': box(0.01, 0.9, -0.05, 0.05)}},
            'cores': 14, 'threads': 14, 'limitMinutes': 90,
            'setup': V.base(998.2, 1.002e-3, 1.2, 1.8e-5, 0.07, [0, 0, -9.82]) + [('boundaries.air.role', 'atmosphere'), ('initial.fill', 'level'), ('initial.fillLevel', 0.0),
                     ('px.bodies.on', True), ('numerics.outerCorrectors', 3),
                     ('run.endTime', 1.5), ('run.deltaT', 0.001), ('run.maxCo', 2), ('run.surfaceStep', 'given'), ('run.maxDeltaT', 0.002), ('run.writeInterval', 0.5)],
            'requests': [('solve/rows', {'module': 'bodies', 'list': 'bodies', 'action': 'add', 'kind': 'slide'}),
                         ('NEWEST', 'bodies', 'bodies', {'name': 'ball', 'patches': ['ball'], 'axis': [0, 0, 1], 'mass': MASS / 4, 'centre': [0, 0, DROP - LOW], 'inertia': [0.02, 0.02, 0.02], 'inner': 0.02, 'outer': 0.4}),
                         ('results/scene', {'name': 'bobbing', 'scene': {'record': True, 'every': 'time', 'interval': 0.04, 'layers': [cut], 'view': {'camera': {'preset': 'side', 'normal': [0, 1, 0]}, 'cmap': 'Blues',
                                                                         'ranges': {'alpha.water': {'mode': 'fixed', 'min': 0, 'max': 1}}}}})],
            'movie': {'scene': 'bobbing', 'fps': 12, 'width': 640, 'size': '2400x1600', 'flat': True, 'crop': (0.5, 0.2, 0.75, 0.52)},
            'view': {'field': 'U', 'normal': [0, -1, 0], 'u': [1, 0, 0], 'origin': [0, 0.0005, 0], 'whole': [0, 0.8, -0.3, 0.2], 'detail': [0.08, 0.24, -0.06, 0.06], 'contour': 'alpha.water'}}


def height(case):
    """(times, height over the rest place) from the mover's report in the solver log, the last one of each time step."""
    out, t = {}, None
    with open(case / 'log.foamRun', errors='replace') as f:
        for line in f:
            m = re.match(r'Time = ([0-9.eE+-]+)s?$', line.strip())
            if m:
                t = float(m.group(1))
            m = re.match(r'\s*Centre of rotation: \((\S+) (\S+) (\S+)\)', line)
            if m and t:
                out[t] = float(m.group(3))
    t = np.array(sorted(out))
    return t, np.array([out[q] for q in t]) + LOW          # it counts from the rest place of the ball's middle, minus LOW


def post(ctx):
    t, z = height(ctx.case)
    i = np.where(z[:-1] * z[1:] < 0)[0]
    cross = t[i] - z[i] * (t[i + 1] - t[i]) / (z[i + 1] - z[i])
    turns = [(0.0, DROP)] + [(t[j], z[j]) for a, b in zip(i[:-1], i[1:]) for j in [a + np.argmax(np.abs(z[a:b + 1]))]]
    pt, pz = np.array(turns).T
    return {'values': {'period': 2 * np.polyfit(np.arange(len(cross)), cross, 1)[0], 'decay_rate': -np.polyfit(pt, np.log(np.abs(pz)), 1)[0]},
            'more': {'turning points used': len(pt)}, 'curves': {'z': {'x': np.r_[0, t], 'y': 1000 * np.r_[DROP, z]}}}


def figure(ax, res):
    import report as RP
    t = np.linspace(0, 2, 400)
    om = 2 * np.pi / 0.76
    RP.reference(ax, t, 30 * np.exp(-0.695 * t) * (np.cos(om * t) + 0.695 / om * np.sin(om * t)), label='linear theory')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'z', k)
    ax.set_xlabel('time (s)'), ax.set_ylabel('height over the rest place (mm)')
    ax.legend(frameon=False)
