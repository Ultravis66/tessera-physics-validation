"""Capillary rise in a narrow tube (Jurin)."""
import numpy as np
import shapes as G
import more_shapes as M
import two_fluids as V

TITLE = 'Water climbing in a narrow tube'
ABOUT = '''The lower end of a tube of 2 mm stands in water. Surface tension with a contact angle of 45 degrees pulls the water up until its weight balances the pull
(10.12 mm). The calculation starts with 8 mm; the column swings past the rest height and settles.'''
VARIANTS = ['main']
EXTRA = ['fine']
VARIANT_TEXT = {'fine': 'cells half as large (0.05 mm), for information'}
MESH_TEXT = 'wedge of 2 degrees, one cell thick, cells 0.1 mm (10 over the radius), no layers'
BOUNDARIES = 'lower end: pressure 0 at the free level of the water outside, water may flow in; upper end: open to the air; wall: contact angle 45 degrees'
NOTES = '''Both meshes miss: the column settles 8 % (snapped) and 9 % (cut) too low. Finer cells do not help. What helps is a softer setting for keeping the surface sharp (interface compression): 1 is the usual value and
what the GUI fills in, and with 0.25 the finest mesh is inside the limit of 5 %. Snapped meshes, rest height against the exact 10.12 mm:

| Cells | Compression 1 (usual) | Compression 0.25 |
|---|---|---|
| 0.1 mm | -8.0 % | -4.7 % |
| 0.05 mm | -8.3 % | -5.3 % |
| 0.02 mm | -9.1 % | -4.1 % |

The verdict stays with the usual setting: a miss. For a thin tube or a small drop at rest, set the compression lower. The other 4 % are not explained.
The drop at rest shows the same: the solver's pull of the surface is too weak on small shapes. The results here keep the usual value.

The column still swings at the end. Its rest height is taken from the last three turning points. This replaced the mean of the last quarter after the first results were seen; it changed little
(snapped -7.99 to -8.04 %, cut -8.91 to -9.09 %).
With cut cells the time step the GUI picks for surface tension is set by the small sliced cells: 81,000 steps against 30,000 on the snapped mesh. The runs with cells half as large used a step limit of 0.01 ms given in the GUI.
The first run was set up wrongly: the start velocity was left at what the GUI filled in then (1 m/s along x). The water shot up and filled the whole tube. It starts at rest now.'''
FIGURE = 'Mean height of the water (volume over cross-section) over time; dotted: cells half as large, for information.'
R = 0.001


def spec(variant, kind):
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': G.half_pipe(R, 0.02, 0.0002 if variant == 'fine' else 0.0004), 'types': dict(M.SIDES, axis='symmetryPlane', wall='wall', inlet='patch', outlet='patch'),
            'info': variant == 'fine', 'mesh': {'maxCellSize': 5e-5 if variant == 'fine' else 1e-4}, 'cores': 1, 'threads': 1, 'limitMinutes': 120,
            'setup': V.base(998.2, 1.002e-3, 1.225, 1.81e-5, 0.07, [-9.81, 0, 0]) + [('boundaries.wall.wetting', 'angle'), ('boundaries.wall.contactAngle', 45.0), ('boundaries.inlet.role', 'pressureOutlet'),
            ('boundaries.inlet.backflow', 'allow'), ('boundaries.outlet.role', 'atmosphere'), ('initial.fill', 'none')] + V.region(1, 'box', 'phase1', min=[-1, -1, -1], max=[0.008, 1, 1]) +
            [('run.endTime', 0.4 if variant == 'fine' else 0.6), ('run.deltaT', 1e-6), ('run.writeInterval', 0.4 if variant == 'fine' else 0.6)] + ([('run.surfaceStep', 'given'), ('run.maxDeltaT', 1e-5)] if variant == 'fine' else []),
            'view': {'field': 'alpha.water', 'whole': [0.007, 0.013, 0, 0.001], 'detail': [0.009, 0.011, 0, 0.00105], 'range': [0, 1]}}


def post(ctx):
    m = ctx.monitor()['volume']
    t, v = np.array(m['time']), np.array(m['volume'])
    c, p, a = ctx.patch_cells('p', 'inlet', areas=True)
    h = v / a.sum()
    k = np.unique(np.searchsorted(t, np.linspace(0, t[-1], 300)).clip(0, len(t) - 1))
    s = np.interp(np.linspace(0, t[-1], 3001), t, h)            # the column still swings at the end: the middle of the swing from its last three turning points
    s = np.convolve(s, np.ones(15) / 15, 'valid')
    turn = [i for i in range(1, len(s) - 1) if (s[i] - s[i - 1]) * (s[i + 1] - s[i]) < 0]
    if len(turn) >= 3:
        middle, how = (s[turn[-3]] + 2 * s[turn[-2]] + s[turn[-1]]) / 4, 'the last three turning points'
    else:
        w = t > 0.75 * t[-1]
        middle, how = np.trapz(h[w], t[w]) / (t[w][-1] - t[w][0]), 'the mean of the last quarter'
    return {'values': {'mean_height': middle}, 'more': {'taken from': how, 'turning points (mm)': [round(float(s[i]) * 1000, 2) for i in turn]}, 'curves': {'h': {'x': t[k], 'y': h[k] * 1000}}}


def figure(ax, res):
    import report as RP
    ax.axhline(10.12159, color='k', lw=1.2, label='exact rest height')
    for (v, k), q in res.items():
        if v == 'main':
            RP.curve(ax, q, 'h', k, every=(0 if k == 'cut' else 12, 25))
        else:
            ax.plot(q['curves']['h']['x'], q['curves']['h']['y'], ':', color=RP.STYLE[k]['color'], lw=1.2, label=RP.STYLE[k]['label'] + ', cells half as large')
    ax.set_xlabel('time (s)'), ax.set_ylabel('mean height of the water (mm)')
    ax.legend(frameon=False)
