"""An actuator disk in a free stream."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Actuator disk in a free stream'
ABOUT = '''A disk of 1 m brakes the air like an ideal wind turbine: OpenFOAM's actuationDisk, induction factor 0.1. By the momentum theory of Rankine and Froude the air passes the disk at 0.9 of the
free speed and has 0.8 of it in the wake.'''
VARIANTS = ['main']
MESH_TEXT = 'wedge of 2 degrees, one cell thick: 15 m long, 5 m radius; cells 0.2 m, 0.05 m round the disk and its wake (20 across the disk)'
BOUNDARIES = 'inlet: 10 m/s, 0.1 % turbulence; outlet: pressure; side: slip'
NOTES = '''The disk is a zone of cells (cylinder, 0.1 m thick) with the model on it. The model puts the thrust of the disk area it is told into the cells of the zone, so for a wedge the area must be that of the wedge,
2/360 of the disk: 0.004363 m2. Nothing in the GUI says so.
This is the way over OpenFOAM's list of models ("actuationDisk"), where the area is written as it is typed. The GUI also has a row "Turbine or rotor disk" that asks for the radius. From version dd0e7e62 on, that row works out by itself
which share of the disk lies in the mesh. Checked with that version: with the true radius of 0.5 m it writes the same area, 0.004363 m2, and gives the same numbers on both meshes. The results here are the first ones.'''
FIGURE = 'Speed along the axis, a quarter of a radius off it; dotted: the values of the momentum theory at the disk and in the wake.'
U, AD, CP, CT = 10.0, np.pi / 4 * 2 / 360, 0.324, 0.36


def spec(variant, kind):
    ops = [G.box([-5, 0, 0], [10, 5, 1.0], ['inlet', 'outlet', 'axis', 'side', 'back', 'front'])]
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': ops, 'types': dict(M.SIDES, axis='symmetryPlane', side='wall', inlet='patch', outlet='patch'),
            'mesh': {'maxCellSize': 0.2, 'objectRefinements': {'wake': {'type': 'box', 'cellSize': 0.05, 'centre': [2, 0, 0.5], 'lengthX': 6, 'lengthY': 2.0, 'lengthZ': 2}}}, 'cores': 2, 'threads': 2, 'limitMinutes': 20,
            'setup': [('physics.fluid', 'air'), ('physics.rho', 1.225), ('physics.mu', 1.8e-5), ('physics.turbulence', 'kOmegaSST'), ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', U),
                      ('boundaries.inlet.intensity', 0.001), ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.side.motion', 'slip'), ('initial.U', [U, 0, 0]),
                      ('add', {'table': 'zoneGenerator', 'name': 'cylinder', 'entry': 'disk', 'values': {'zoneType': 'cell', 'point1': '(-0.05 0 0)', 'point2': '(0.05 0 0)', 'radius': '0.5'}}),
                      ('add', {'table': 'fvModel', 'name': 'actuationDisk', 'entry': 'turbine', 'values': {'cellZone': 'disk', 'diskDir': '(1 0 0)', 'Cp': '%g' % CP, 'Ct': '%g' % CT, 'diskArea': '%.8g' % AD, 'upstreamPoint': '(-4 0.1 0)'}}),
                      ('numerics.residualTarget', 1e-6), ('run.iterations', 3000), ('run.writeEvery', 3000), ('run.steadyBand', 0.01)],
            'monitors': [{'kind': 'probe', 'name': 'wake', 'field': 'U', 'point': [2, 0.125, 0]}],
            'view': {'field': 'U:x', 'origin': [0, 1, 0], 'whole': [-2, 5, 0, 2], 'detail': [-0.5, 1.0, 0, 1.0], 'range': [7.8, 10.2]}}


def post(ctx):
    c, vol = ctx.cells()
    u = ctx.field(ctx.time, 'U')[:, 0] / U
    r = np.hypot(c[:, 1], c[:, 2])
    disk = (np.abs(c[:, 0]) < 0.05) & (r < 0.5)
    wake = (np.abs(c[:, 0] - 2.0) < 0.05) & (r < 0.4)
    x = np.linspace(-3, 6, 91)
    y = ctx.probe('U:x', np.stack([x, 0 * x + 0.125, 0 * x], 1)) / U
    f = ctx.dat('flow_outlet')[-1, 1]
    return {'values': {'u_disk/U': (u * vol)[disk].sum() / vol[disk].sum(), 'u_wake/U': (u * vol)[wake].sum() / vol[wake].sum()},
            'more': {'volume of the zone over that of the wedge piece': vol[disk].sum() / (np.pi * 0.25 * 0.1 * 2 / 360)}, 'curves': {'u': {'x': x, 'y': y}}}


def figure(ax, res):
    import report as RP
    ax.axhline(0.9, color='k', lw=1, ls=':'), ax.axhline(0.8, color='k', lw=1, ls=':')
    ax.text(-2.9, 0.904, 'at the disk'), ax.text(-2.9, 0.804, 'wake')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'u', k, every=(0 if k == 'cut' else 4, 8))
    ax.axvline(0, color='0.7', lw=3, zorder=0)
    ax.set_xlabel('distance behind the disk (m)'), ax.set_ylabel('speed / free speed (-)')
    ax.legend(frameon=False)
