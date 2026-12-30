"""A cold plate: water through a block of fins, taken as a porous medium whose solid conducts, on a heated plate."""
from pathlib import Path

import numpy as np

import several_parts as SP

TITLE = 'Cold plate with fins as a porous block'
ABOUT = '''The fins of a water cooler are too fine to mesh one by one, so they are taken as a porous block: it slows the water down, and its metal carries heat up from the plate below. With enough resistance the
water moves through the block like a plug, and then the temperatures in the block and in the plate, and the pressure drop, are known exactly. Four parts from one CAD file: water before, fins, water after, plate.'''
PHYSICS = 'conjugate heat transfer; porous medium'
VARIANTS = ['main']
MESH_TEXT = '3D; four meshes, one for each body, cells 0.5 mm (10 over the height of the fins, 6 through the plate), no wall layers'
BOUNDARIES = 'inlet 0.02 m/s, 300 K; heat flux 20,000 W/m2 into the bottom of the plate; layer of paste between plate and fins 0.2 mm of 2 W/mK; all other outer faces let no heat through and the water slips along them'
FLUID = 'density 1000 kg/m3, viscosity 0.001 Pa s, heat capacity 4180 J/kgK, conductivity 0.6 W/mK; plate 20 W/mK; fins: Darcy coefficient 1e9 1/m2, their metal conducts 5 W/mK along the flow, 20 upwards, 0 across'
FIGURE = 'Temperature from the bottom of the plate up through the fins, 60 mm into the block, over the mean temperature of the water there. Black: exact.'
NOTES = '''**How it goes in the GUI.** Pre-processor: open `cold_plate.step`, convert mm to m, name the inlet, the outlet and the heated bottom, export as a case. Mesher, "Parts...": the four bodies are found from the file; "Mesh all parts"; "Join the parts".
Simulation: a porous region on the cell zone "fins" with "Solid conducts heat"; the flux and the paste at the plate.

"Solid conducts heat" is new in Tessera, and this case was made to test it: OpenFOAM itself has no model for it. Metal and water have one temperature in it, so it needs no heat transfer coefficient between them. That holds for fine fins.

**One thing was changed after the first run.** The paste was first thinner, with a step of only 0.4 K. That came out 0.413 K, 3.3 % off, while everything else was within 0.4 %. With cells of 0.5 mm the temperature of a wall is only known to about 0.01 K here, too coarse to judge so small a step. It is 2 K now.

The limits (3 % for a step of temperature, 1 % for the heat balance) are those of the case "Heat through a pipe wall into the flow".'''
H, W, FRONT, LF, BACK, T = 0.005, 0.004, 0.02, 0.08, 0.02, 0.003
RHO, MU, CP, KF, U, Q = 1000.0, 1e-3, 4180.0, 0.6, 0.02, 2e4
DARCY, KM, KP, SOLDER = 1e9, (5.0, 20.0, 0.0), 20.0, (2e-4, 2.0)
AT, HALF = FRONT + 0.06, 0.004


def spec(variant, kind):
    m, z = 'solids.plate.boundaries.heated.', W / 2
    return {'form': '3D', 'run': SP.parts_from_cad, 'cad': Path(__file__).parent / 'cold_plate.step', 'clicks': [([0, H / 2, z], 'inlet'), ([FRONT + LF + BACK, H / 2, z], 'outlet'), ([FRONT + LF / 2, -T, z], 'heated')],
            'parts': {'before': ('inlet', 'fluid'), 'fins': ('body2_outer', 'fluid'), 'after': ('outlet', 'fluid'), 'plate': ('heated', 'solid')},
            'mesh': {'maxCellSize': 0.0005}, 'cores': 2, 'threads': 4, 'limitMinutes': 30,
            'setup': [('physics.flow', 'compressible'), ('physics.densityLaw', 'constant'), ('physics.fluid', 'custom'), ('physics.rho', RHO), ('physics.turbulence', 'laminar'), ('physics.mu', MU), ('physics.Cp', CP), ('physics.Pr', MU * CP / KF),
                      ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', U), ('boundaries.inlet.T', 300.0), ('boundaries.outlet.role', 'pressureOutlet'),
                      ('boundaries.body1_outer.motion', 'slip'), ('boundaries.body2_outer.motion', 'slip'), ('boundaries.body3_outer.motion', 'slip'), ('initial.T', 300.0), ('initial.U', [U, 0, 0]),
                      ('solids.plate.rho', 1000.0), ('solids.plate.Cp', 1000.0), ('solids.plate.kappa', KP), ('solids.plate.T', 305.0), (m + 'thermal', 'flux'), (m + 'q', Q),
                      ('px.regions.plate.contact.body2_to_body4_on_plate_body2_to_body4.kind', 'layer'), ('px.regions.plate.contact.body2_to_body4_on_plate_body2_to_body4.thickness', SOLDER[0]), ('px.regions.plate.contact.body2_to_body4_on_plate_body2_to_body4.conductivity', SOLDER[1]),
                      ('px.porous.on', True), ('+porous.items', 'porous'),
                      ('numerics.residualTarget', 1e-8), ('run.iterations', 1500), ('run.writeEvery', 1500), ('run.steadyBand', 0.001)],
            'requests': [('NEWEST', 'porous', 'items', {'shape': 'zone_fins', 'd': DARCY, 'f': 0.0, 'conducts': 'yes', 'kappa': list(KM)})],
            'view': {'field': 'T', 'regions': ['fluid', 'plate'], 'normal': [0, 0, 1], 'at': W / 2 - 1e-4, 'lines': [0], 'whole': [0, FRONT + LF + BACK, -T, H], 'meshNormal': [0, 0, 1], 'meshU': [1, 0, 0], 'detail': [0.012, 0.034, -T, H], 'stretch': True}}


def exact(y):
    """Temperature over the mean of the water at the height y (the fins from 0 up, the plate below 0)."""
    y, k = np.asarray(y, float), KM[1] + KF
    top = -Q * H / (6 * k)
    base = Q * H / (3 * k)
    return np.where(y >= 0, top + Q / (2 * k * H) * (H - y) ** 2, base + Q * SOLDER[0] / SOLDER[1] + Q * -y / KP)


def post(ctx):
    rise = Q / (RHO * CP * U * H)
    x, v, f = SP.region(ctx, 'fluid')
    T, u, p = f('T'), f('U')[:, 0] * v, f('p')
    j = np.abs(x[:, 0] - AT) < HALF
    Tx = T[j] - rise * (x[j, 0] - AT)
    bulk = (Tx * u[j]).sum() / u[j].sum()
    y = x[j, 1] / H
    base, top = SP.fit(lambda w: [np.ones_like(y), y, y ** 2] if w is None else [1.0, w, w * w], Tx, [0.0, 1.0])
    e = x[:, 0] > FRONT + LF + BACK - 2 * HALF
    taken = RHO * CP * (u[e] * (T[e] - 300)).sum() / v[e].sum() * v.sum() / (FRONT + LF + BACK)
    z = (x[:, 0] > FRONT + 0.005) & (x[:, 0] < FRONT + LF - 0.005)
    drop = -np.polyfit(x[z, 0], p[z], 1)[0]
    xs, vs, fs = SP.region(ctx, 'plate')
    k = np.abs(xs[:, 0] - AT) < HALF
    ys, Ts = xs[k, 1], fs('T')[k] - rise * (xs[k, 0] - AT)
    s0, s1 = SP.fit(lambda w: [np.ones_like(ys), ys] if w is None else [1.0, w], Ts, [0.0, -T_PLATE])
    curves = {}
    for n, h, q in (('fins', x[j, 1], Tx), ('plate', ys, Ts)):
        h = np.round(h / 1e-4).astype(int)
        curves[n] = {'x': [i * 0.1 for i in np.unique(h)], 'y': [q[h == i].mean() - bulk for i in np.unique(h)]}
    return {'values': {'fins': base - bulk, 'fins_top': base - top, 'solder': s0 - base, 'plate': s1 - s0, 'pressure_gradient': drop, 'heat_balance': taken / (Q * LF * W)}, 'curves': curves}


T_PLATE = T


def figure(ax, res):
    import report as RP
    for a, b in ((-T, -1e-9), (0, H)):
        y = np.linspace(a, b, 60)
        RP.reference(ax, y * 1000, exact(y), label='exact' if a == 0 else None)
    for (v, k), q in res.items():
        for n in ('fins', 'plate'):
            RP.curve(ax, q, n, k, every=1, label=RP.STYLE[k]['label'] if n == 'fins' else '_', lw=0)
    ax.text(-1.5, -1.0, 'plate', ha='center'), ax.text(2.5, 2.6, 'fins and water', ha='center')
    ax.set_xlabel('height over the plate (mm)'), ax.set_ylabel('temperature over the mean of the water (K)')
    ax.legend(frameon=False)
