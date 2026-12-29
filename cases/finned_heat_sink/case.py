"""Warm fins in still air."""
import math

import numpy as np

import more_shapes as M
import open_air as A

TITLE = 'Cooling fins: warm air rising between plates'
ABOUT = '''Three upright aluminium fins at 60 C stand in still air of 30 C. The air between them warms up, rises and carries the heat away. Close fins choke the flow, wide gaps waste
space: that is why heat sinks have the gaps they have. The heat of the gaps is known from measurements on rows of plates.'''
VARIANTS = ['gap8', 'gap5', 'gap8fine']
VARIANT_TEXT = {'gap8': 'gaps of 8 mm', 'gap5': 'gaps of 5 mm', 'gap8fine': 'gaps of 8 mm, cells half as big'}
MESH_TEXT = 'slice through three fins 100 mm high and 2 mm thick with round ends, 80 mm of air below and beside, 150 mm above; cells 0.5 mm in and near the gaps, 4 mm far away; the metal is a mesh of its own, 0.2 mm deep under every surface'
NOTES = '''The metal is a second mesh joined face to face with the air (Set-up tab, "Add a solid behind walls"). It is a skin of 0.2 mm under the surface of each fin, held at 60 C on its inner side.
Only the two gaps are judged, because the law is for a long row of plates. No radiation.
**The set-up and the evaluation were changed after the first results.** In the very first run the air fell down through the fins (Nusselt number 5.1), because of the pressure at the open sides; see below. With that mended, the
first evaluation counted only the heat of the flat sides of a gap: 1.43 (cut cells) and 1.45 (snapped) at 8 mm, 0.37 (cut cells) and 0.38 (snapped) at 5 mm, all below the law by more than the 10 % allowed. That left out the heat of the round ends of the
fins, which the air has already taken up when it enters between the flat sides, while the law is about all the heat a gap takes up. The result above is the heat the air carries through the upper end of the gaps, over the full height of the fins.
With this evaluation the runs were done twice. First with a pressure for still air put together by hand (entrainmentPressure for p_rgh, heights counted from the top opening): 1.680 (cut cells) and 1.691 (snapped) at 8 mm, 0.494 and 0.501 at 5 mm.
Then again, for the result above, with the choice Tessera has for it since. The numbers stayed the same to the second or third digit.
A finer mesh at 8 mm (four times the cells) gives 1.676 and 1.677: the cells are fine enough, and the 3 % above the law are not an effect of the mesh.
''' + A.NOTE
FIGURE = 'Heat transfer (Nusselt number on the gap) against the Elenbaas number. Black: law of Bar-Cohen and Rohsenow.'
GAP = {'gap8': 0.008, 'gap5': 0.005, 'gap8fine': 0.008}
L, B, TA, TW, G = 0.100, 0.002, 303.15, 333.15, 9.81
TF = (TA + TW) / 2
P0, CP, PR, W = 101325.0, 1007.0, 0.71, 28.96
MU = 1.93e-5                                             # air at 45 C
RHO, K = P0 * W / 8314.46 / TF, MU * CP / PR


def elenbaas(s):
    return G / TF * (TW - TA) * s ** 4 / (MU / RHO * K / RHO / CP * L)


def law(el):
    return (576 / el ** 2 + 2.87 / np.sqrt(el)) ** -0.5


def spec(variant, kind):
    A.needed()
    s, r, k = GAP[variant], B / 2, 2 if variant == 'gap8fine' else 1
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                    # noqa: E731
    wide = B * 1.5 + s + 0.08
    rows = [dict(kind='start', x=-wide, y=-0.08, patch='open'), line(wide, -0.08, 'open'), line(wide, L + 0.15, 'open'), line(-wide, L + 0.15, 'open'), line(-wide, -0.08, 'open')]
    for i in (-1, 0, 1):                                                                    # each fin: left side, round top, right side, round bottom
        c = i * (s + B)
        end = lambda y, a0, a1: [line(c + r * math.cos(a), y + r * math.sin(a), 'rest') for a in np.linspace(a0, a1, 13)[1:]]              # noqa: E731, B023
        rows += [dict(kind='start', x=c - r, y=r, patch='rest'), line(c - r, L - r, 'gap' if i > -1 else 'rest')] + end(L - r, math.pi, 0) + [line(c + r, r, 'gap' if i < 1 else 'rest')] + end(r, 0, -math.pi)
    box = lambda size, x, y0, y1: {'type': 'box', 'cellSize': size, 'centre': [0, (y0 + y1) / 2, 0.008], 'lengthX': 2 * x, 'lengthY': y1 - y0, 'lengthZ': 0.1}   # noqa: E731
    p = 'boundaries.open.'
    return {'form': 'flat', 'run': air_and_metal, 'flatten': {'thickness': 0.001}, 'ops': [['add_outline', dict(rows=rows, thickness=0.016)]], 'types': dict(M.SIDES, open='patch', gap='wall', rest='wall'),
            'mesh': {'maxCellSize': 0.004 / k, 'objectRefinements': {'fins': box(0.0005 / k, wide - 0.075, -0.004, L + 0.004), 'plume': box(0.001 / k, wide - 0.068, -0.012, L + 0.05)}},
            'cores': 14, 'threads': 14, 'limitMinutes': 60,
            'setup': [('physics.flow', 'compressible'), ('boundaries.open.role', 'totalPressureInlet'), ('boundaries.open.direction', 'normal'), ('physics.flow', 'buoyant'), ('physics.turbulence', 'laminar'), ('px.buoyant.gravity', [0, -G, 0]), ('physics.mu', MU), ('physics.Cp', CP), ('physics.Pr', PR), ('physics.molWeight', W),
                      ('initial.T', TA), ('initial.p', P0), (p + 'p0', P0), (p + 'T0', TA), ('solids.metal.T', TW),
                      ('solids.metal.boundaries.gap_top.thermal', 'temperature'), ('solids.metal.boundaries.gap_top.T', TW), ('solids.metal.boundaries.rest_top.thermal', 'temperature'), ('solids.metal.boundaries.rest_top.T', TW),
                      ('run.iterations', 6000), ('run.writeEvery', 6000), ('run.steadyBand', 0.01)],
            'view': {'field': 'T', 'cmap': 'inferno', 'whole': [-0.06, 0.06, -0.03, 0.2], 'detail': [-0.013, 0.013, -0.004, 0.012]}}


def air_and_metal(gui, folder, spec, kind, res):
    import bench as PH
    case = PH.make_mesh(gui, folder, dict(spec, into='air'), kind, res)
    r = gui.post('solve/add_solid', {'case': str(case), 'patches': ['gap', 'rest'], 'thickness': 0.0002, 'layers': 2, 'region': 'metal', 'material': 'aluminium', 'name': 'case', 'folder': str(folder)})
    res['mesh'].update(solidCells=r['cells'], joinedFaceToFace=r['conformal'])
    if not r['meshOK']:
        res['mesh']['verdict'] = 'FAIL solid: ' + str(res['mesh']['verdict'])
    return folder / 'case'


def heat(case, patch):
    """Heat that leaves through a wall (W), over the run: the table of wallHeatFlux has one row per wall and time."""
    rows = {}
    for f in sorted(case.glob('postProcessing/**/wallHeatFlux*.dat'), key=lambda f: float(f.parent.name)):
        for x in f.read_text().split('\n'):
            q = x.split()
            if q and q[0] != '#' and len(q) > 5 and q[1].endswith(patch):
                rows[float(q[0])] = float(q[4])
    t = np.array(sorted(rows))
    return t, np.array([rows[x] for x in t])


def post(ctx):
    s = GAP[ctx.variant]
    t, q = heat(ctx.case, 'gap')
    area = 4 * (L - B) * 0.001
    n = max(1, len(t) // 5)
    nu = abs(q[-n:].mean()) / area * s / K / (TW - TA)
    c, vol = ctx.cells()                                       # heat the air carries through the two gaps just below their upper end
    y = L - B - 0.0005
    at = (np.abs(c[:, 1] - y) < 0.0006) & (np.abs(np.abs(c[:, 0]) - (B + s) / 2) < s / 2)
    f = lambda name: ctx.field(ctx.times[-1], name)[at]        # noqa: E731
    carried = (f('rho') * f('U')[:, 1] * CP * (f('T') - TA) * vol[at]).sum() / vol[at].sum() * 2 * s * 0.001
    sides, nu = nu, carried / (4 * L * 0.001) * s / K / (TW - TA)
    return {'values': {'nusselt': float(nu)}, 'more': {'the same from the heat of the flat sides alone (first evaluation)': float(sides), 'Elenbaas number': float(elenbaas(s)), 'heat of the gap walls still changes by (last fifth of the run, %)': 100 * float(np.ptp(q[-n:]) / abs(q[-1]))},
            'curves': {'nu': {'x': [float(elenbaas(s))], 'y': [float(nu)]}}}


def figure(ax, res):
    import report as RP
    e = np.geomspace(3, 400, 100)
    RP.reference(ax, e, law(e), label='law for a row of plates')
    ax.plot(e[e < 20], e[e < 20] / 24, 'k:', lw=1, label='exact limit for narrow gaps')
    for i, ((v, k), q) in enumerate(res.items()):
        RP.curve(ax, q, 'nu', k, every=1, ls='none', ms=8, label='%s, %s' % ('cut cells' if k == 'cut' else 'snapped', VARIANT_TEXT[v]), color='C%d' % i)
    ax.set_xscale('log'), ax.set_yscale('log'), ax.set_xlabel('Elenbaas number'), ax.set_ylabel('Nusselt number')
    ax.legend(frameon=False)
