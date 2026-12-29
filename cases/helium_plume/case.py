"""Helium rising from a slot, pulsing by itself."""
import math

import numpy as np

import more_shapes as M
import open_air as A

TITLE = 'Puffing helium plume'
ABOUT = '''Helium flows slowly out of a long slot in the floor and rises through still air. It does not rise evenly: at a steady beat a swirl rolls up at both sides, pinches the stream and
runs up with it, just like the flicker of a camp fire.'''
VARIANTS = ['main', 'half']
VARIANT_TEXT = {'main': 'the runs that are judged', 'half': 'a control: the right half only, with a mirror plane in the middle, so that both sides must roll up together'}
MESH_TEXT = 'slice 0.4 m wide, 0.6 m high; slot 20 mm wide with rounded edges; cells 0.5 mm at the mouth, 1 mm in the plume, 2 mm around it, 8 mm far away'
MOVIE = 'share of helium in the slice, the last 0.75 seconds, eight times slower than real.'
NOTES = A.NOTE
FIGURE = 'Speed upwards 20 mm above the middle of the slot.'
W, V, G = 0.020, 0.20, 9.81
RHO = 4.0026 / 28.96
RI = (1 - RHO) * G * W / V ** 2
F = 0.55 * RI ** 0.45 * V / W
END, FROM = 4.0, 1.5


def spec(variant, kind):
    A.needed()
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
            'movie': {'scene': 'puffs', 'fps': 10, 'width': 420, 'size': '600x700', 'flat': True, 'last': 60},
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
    ok = (f > 2) & (f < 60)
    k = slice(None, None, max(1, len(t) // 1500))
    return {'values': {'puffs_per_second': float(f[ok][np.argmax(amp[ok])])}, 'curves': {'v': {'x': t[k], 'y': v[k]}, 'spectrum': {'x': f[(f < 40)][::4], 'y': (amp / amp[ok].max())[(f < 40)][::4]}}}


def figure(ax, res):
    import report as RP
    for (v, k), q in res.items():
        RP.curve(ax, q, 'v', k, every=(0, 10 ** 6), marker=None, label=('cut cells' if k == 'cut' else 'snapped') + (', half' if v == 'half' else ''), alpha=1 if v == 'main' else 0.5)
    ax.set_xlim(2.0, 3.5), ax.set_xlabel('time (s)'), ax.set_ylabel('speed upwards (m/s)')
    ax.legend(frameon=False)
