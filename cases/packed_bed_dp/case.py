"""Air blown slowly through a resting bed of beads."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Air through a resting bed of beads'
ABOUT = '''A bed of glass beads (0.5 mm, 0.1 m high) lies in a tube. Air comes up through it at half the speed that would lift the beads, so the bed stays at rest and holds the air back.
The pressure drop follows from the formula of Ergun (1952).'''
VARIANTS = ['main']
EXTRA = ['still']
VARIANT_TEXT = {'main': 'beads free to move, held up by their friction', 'still': 'the beads "Stationary (fixed bed)", a switch of the page'}
MESH_TEXT = 'tube of 50 mm diameter and 300 mm height, cells 5 mm, no wall layers'
BOUNDARIES = 'bottom: air at 0.1242 m/s (superficial), a plate holds the beads in; top: open; wall: no slip'
NUMERICS = 'transient, flow "Several phases" (two fluids) from the page\'s start "Fluidised bed", beads 0.5 mm, share 0.58, drag "Gidaspow (Ergun, Wen-Yu)"'
NOTES = '''Both meshes miss: the pressure drop is 14.9 % (cut cells) and 18.9 % (snapped) too small, the tolerance is 5 %. **The drag is right, the bed does not stay as it was set.**
The page's start "Fluidised bed" lets the beads move and holds them up by the friction between them. That friction carries the weight of the bed at a share of 0.57 at the bottom and less above (0.53 near the top), so the bed set to 0.58 loosens within the first half second and stays so. The air then finds more room: Ergun's formula reacts strongly to it.
Checked on the snapped mesh: Ergun's formula for the bed as it lies in the run gives 544 Pa over the measured height, the run gives 536 Pa (-1.5 %).
Checked with a second set-up ("still"): with the beads "Stationary (fixed bed)", a switch of the page, and nothing else changed, the errors are -0.9 % (cut cells) and -3.3 % (snapped), within the tolerance. The measuring line starts 2 mm above the bottom, which alone takes 2 % off.
The second set-up was made after the first result was seen. The result that counts is the first one. For a bed that is known to rest, use the switch.'''
FIGURE = 'Pressure along the axis of the tube at the end; black: Ergun.'
R, H, BED, D, VOID, U = 0.025, 0.3, 0.1, 5e-4, 0.42, 0.2485 / 2


def spec(variant, kind):
    e = 'px.euler.'
    b = 'px.euler.phases.r1.'
    return {'form': '3D', 'ops': G.tank(R, H), 'types': {'wall': 'wall', 'bottom': 'patch', 'top': 'patch'}, 'mesh': {'maxCellSize': 0.005}, 'cores': 4, 'threads': 2, 'limitMinutes': 40,
            'setup': [('physics.flow', 'euler'), ('press', 'euler.preset_bed'), (b + 'd', D), (b + 'rho', 2500.0), (b + 'alpha', 1 - VOID), ('px.euler.phases.r2.alpha', VOID), (e + 'level', BED),
                      ('boundaries.bottom.role', 'phaseInlet'), ('boundaries.bottom.by', 'superficial'), ('boundaries.bottom.amount_r2', U), ('boundaries.top.role', 'phaseOutlet'),
                      ('run.endTime', 3.0), ('run.writeInterval', 0.5)] + ([(b + 'still', True)] if variant == 'still' else []),
            'view': {'field': 'alpha.particles', 'label': 'share of beads', 'unit': '-', 'normal': [0, -1, 0], 'whole': [-R, R, 0, H], 'meshNormal': [0, 0, 1], 'detail': [0.0, 0.026, 0.0, 0.026], 'range': [0, 0.62]}}


def post(ctx):
    z = np.linspace(0.002, H - 0.002, 100)
    p = ctx.probe('p', np.stack([0 * z + 1e-5, 0 * z + 1e-5, z], 1))
    return {'values': {'dp_half': float(np.interp(0.002, z, p) - np.interp(0.2, z, p))}, 'curves': {'p': {'x': z * 1000, 'y': p - np.interp(0.29, z, p)}}}


def figure(ax, res):
    import report as RP
    dp = 660.1151
    RP.reference(ax, [0, BED * 1000, H * 1000], [dp, 0, 0], label='Ergun')
    for (v, k), q in res.items():
        if v == 'main':
            RP.curve(ax, q, 'p', k, every=(0 if k == 'cut' else 5, 10))
    ax.set_xlabel('height (mm)'), ax.set_ylabel('pressure above the top (Pa)')
    ax.legend(frameon=False)
