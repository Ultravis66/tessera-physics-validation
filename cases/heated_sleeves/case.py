"""Water in a pipe of two sleeves that touch: a thin layer, a contact resistance, heat made in the outer sleeve."""
from pathlib import Path

import numpy as np

import several_parts as SP

TITLE = 'Two sleeves that touch, heated, round a water pipe'
ABOUT = '''Water flows in a pipe of two sleeves, one pushed over the other. Heat is made in the outer sleeve and has to cross the contact between the two, the inner sleeve, and a thin layer of scale before it
reaches the water. Each of these takes its own step of temperature, and in the developed part of the pipe every step is known exactly. Water and sleeves come from one CAD file with three bodies.'''
VARIANTS = ['main']
MESH_TEXT = 'a quarter of the pipe, 3D; three meshes, one for each body, cells 0.5 mm, no wall layers; the meshes need not match where the bodies touch'
BOUNDARIES = 'inlet 0.01 m/s, 300 K; heat made in the outer sleeve: 100 W for each metre of the full pipe; its outside, the ends of the sleeves and the two cut planes let no heat through; contact between the sleeves 0.002 m2K/W; layer between water and inner sleeve 0.5 mm of 0.5 W/mK'
FLUID = 'density 1000 kg/m3, viscosity 0.001 Pa s, heat capacity 1000 J/kgK, conductivity 1 W/mK (chosen so that the flow develops fast); both sleeves 1 W/mK'
FIGURE = 'Temperature from the middle of the pipe outwards, 0.15 m from the inlet, over the mean temperature of the water there. Black: exact.'
NOTES = '''**How it goes in the GUI.** Pre-processor: open `pipe.step`, convert mm to m, name the two end faces of the water (inlet, outlet), export as a case. Mesher, "Parts...": the three bodies and the faces they share are found from the file; "Mesh all parts"; "Join the parts".
Simulation: the power of the outer sleeve and what lies in each contact are set at the region.

The limits (3 % for a step of temperature, 1 % for the heat balance) are those of the case "Heat through a pipe wall into the flow", which were set before that one was run.'''
R1, R2, R3, L, U, Q = 0.005, 0.007, 0.010, 0.2, 0.01, 100.0
RHO, CP, K, CONTACT, LAYER = 1000.0, 1000.0, 1.0, 2e-3, (5e-4, 0.5)
AT, HALF = 0.15, 0.004


def spec(variant, kind):
    h, i = 'px.regions.heater.', 'px.regions.inner.'
    d = 0.7 * R1 / 2 ** 0.5
    return {'form': '3D', 'run': SP.parts_from_cad, 'cad': Path(__file__).parent / 'pipe.step', 'clicks': [([0, -d, d], 'inlet'), ([L, -d, d], 'outlet')],
            'parts': {'water': ('inlet', 'fluid'), 'inner': ('body2_outer', 'solid'), 'heater': ('body3_outer', 'solid')},
            'mesh': {'maxCellSize': 0.0005}, 'cores': 4, 'threads': 4, 'limitMinutes': 30,
            'setup': [('physics.flow', 'compressible'), ('physics.densityLaw', 'constant'), ('physics.fluid', 'custom'), ('physics.rho', RHO), ('physics.turbulence', 'laminar'), ('physics.mu', 1e-3), ('physics.Cp', CP), ('physics.Pr', 1.0),
                      ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', U), ('boundaries.inlet.T', 300.0), ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.body1_outer.motion', 'slip'),
                      ('initial.T', 300.0), ('initial.U', [U, 0, 0])]
            + [('solids.%s.%s' % (r, k), v) for r in ('inner', 'heater') for k, v in (('rho', 1000.0), ('Cp', 1000.0), ('kappa', K), ('T', 310.0))]
            + [(h + 'source', 'power'), (h + 'power', Q * L / 4), (h + 'contact.body2_to_body3_on_heater_body2_to_body3.kind', 'resistance'), (h + 'contact.body2_to_body3_on_heater_body2_to_body3.resistance', CONTACT),
               (i + 'contact.body1_to_body2_on_inner_body1_to_body2.kind', 'layer'), (i + 'contact.body1_to_body2_on_inner_body1_to_body2.thickness', LAYER[0]), (i + 'contact.body1_to_body2_on_inner_body1_to_body2.conductivity', LAYER[1]),
               ('numerics.residualTarget', 1e-8), ('run.iterations', 1500), ('run.writeEvery', 1500), ('run.steadyBand', 0.001)],
            'view': {'field': 'T', 'regions': ['fluid', 'inner', 'heater'], 'normal': [0, -1, 0], 'at': 0.0004, 'meshAt': 0.15, 'lines': [R1, R2], 'whole': [0, L, 0, R3], 'meshNormal': [1, 0, 0], 'detail': [-R3, 0, 0, R3], 'stretch': True}}


def exact(r):
    """Temperature over the mean of the water, on radii r."""
    r = np.asarray(r, float)
    a, s = r / R1, Q / np.pi / K
    qv = Q / (np.pi * (R3 ** 2 - R2 ** 2))
    wall = s * 11 / 48
    i1 = wall + Q * LAYER[0] / LAYER[1] / (2 * np.pi * R1)
    i2 = i1 + Q * np.log(R2 / R1) / (2 * np.pi * K)
    o2 = i2 + Q * CONTACT / (2 * np.pi * R2)
    return np.where(r < R1, wall - s * (0.375 - a ** 2 / 2 + a ** 4 / 8), np.where(r < R2, i1 + Q * np.log(np.maximum(r, R1) / R1) / (2 * np.pi * K),
                    o2 + qv / (4 * K) * (2 * R3 ** 2 * np.log(np.maximum(r, R2) / R2) - (r ** 2 - R2 ** 2))))


def post(ctx):
    rise = Q / (RHO * CP * U * np.pi * R1 ** 2)
    got = {}
    for n in ('fluid', 'inner', 'heater'):
        x, v, f = SP.region(ctx, n)
        j = np.abs(x[:, 0] - AT) < HALF
        got[n] = np.hypot(x[j, 1], x[j, 2]), f('T')[j] - rise * (x[j, 0] - AT)
        if n == 'fluid':
            u = f('U')[:, 0] * v
            bulk = (got[n][1] * u[j]).sum() / u[j].sum()
            e = np.abs(x[:, 0] - (L - HALF)) < HALF
            taken = RHO * CP * (u[e] * (f('T')[e] - rise * (x[e, 0] - L) - 300)).sum() / v[e].sum() * v.sum() / L
    r, T = got['fluid']
    wall, = SP.fit(lambda w: [q ** 0 * np.ones_like(q) for q in [r / R1 if w is None else np.float64(w)]] + [(r / R1 if w is None else w) ** 2, (r / R1 if w is None else w) ** 4], T, [1.0])
    ri, Ti = got['inner']
    i1, i2 = SP.fit(lambda w: [np.ones_like(ri) if w is None else 1.0, np.log((ri if w is None else w) / R1)], Ti, [R1, R2])
    ro, To = got['heater']
    o2, o3 = SP.fit(lambda w: [np.ones_like(ro) if w is None else 1.0, np.log((ro if w is None else w) / R2), ((ro if w is None else w) / R2) ** 2 - 1], To, [R2, R3])
    curves = {}
    for n, (q, T) in got.items():
        edges = np.linspace({'fluid': 0, 'inner': R1, 'heater': R2}[n], {'fluid': R1, 'inner': R2, 'heater': R3}[n], {'fluid': 9, 'inner': 5, 'heater': 6}[n] + 1)
        k = np.digitize(q, edges)
        m = [i for i in range(1, len(edges)) if (k == i).any()]
        curves[n] = {'x': [q[k == i].mean() * 1000 for i in m], 'y': [T[k == i].mean() - bulk for i in m]}
    return {'values': {'water': wall - bulk, 'layer': i1 - wall, 'inner': i2 - i1, 'contact': o2 - i2, 'heater': o3 - o2, 'heat_balance': taken / (Q * L / 4)}, 'curves': curves}


def figure(ax, res):
    import report as RP
    for a, b in ((0, R1 - 1e-9), (R1, R2 - 1e-9), (R2, R3)):
        r = np.linspace(a, b, 60)
        RP.reference(ax, r * 1000, exact(r), label='exact' if a == 0 else None)
    for (v, k), q in res.items():
        for n in ('fluid', 'inner', 'heater'):
            RP.curve(ax, q, n, k, every=1, label=RP.STYLE[k]['label'] if n == 'fluid' else '_', lw=0)
    for x, t in ((4.1, 'water'), (6, 'inner'), (8.5, 'outer sleeve')):
        ax.text(x, -3.4, t, ha='center')
    ax.set_xlabel('distance from the axis (mm)'), ax.set_ylabel('temperature over the mean of the water (K)')
    ax.legend(frameon=False)
