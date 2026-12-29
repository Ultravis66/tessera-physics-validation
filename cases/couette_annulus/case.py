"""Laminar flow between two cylinders, the inner one turning: turning wall, rotating frame, sliding mesh."""
import numpy as np
import shapes as G

TITLE = 'Flow between two cylinders, the inner one turning'
ABOUT = '''The ring between a turning inner cylinder (radius 0.5 m, 0.5 m/s) and a resting outer one (1 m) is filled with a viscous fluid.
The velocity follows u = A r + B / r exactly, and so does the torque. The same answer must come from a turning wall, from a rotating frame of
reference (MRF) and from a mesh of which the inner part turns.'''
VARIANTS = ['wall', 'frame', 'sliding']
VARIANT_TEXT = {'wall': 'the inner wall turns, the mesh stands still', 'frame': 'one rotating frame for all cells (steady), the inner wall turns with it, the outer stands still',
                'sliding': 'the inner part of the mesh (up to 0.75 m) turns with the wall, transient, two meshes joined at a ring'}
MESH_TEXT = 'cells 0.025 m, 20 across the gap; one cell thick (a slab first, then flattened); the sliding mesh is a slab of 3D cells'
NOTES = '''The velocity error is taken over all cells. A first evaluation along eight lines gave 1.7 % for the sliding mesh with cut cells: one point of the
lines lies on the sliding ring, and there the picture tool's values at the mesh points were wrong. The cell values were right. The picture tool has been mended since; the pictures here are made with the mended one.
The first sliding runs used time steps up to 0.07 s and the first-order scheme (Euler) and gave 7 to 8 % too much torque; with 0.01 s and the second-order scheme the error is below 1 %.'''
FIGURE = 'Velocity round the axis over the radius: exact solution (black), all runs. The curves lie on each other.'
RPM = 0.5 / 0.5 * 30 / np.pi


def spec(variant, kind):
    base = [('physics.turbulence', 'laminar'), ('physics.rho', 1.0), ('physics.mu', 0.025)]
    turning = [('boundaries.inner.motion', 'rotating'), ('boundaries.inner.axis', [0, 0, 1]), ('boundaries.inner.rpm', RPM)]
    end = [('monitors.forcePatches', ['inner']), ('numerics.residualTarget', 1e-6), ('run.iterations', 4000), ('run.writeEvery', 4000)]
    s = {'mesh': {'maxCellSize': 0.025}, 'cores': 1, 'limitMinutes': 6, 'form': 'flat', 'flatten': {'thickness': 0.1},
         'ops': G.two_sides(G.annulus_slab(0.5, 1.0, 0.1)), 'types': {'back': 'symmetryPlane', 'front': 'symmetryPlane', 'inner': 'wall', 'outer': 'wall'},
         'view': {'field': 'U', 'whole': [-1.05, 1.05, -1.05, 1.05], 'detail': [0.3, 0.8, 0.1, 0.5]}, 'thickness': 0.1}
    if variant == 'wall':
        return dict(s, setup=base + turning + end)
    if variant == 'frame':
        return dict(s, setup=base + [('physics.rotation', True), ('physics.rotationAxis', [0, 0, 1]), ('physics.rotationRpm', RPM),
                                     ('boundaries.inner.motion', 'frame'), ('boundaries.outer.motion', 'stationary')] + end)
    return dict(s, form='3D', run=joined, cores=4, limitMinutes=20,
                setup=base + [('boundaries.inner.motion', 'frame'), ('monitors.forcePatches', ['inner']), ('run.endTime', 12.0), ('run.deltaT', 0.01), ('run.adjustTimeStep', False), ('numerics.timeScheme', 'backward'),
                              ('numerics.outerCorrectors', 2), ('run.writeInterval', 12.0)])


def joined(gui, folder, spec, kind, res):
    """Two rings, meshed one by one and joined with the GUI's "Sliding mesh" dialog."""
    import bench as PH
    parts = {'stator': (0.75, 1.0, {'inner': 'interface_stator'}), 'rotor': (0.5, 0.75, {'outer': 'interface_rotor'})}
    worst, cells, texts = 0.0, 0, []
    for name, (ri, ro, names) in parts.items():
        def f(x):
            return names.get(x, x) if isinstance(x, str) else [f(y) for y in x] if isinstance(x, list) else {k: f(y) for k, y in x.items()} if isinstance(x, dict) else x
        ops = [[op, f(a)] for op, a in G.annulus_slab(ri, ro, 0.1)]
        case, res['mesh']['surface'] = gui.geometry(ops, folder, name)
        m = {'maxCellSize': 0.025}
        if kind == 'cut':
            m['cutCell'] = {'enabled': True}
        gui.settings(case, dict(m, renameBoundary={'newPatchNames': {'sides': {'type': 'symmetryPlane'}, ('inner' if name == 'rotor' else 'outer'): {'type': 'wall'}, list(names.values())[0]: {'type': 'patch'}}}))
        t = gui.mesh(case)
        q = PH.read_status(t)
        texts.append(name + ': ' + t)
        worst, cells = max(worst, q['maxSkewness'] or 99), cells + (q['cells'] or 0)
        if not q['verdict'].startswith('PASS'):
            res['mesh']['verdict'] = q['verdict']
    gui.post('solve/assemble', {'case': str(folder / 'stator'), 'rotor': str(folder / 'rotor'), 'name': 'case', 'folder': str(folder), 'axis': [0, 0, 1], 'origin': [0, 0, 0],
                                'rpm': RPM, 'method': 'slidingMesh', 'statorPatch': 'interface_stator', 'rotorPatch': 'interface_rotor'})
    res['mesh'].update(maxSkewness=worst, cells=cells, status='; '.join(texts))
    res['mesh'].setdefault('verdict', 'PASS')
    return folder / 'case'


def exact(r):
    # u = A r + B/r with u(0.5) = 0.5, u(1) = 0
    b = 0.5 / (1 / 0.5 - 0.5)
    return -b * r + b / r


def post(ctx):
    t = ctx.spec['thickness']
    f = ctx.monitor()['forces']
    torque = np.mean(np.array(f['Mz'])[-20:]) / t
    r = np.linspace(0.505, 0.995, 99)
    u = np.zeros_like(r)
    for a in np.radians([7, 52, 97, 142, 187, 232, 277, 322]):      # eight directions, away from the mesh's own axes
        p = np.stack([r * np.cos(a), r * np.sin(a), np.full_like(r, t * 0.5137 if ctx.spec.get('form') == '3D' else 0.0)], 1)
        if ctx.spec.get('form') != '3D':
            b = ctx.data.grid.GetBounds()
            p[:, 2] = 0.5 * (b[4] + b[5])
        u += (ctx.probe('U:y', p) * np.cos(a) - ctx.probe('U:x', p) * np.sin(a)) / 8
    good = np.isfinite(u)
    # the difference from the exact velocity over all cells, each with its volume, over the speed of the inner wall
    import vtk
    from vtk.util.numpy_support import vtk_to_numpy
    grid = ctx.data.grid
    cc, sz = vtk.vtkCellCenters(), vtk.vtkCellSizeFilter()
    cc.SetInputData(grid), cc.Update(), sz.SetInputData(grid), sz.Update()
    c, v = vtk_to_numpy(cc.GetOutput().GetPoints().GetData()).astype(float), np.abs(vtk_to_numpy(sz.GetOutput().GetCellData().GetArray('Volume')))
    w = vtk_to_numpy(grid.GetCellData().GetArray('U')).astype(float)
    rc = np.hypot(c[:, 0], c[:, 1])
    rms = np.sqrt((((w[:, 1] * c[:, 0] - w[:, 0] * c[:, 1]) / rc - exact(rc)) ** 2 * v).sum() / v.sum()) / 0.5
    return {'values': {'torque_per_m': abs(torque), 'u_theta_rms': rms}, 'curves': {'u': {'x': r[good], 'y': u[good]}}}


def figure(ax, res):
    import report as R
    r = np.linspace(0.5, 1, 100)
    R.reference(ax, r, exact(r), label='exact')
    marks = {'wall': 0, 'frame': 2, 'sliding': 4}
    for (v, k), q in res.items():
        R.curve(ax, q, 'u', k, every=(marks[v] * 2 + (3 if k == 'cut' else 0), 14), label='%s, %s' % ('cut cells' if k == 'cut' else 'snapped', v),
                ls='none', marker={'wall': 'o', 'frame': '^', 'sliding': 's'}[v])
    ax.set_xlabel('radius (m)'), ax.set_ylabel('velocity round the axis (m/s)')
    ax.legend(frameon=False)
