"""Shock wave through air onto a helium cylinder."""
import os
from pathlib import Path

import numpy as np

import more_shapes as M
import two_fluids as V

TITLE = 'Shock wave hits a helium bubble'
ABOUT = '''A shock wave runs through air and hits a round column of helium. Sound is much faster in helium, so the shock races ahead inside, the column caves in from behind and a jet
of air shoots through it. The speeds of six features were measured from photographs in 1987.'''
VARIANTS = ['main']
PARTIAL = ['main', 'fine']
EXTRA = ['fine']
NAMES = {'fine': 'finer mesh'}
VARIANT_TEXT = {'fine': 'cells of half the size: 0.125 mm around the bubble and its path, 0.5 mm at the far ends'}
MESH_TEXT = 'half of a tube 89 mm high, 200 mm long; cells 0.25 mm around the bubble and its path, 1 mm at the far ends'
NOTES = '''The bubble holds helium with 28 % of air by mass (from leaks through its skin in the experiment), as in the calculation of Quirk and Karni. No viscosity to speak of, no surface tension, no skin.
The domain is a plain box, so cut cells and snapped cells give nearly the same mesh.
A first run was thrown away: the gas ahead of the shock had started at the speed of the inlet (114.5 m/s) instead of at rest, because the start speed was left at its default. It gave no result.
**Five of the six speeds are inside the limit; the back edge of the bubble is 11 to 13 % too fast on every mesh,** just outside the 11 % that the measurement allows.

| mesh | cells | back edge, rearmost point | back edge on the axis (first evaluation) |
|---|---|---|---|
| cut cells, 0.25 mm | 87,348 | 189.1 m/s, +11.2 % | 189.1 m/s, +11.2 % |
| snapped, 0.25 mm | 86,856 | 190.4 m/s, +12.0 % | 192.1 m/s, +13.0 % |
| cut cells, 0.125 mm | 346,027 | 191.6 m/s, +12.7 % | 191.3 m/s, +12.5 % |
| snapped, 0.125 mm | 344,708 | 192.6 m/s, +13.3 % | 192.9 m/s, +13.4 % |

**The point that is followed was changed after the first result.** At first the back edge was taken on the axis. Quirk and Karni follow the rearmost point of the bubble, which later lies off the axis, so the result now does the same. It hardly matters: the two points run nearly equally fast in that time.
**The cells are not the reason.** With cells of half the size the back edge is a little faster still, about 192 m/s.
The back edge speeds up while it is watched: about 172 m/s in the first 40 microseconds, 194 to 197 m/s from 40 to 100. So the number depends on the stretch over which it is taken. That stretch (10 to 100 microseconds) was fixed before the first run and has stayed so. Over which one the speed was taken in the experiment was not found. Quirk and Karni calculated 178 m/s, with cells of 0.056 mm.'''
FIGURE = 'Way of the shock and of the bubble along the axis over time. Squares: cut cells, circles: snapped. Black: measured speeds.'
G, R, T1, P1, MS = 1.4, 287.05, 293.15, 1.0e5, 1.22
P2 = P1 * (1 + 2 * G / (G + 1) * (MS ** 2 - 1))
RHO = (G + 1) * MS ** 2 / (2 + (G - 1) * MS ** 2)
T2, A1 = T1 * P2 / P1 / RHO, (G * R * T1) ** 0.5
U2 = 2 * A1 / (G + 1) * (MS - 1 / MS)
START, END, STEP = -0.040, 2.9e-4, 5e-6
LAW = {'x0': -0.025}


def spec(variant, kind):
    if not (Path(os.environ['TESSERA']) / 'tools/solver/fillshare.py').exists():                # both meshes with the same version
        raise RuntimeError('this case needs Tessera 972f0f11 or later (cells cut by the edge of the bubble are filled by their share)')
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                    # noqa: E731
    rows = [dict(kind='start', x=-0.09, y=0, patch='axis'), line(0.11, 0, 'axis'), line(0.11, 0.0445, 'outlet'), line(-0.09, 0.0445, 'top'), line(-0.09, 0, 'inlet')]
    gas = lambda i, W, cp: [('px.compressible_vof.f%d.%s' % (i, k), v) for k, v in (('law', 'gas'), ('W', W), ('Cp', cp), ('mu', 1.8e-5), ('Pr', 0.7))]            # noqa: E731
    f = 0.5 if variant == 'fine' else 1.0
    return {'form': 'flat', 'flatten': {'thickness': 0.001}, 'ops': [['add_outline', dict(rows=rows, thickness=0.004 * f)]], 'types': dict(M.SIDES, axis='symmetryPlane', top='symmetryPlane', inlet='patch', outlet='patch'),
            'mesh': {'maxCellSize': 0.001 * f, 'objectRefinements': {'bubble': {'type': 'box', 'cellSize': 0.00025 * f, 'centre': [0.008, 0.022, 0.002 * f], 'lengthX': 0.115, 'lengthY': 0.05, 'lengthZ': 0.02}}},
            'cores': 14, 'threads': 14, 'limitMinutes': 60,
            'setup': [('physics.flow', 'compressible_vof'), ('physics.phase1', 'helium'), ('physics.phase2', 'air')] + gas(1, 8314.46 / 1578, 1578 * 1.648 / 0.648) + gas(2, 8314.46 / R, R * 3.5) + [
                ('physics.turbulence', 'laminar'), ('physics.sigma', 0.0), ('physics.gravity', [0, 0, 0]), ('initial.fill', 'none'), ('initial.p', P1), ('initial.T', T1)] +
            V.region(1, 'cylinder', 'phase1', point1=[0, 0, -1], point2=[0, 0, 1], radius=0.025) + [
                ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', U2), ('boundaries.inlet.T', T2), ('boundaries.inlet.fluid', 'phase2'), ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.outlet.p', P1), ('initial.U', [0, 0, 0]),
                ('run.endTime', END), ('run.deltaT', 5e-8), ('run.maxCo', 0.25), ('run.maxAlphaCo', 0.25), ('run.surfaceStep', 'free'), ('run.writeInterval', STEP)],
            'requests': [('solve/extra', {'action': 'add', 'item': {'start': 'shape', 'shape': {'type': 'box', 'min': [-1, -1, -1], 'max': [START, 1, 1]}, 'set': {'p_rgh': str(P2), 'p': str(P2), 'T': str(T2), 'U': '(%g 0 0)' % U2}}})],
            'view': {'field': 'rho', 'label': 'density', 'unit': 'kg/m3', 'whole': [-0.03, 0.075, 0, 0.0445], 'detail': [-0.03, -0.01, 0, 0.015], 'cmap': 'gray', 'times': [('%g' % t, '%.0f microseconds after the shock reached the bubble' % (1e6 * t - 36)) for t in (8.5e-5, 1.4e-4, 2.4e-4)]}}


def post(ctx):
    x = np.arange(-0.089, 0.109, 0.0001)
    b = ctx.data.grid.GetBounds()
    z = 0.5 * (b[4] + b[5])
    axis, high = np.stack([x, 0 * x + 1.3e-4, 0 * x + z], 1), np.stack([x, 0 * x + 0.0430, 0 * x + z], 1)
    half = (P1 + P2) / 2
    way = {k: [] for k in ('shock', 'inside', 'behind', 'back', 'rear', 'front')}
    rows = np.arange(1.3e-4, 0.030, 0.00025)                                              # heights, one per row of fine cells
    net = np.stack([np.tile(x, len(rows)), np.repeat(rows, len(x)), 0 * np.tile(x, len(rows)) + z], 1)

    def place(q, level, i):                                                              # where the line crosses the level between points i and i + 1
        return x[i] + (level - q[i]) / (q[i + 1] - q[i]) * (x[i + 1] - x[i])
    for s in ctx.times:
        t = float(s)
        if t <= 0:
            continue
        c = ctx.at_time(s)
        p, ph, a = [np.asarray(c.probe(f, q), float) for f, q in (('p', axis), ('p', high), ('alpha.helium', axis))]
        i = np.where((ph[:-1] >= half) & (ph[1:] < half))[0]
        if len(i):
            way['shock'].append((t, place(ph, half, i[-1])))
        he = np.where(a > 0.5)[0]
        if len(he):
            way['back'].append((t, place(a, 0.5, he[0] - 1)))
            way['front'].append((t, place(a, 0.5, he[-1])))
            all_rows = np.asarray(c.probe('alpha.helium', net), float).reshape(len(rows), len(x))      # the rearmost point of the bubble, at any height
            way['rear'].append((t, min(place(q, 0.5, np.where(q > 0.5)[0][0] - 1) for q in all_rows if (q > 0.5).any())))
        i = np.where((p[:-1] - P1 >= 0.05 * (P2 - P1)) & (p[1:] - P1 < 0.05 * (P2 - P1)))[0]           # the foremost pressure rise on the axis
        if len(i):
            y = place(p, P1 + 0.05 * (P2 - P1), i[-1])
            way['inside' if y < 0.025 else 'behind'].append((t, y))
    w = {k: np.array(v) for k, v in way.items()}
    hit = np.interp(-0.025, w['shock'][:, 1], w['shock'][:, 0])

    def speed(k, lo=0.0, hi=1.0, xlo=-1.0, xhi=1.0):
        q = w[k]
        m = (q[:, 0] - hit >= lo) & (q[:, 0] - hit <= hi) & (q[:, 1] >= xlo) & (q[:, 1] <= xhi)
        return float(np.polyfit(q[m, 0], q[m, 1], 1)[0])
    v = {'incident_shock': speed('shock', -1, 9e-5), 'refracted_shock': speed('inside', xlo=-0.021, xhi=0.021), 'transmitted_shock': speed('behind', xlo=0.030, xhi=0.055),
         'upstream_edge': speed('rear', 1e-5, 1e-4), 'downstream_edge': speed('front', 1e-4, 2.4e-4), 'air_jet': speed('back', 1.2e-4, 2.0e-4)}
    return {'values': v, 'more': {'back edge on the axis, 10 to 100 microseconds after the hit (m/s), the measure of the first evaluation': speed('back', 1e-5, 1e-4)}, 'curves': {k: {'x': (q[:, 0] - hit) * 1e6, 'y': (q[:, 1] + 0.025) * 1000} for k, q in w.items()}}


def figure(ax, res):
    import report as RP
    text = {'shock': 'shock in air', 'inside': 'shock in helium', 'behind': 'shock behind the bubble', 'back': 'back of the bubble, then air jet', 'front': 'front of the bubble'}
    res = {(v, k): q for (v, k), q in res.items() if v == 'main'}
    for i, (name, a, b, va) in enumerate((('shock', 0, 120, 410), ('inside', 0, 55, 900), ('behind', 60, 120, 393), ('back', 0, 100, 170), ('front', 100, 240, 145), ('back', 120, 200, 230))):
        for (v, k), q in res.items():
            if i < 5:
                RP.curve(ax, q, name, k, every=(0 if k == 'cut' else 2, 5), label=text[name] if k == 'cut' else '_nolegend_', color='C%d' % i, ls='none')
            if k == 'cut' or len(res) == 1:
                x, y = np.array(q['curves'][name]['x']), np.array(q['curves'][name]['y'])
                m = (a + b) / 2
                ax.plot([a, b], np.interp(m, x, y) + 1e-3 * va * (np.array([a, b]) - m), 'k-', lw=1.2, label='measured speeds' if i == 0 else None)
    ax.set_xlim(-20, 250), ax.set_ylim(-5, 90), ax.set_xlabel('time since the shock reached the bubble (microseconds)'), ax.set_ylabel('way along the axis (mm)')
    ax.legend(frameon=False, fontsize=7)
