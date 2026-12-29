"""Oblique shock at Mach 5 on a 15 degree wedge, inviscid."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Mach 5 on a wedge of 15 degrees'
ABOUT = '''Air at Mach 5 meets a ramp of 15 degrees. A straight oblique shock starts at the corner; its angle, the pressure behind it and the Mach number
there follow exactly from the shock relations.'''
VARIANTS = ['central', 'ausm']
VARIANT_TEXT = {'central': 'the central flux of Kurganov (OpenFOAM\'s shockFluid)', 'ausm': 'the AUSM+-up flux (Tessera\'s add-on densityFluid)'}
MESH_TEXT = 'one cell thick, cells 6.3 mm, no layers (no friction)'
FIGURE = 'Pressure along a vertical line at x = 0.8 m, from the ramp up through the shock, over the pressure of the stream.'
NOTES = '''With the GUI's own setting (stop when the watched pressure stays within 0.05 % over 300 iterations) three of the four runs stopped after 1,100 to 1,400 iterations while
the shock was still moving: angle 20.1 to 21.6 degrees, 11 to 17 % too small. The runs here use a band of 0.002 % (a field in the GUI). The central flux then never stopped by itself and went on to
the 8,000 iterations allowed; the AUSM flux stopped after 2,500 to 2,800. The tolerances were not touched.'''
P1, T1, TH = 101325.0, 288.15, np.radians(15)
A1 = np.sqrt(1.4 * 287.05 * T1)


def spec(variant, kind):
    s = [('physics.flow', 'supersonic'), ('physics.inviscid', True), ('physics.fluid', 'air'), ('boundaries.inlet.role', 'supersonicInlet'), ('boundaries.inlet.velocity', [5 * A1, 0, 0]),
         ('boundaries.inlet.p', P1), ('boundaries.inlet.T', T1), ('boundaries.outlet.role', 'supersonicOutlet'), ('boundaries.top.role', 'supersonicOutlet'),
         ('initial.U', [5 * A1, 0, 0]), ('initial.p', P1), ('initial.T', T1), ('numerics.pseudoCo', 0.2), ('run.steadyBand', 0.002), ('run.iterations', 8000), ('run.writeEvery', 8000)]
    if variant != 'central':
        s.append(('numerics.densityFlux', variant))
    return {'form': 'flat', 'flatten': {'thickness': 0.00625}, 'ops': G.two_sides(G.ramp(0.2, 1.0, 0.8, 0.05, 15.0)), 'setup': s, 'mesh': {'maxCellSize': 0.00625},
            'types': dict(M.SIDES, bottom='wall', ramp='wall', inlet='patch', outlet='patch', top='patch'), 'cores': 2, 'limitMinutes': 15,
            'monitors': [{'kind': 'surface', 'name': 'pramp', 'patches': ['ramp'], 'field': 'p', 'operation': 'areaAverage'}],
            'view': {'field': 'Ma', 'detail': [-0.05, 0.15, -0.01, 0.13]}}


def mid(ctx):
    b = ctx.data.grid.GetBounds()
    return 0.5 * (b[4] + b[5])


def crossing(ctx, x, half):
    y = np.linspace(x * np.tan(TH) + 0.004, 0.79, 1200)
    p = ctx.probe('p', np.stack([np.full_like(y, x), y, np.full_like(y, mid(ctx))], 1))
    for i in range(len(y) - 1):
        if p[i] > half >= p[i + 1]:
            return y[i] + (y[i + 1] - y[i]) * (p[i] - half) / (p[i] - p[i + 1]), y, p
    return None, y, p


def post(ctx):
    half = P1 * (1 + 4.780827) / 2
    y1, y2 = crossing(ctx, 0.4, half)[0], crossing(ctx, 0.9, half)[0]
    # the even flow between ramp and shock, from 20 to 70 % of that height
    line, share = (v.ravel() for v in np.meshgrid(np.linspace(0.6, 0.95, 30), np.linspace(0.2, 0.7, 11)))
    pts = np.stack([line, line * np.tan(TH) + share * line * (np.tan(np.radians(24.32)) - np.tan(TH)), np.full_like(line, mid(ctx))], 1)
    _, y, p = crossing(ctx, 0.8, half)
    good = np.isfinite(p)
    return {'values': {'p2_over_p1': np.nanmean(ctx.probe('p', pts)) / P1, 'shock_angle': np.degrees(np.arctan((y2 - y1) / 0.5)), 'M2': np.nanmean(ctx.probe('Ma', pts))},
            'curves': {'p': {'x': y[good][::6], 'y': p[good][::6] / P1}}}


def figure(ax, res):
    import report as RP
    s = 0.8 * np.tan(np.radians(24.32171))
    RP.reference(ax, [0.8 * np.tan(TH), s, s, 0.8], [4.780827, 4.780827, 1, 1], label='exact')
    for (v, k), q in res.items():
        RP.curve(ax, q, 'p', k, every=(0 if k == 'cut' else 6, 13), label='%s, %s' % (RP.STYLE[k]['label'], v), marker={'central': RP.STYLE[k]['marker'], 'ausm': '^' if k == 'cut' else 'v'}[v],
                 lw=1.6 if v == 'central' else 0.9)
    ax.set_xlabel('height y at x = 0.8 m (m)'), ax.set_ylabel('pressure / pressure of the stream (-)')
    ax.legend(frameon=False)
