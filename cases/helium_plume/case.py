"""Helium rising from a slot, pulsing by itself."""
import math

import numpy as np

import more_shapes as M
import open_air as A

TITLE = 'Puffing helium plume'
ABOUT = '''Helium flows slowly out of a long slot in the floor and rises through still air. It does not rise evenly: at a steady beat a swirl rolls up at both sides, pinches the stream and
runs up with it, just like the flicker of a camp fire.'''
VARIANTS = ['main']
EXTRA = ['slice', 'half']
NAMES = {'slice': 'first attempt, a thin slice', 'half': 'half a slice'}
VARIANT_TEXT = {'slice': 'a slice one cell thick through an endless slot, 20 mm wide, 0.20 m/s, cells down to 0.5 mm, two passes per time step',
                'half': 'a control for the slice: its right half only, with a mirror plane in the middle, so that both sides must roll up together'}
MESH_TEXT = 'the whole slot, 70 mm wide and 200 mm long, 20 mm deep, in a floor; room 0.56 x 0.62 m, 0.80 m high; cells 10 mm, split twice (to 2.5 mm) where weight or speed change, and joined again behind the plume: about 0.8 million cells, up to 0.35 m above the floor. The slices: 0.4 m wide, 0.6 m high, slot 20 mm wide'
FLUID = 'helium into still air, 293 K, 1 atm, laminar (no turbulence model); diffusion coefficient of helium in air 6.9e-5 m2/s; slot 70 mm wide, 0.25 m/s; Richardson number (1 - rho_he/rho_air) g W / V2 = 9.47'
BOUNDARIES = 'helium at an even speed 20 mm down in the slot; sides and top open to still air; floor a wall'
NUMERICS = 'transient, 2nd order in space, three passes per time step, Courant number 0.5, cells refined and joined every 5 steps'
NOTES = '''**This case misses, and the miss stays.** The strongest beat of the plume is 4.31 puffs per second. The law gives 5.40, so ours is 20 % too slow, and 15 % are allowed.

**The number is not sharp.** The plume puffs unevenly, and only about ten puffs fall into the two seconds that count. In so short a record beats closer than about 0.5 per second (10 %) cannot be told apart. While the run went on, the same measure gave 5.09 (up to 2.2 s), 4.75 (up to 2.75 s) and 4.31 (at the end).
A second look, which is not judged: the signal is most like itself after 0.203 s, and that is 4.93 per second, 9 % below the law. The spectrum was chosen before the run, so the spectrum decides. A longer run would give a sharper number; one second of flow takes three hours on 16 cores.

**What was changed after the first result.** The first attempt was a slice one cell thick through an endless slot 20 mm wide. It missed by 43 % (cut cells) and 47 % (snapped): after one second the flat plume leaned against one lip and snaked from side to side, and it no longer passed the point where the speed is taken.
Half a slice with a mirror plane in the middle cannot lean. It puffs evenly, 17 to 18 % too slowly, and its beat dies away. Air can flow in at the ends of a real slot and the swirls can break up along it, and a slice has neither. So the case now has the whole slot, 70 mm wide (the experiments had 20 to 70 mm), with a mesh that follows the plume and three passes per time step.
The expected value comes from the same law, and the tolerance was not changed.

**What we did not find out.** The whole slot was run on the snapped mesh only, and with one cell size: 2.5 mm in the plume, 28 cells across the slot. A finer mesh or a turbulence model may change the beat. We did not find how long the slot of the experiments was; 200 mm is our choice.
Wimer et al. give a second law, built on the area and the edge of the slot, which would ask for 5.86 per second here.

The "mass balance" in the table is a momentary value: the room breathes much more air in and out than the little helium that comes from the slot, which is what the difference is divided by.

''' + A.NOTE
FIGURE = 'Left: speed upwards 70 mm above the middle of the slot; the grey part is the start and does not count. Right: how strong each beat is in the rest; the band is the tolerance round the law.'
PANELS = 2
W, V, G = 0.020, 0.20, 9.81
RHO = 4.0026 / 28.96
RI = (1 - RHO) * G * W / V ** 2
F = 0.55 * RI ** 0.45 * V / W
# the whole slot: width, length, speed, end
W3, L3, V3, END3 = 0.070, 0.200, 0.25, 3.5
F3 = 0.55 * ((1 - RHO) * G * W3 / V3 ** 2) ** 0.45 * V3 / W3
END, FROM = 4.0, 1.5


def whole(kind):
    """The slot in full, with cells that follow the plume."""
    c, h, x, y, z = W3 / 7, 2 * W3 / 7, 4 * W3, 80 * W3 / 7, 0.310
    p = 'px.species.'
    s = lambda path, value: ('solve/set', {'path': path, 'value': value})                  # noqa: E731
    film = lambda name, layer, every: ('results/scene', {'name': name, 'scene': {'record': True, 'every': 'time', 'interval': 1.0 / every, 'layers': [layer],                  # noqa: E731
                                       'view': {'camera': {'preset': 'iso', 'axis': [0, 1, 0]}, 'cmap': 'inferno', 'ranges': {'HE': {'mode': 'fixed', 'min': 0, 'max': 1}}}}})
    cut = lambda normal, origin: {'kind': 'slice', 'field': 'HE', 'origin': origin, 'normal': normal, 'name': 'plane cut'}                  # noqa: E731
    return {'form': '3D', 'ops': [['add_box', dict(min=[-x, 0, -z], max=[x, y, z], faces=['open', 'open', 'floor', 'open', 'open', 'open'])],
                                  ['add_box', dict(min=[-W3 / 2, -h, -L3 / 2], max=[W3 / 2, 2 * c, L3 / 2], faces=['lip', 'lip', 'slot', 'lid', 'lip', 'lip'])],
                                  ['boolean', dict(operation='union', a=['open', 'floor'], b=['lip', 'slot', 'lid'])]],
            'types': {'floor': 'wall', 'lip': 'wall', 'slot': 'patch', 'open': 'patch'}, 'mesh': {'maxCellSize': c, 'rootBoxShift': 0.25 if kind == 'snapped' else 0.5},
            'cores': 16, 'threads': 16, 'limitMinutes': 900,
            'setup': [('physics.flow', 'compressible'), ('boundaries.open.role', 'totalPressureInlet'), ('boundaries.open.direction', 'normal'), ('physics.flow', 'species'), ('physics.turbulence', 'laminar'), ('physics.time', 'transient'),
                      ('initial.T', 293.15), ('initial.p', 101325.0), (p + 'gravityOn', True), (p + 'gravity', [0, -G, 0]), (p + 'mix', 'air 1'), (p + 'diffusion', 'fickian'), ('numerics.outerCorrectors', 1), ('run.endTime', END3),
                      ('run.deltaT', 1e-4), ('run.maxCo', 0.5), ('run.writeInterval', 0.25)],
            'requests': [('solve/rows', {'module': 'species', 'list': 'gases', 'action': 'remove', 'row': 'r3'}), ('solve/rows', {'module': 'species', 'list': 'gases', 'action': 'add', 'kind': 'HE'}),
                         ('NEWEST', 'species', 'gases', {'D': 6.9e-5}), s('boundaries.slot.role', 'velocityInlet'), s('boundaries.slot.speed', V3), s('boundaries.slot.T', 293.15), s('boundaries.slot.mix', 'HE 1'),
                         s('boundaries.open.p0', 101325.0), s('boundaries.open.T0', 293.15), s('boundaries.open.mix', 'air 1'), s('px.refine.on', True), s('px.refine.field', 'jump rho U'), s('px.refine.jump', 8.0),
                         s('px.refine.levels', 2), s('px.refine.every', 5), s('px.refine.buffer', 2), s('px.refine.balance', True), s('initial.U', [0, 0, 0]), s('numerics.outerCorrectors', 3), s('px.refine.cells', 3000000),
                         s('px.refine.box', True), s('px.refine.boxMin', [-4 * W3, -2 * c, -0.31]), s('px.refine.boxMax', [4 * W3, 5 * W3, 0.31]),
                         film('across', cut([0, 0, 1], [0, 0, 0.11 * c]), 300), film('along', cut([1, 0, 0], [0.11 * c, 0, 0]), 300)],
            'monitors': [{'kind': 'probe', 'name': n, 'point': q, 'field': 'U'} for n, q in (('above', [0.05 * c, W3, 0.1 * c]), ('left', [-W3 / 2, W3, 0.1 * c]), ('right', [W3 / 2, W3, 0.1 * c]))],
            'view': {'field': 'HE', 'label': 'share of helium by mass', 'unit': '-', 'cmap': 'inferno', 'whole': [-3 * W3, 3 * W3, -h, 10 * W3], 'detail': [-W3, W3, -h, W3]}}


def spec(variant, kind):
    A.needed()
    if variant == 'main':
        return whole(kind)
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                    # noqa: E731
    r, h = 0.003, 0.010
    arc = lambda cx, a0, a1: [line(cx + r * math.cos(a), -r + r * math.sin(a), 'floor') for a in np.linspace(a0, a1, 9)[1:]]      # noqa: E731
    rows = [dict(kind='start', x=-W / 2, y=-h, patch='slot'), line(W / 2, -h, 'slot'), line(W / 2, -r, 'floor')] + arc(W / 2 + r, math.pi, math.pi / 2) + [line(0.2, 0, 'floor'), line(0.2, 0.6, 'open'),
            line(-0.2, 0.6, 'open'), line(-0.2, 0, 'open'), line(-W / 2 - r, 0, 'floor')] + arc(-W / 2 - r, math.pi / 2, 0) + [line(-W / 2, -h, 'floor')]
    if variant == 'half':
        rows = [dict(kind='start', x=0, y=-h, patch='slot'), line(W / 2, -h, 'slot'), line(W / 2, -r, 'floor')] + arc(W / 2 + r, math.pi, math.pi / 2) + [line(0.2, 0, 'floor'), line(0.2, 0.6, 'open'), line(0, 0.6, 'open'),
                line(0, -h, 'middle')]
    box = lambda size, x, y0, y1: {'type': 'box', 'cellSize': size, 'centre': [0, (y0 + y1) / 2, 0.016], 'lengthX': 2 * x, 'lengthY': y1 - y0, 'lengthZ': 0.2}                  # noqa: E731
    p = 'px.species.'
    s = lambda path, value: ('solve/set', {'path': path, 'value': value})                  # noqa: E731
    return {'form': 'flat', 'flatten': {'thickness': 0.002}, 'ops': [['add_outline', dict(rows=rows, thickness=0.032)]], 'types': dict(M.SIDES, floor='wall', slot='patch', open='patch', **({'middle': 'symmetryPlane'} if variant == 'half' else {})),
            'mesh': {'maxCellSize': 0.008, 'objectRefinements': {'mouth': box(0.0005, 0.016, -0.008, 0.004), 'plume': box(0.001, 0.03, -0.02, 0.2), 'round': box(0.002, 0.07, -0.02, 0.45)}},
            'cores': 14, 'threads': 14, 'limitMinutes': 60,
            'setup': [('physics.flow', 'compressible'), ('boundaries.open.role', 'totalPressureInlet'), ('boundaries.open.direction', 'normal'), ('physics.flow', 'species'), ('physics.turbulence', 'laminar'), ('physics.time', 'transient'), ('initial.T', 293.15), ('initial.p', 101325.0), (p + 'gravityOn', True), (p + 'gravity', [0, -G, 0]),
                      (p + 'mix', 'air 1'), (p + 'diffusion', 'fickian'), ('numerics.outerCorrectors', 2), ('run.endTime', END), ('run.deltaT', 1e-4), ('run.maxCo', 0.5), ('run.writeInterval', END)],
            'requests': [('solve/rows', {'module': 'species', 'list': 'gases', 'action': 'remove', 'row': 'r3'}), ('solve/rows', {'module': 'species', 'list': 'gases', 'action': 'add', 'kind': 'HE'}),
                         ('NEWEST', 'species', 'gases', {'D': 6.9e-5}), s('boundaries.slot.role', 'velocityInlet'), s('boundaries.slot.speed', V), s('boundaries.slot.T', 293.15), s('boundaries.slot.mix', 'HE 1'),
                         s('boundaries.open.p0', 101325.0), s('boundaries.open.T0', 293.15), s('boundaries.open.mix', 'air 1'),
                         ('results/scene', {'name': 'puffs', 'scene': {'record': True, 'every': 'time', 'interval': 0.0125, 'layers': [{'kind': 'slice', 'field': 'HE', 'origin': [0, 0, 0.001], 'normal': [0, 0, 1], 'name': 'helium'}],
                                                                       'view': {'camera': {'preset': 'side', 'normal': [0, 0, 1]}, 'cmap': 'inferno', 'ranges': {'HE': {'mode': 'fixed', 'min': 0, 'max': 0.6}}}}})],
            'monitors': [{'kind': 'probe', 'name': 'above', 'point': [0.0003, W, 0.001], 'field': 'U'}],
            'view': {'field': 'HE', 'label': 'share of helium by mass', 'unit': '-', 'cmap': 'inferno', 'whole': [0 if variant == 'half' else -0.1, 0.1, -0.01, 0.4], 'detail': [0 if variant == 'half' else -0.02, 0.02, -0.01, 0.02]}}


def post(ctx):
    a = ctx.mon('above')
    t, v = a[:, 0], a[:, 2]
    m = t >= FROM
    s = np.arange(FROM, t[-1], 0.001)
    q = np.interp(s, t[m], v[m])
    q = q - q.mean()
    n = 16 * len(q)
    amp, f = np.abs(np.fft.rfft(q * np.hanning(len(q)), n)), np.fft.rfftfreq(n, 0.001)
    ok = (f > (1 if ctx.variant == 'main' else 2)) & (f < 60)
    k = slice(None, None, max(1, len(t) // 1500))
    return {'values': {'puffs_per_second': float(f[ok][np.argmax(amp[ok])])}, 'curves': {'v': {'x': t[k], 'y': v[k]}, 'spectrum': {'x': f[(f < 40)][::4], 'y': (amp / amp[ok].max())[(f < 40)][::4]}}}


def figure(ax, res):
    import report as RP
    q = res[('main', 'snapped')]
    RP.curve(ax[0], q, 'v', 'snapped', every=(0, 10 ** 6), marker=None)
    ax[0].axvspan(0, FROM, color='#8a8a85', alpha=0.15, lw=0), ax[0].set_xlim(0, END3), ax[0].set_xlabel('time (s)'), ax[0].set_ylabel('speed upwards (m/s)')
    RP.curve(ax[1], q, 'spectrum', 'snapped', every=(0, 10 ** 6), marker=None)
    ax[1].axvspan(0.85 * F3, 1.15 * F3, color='#8a8a85', alpha=0.2, lw=0), ax[1].axvline(F3, color='k', lw=1.2, label='law'), ax[1].set_xlim(0, 20), ax[1].set_ylim(0, 1.05)
    ax[1].set_xlabel('puffs per second'), ax[1].set_ylabel('strength (highest = 1)'), ax[1].legend(frameon=False)
