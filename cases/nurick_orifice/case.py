"""Water through a sharp-edged hole, with cavitation."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Cavitating orifice'
ABOUT = '''Water is pushed from a wide pipe through a hole of 8 mm. At the sharp edge the flow comes off the wall, the pressure there falls to the vapour pressure and a pocket of vapour narrows the hole: the harder it is pushed, the smaller the share of the ideal flow that gets through.
Nurick measured this in 1976 and put it into one formula, Cd = 0.62 sqrt((p1 - pv) / (p1 - p2)).'''
VARIANTS = ['p2.5', 'p5']
VARIANT_TEXT = {'p2.5': 'pushed with 2.5 bar', 'p5': 'pushed with 5 bar'}
MESH_TEXT = 'round slice (wedge) of 2 degrees, pipe of 23 mm diameter and 16 mm length, hole of 8 mm diameter and 32 mm length, cells 0.8 mm, 0.1 mm at the hole, no wall layers'
BOUNDARIES = 'inlet: total pressure 2.5 or 5 bar (absolute); outlet: 0.95 bar; walls: no slip'
NUMERICS = 'transient, flow "Free surface" with "Cavitation" (Schnerr-Sauer, vapour pressure 3540 Pa), k-omega SST with wall functions, water 1000 and vapour 0.02558 kg/m3'
NOTES = '''The flow rate is the mean over the last third of the run. The paper itself could not be read; the formula and the sizes are as in a published verification case (Ansys VMFL022).
At 5 bar the flow is not steady: over the last third of the run the share of the ideal flow swings between 0.61 and 0.72 (cut cells) and between 0.61 and 0.69 (snapped), and the pocket of vapour reaches almost to the outlet, where the pressure is held. A longer hole or a longer run could move the mean a little; neither was tried. At 2.5 bar it stays within 0.77 and 0.80.
On the cut mesh the sharp edge is bevelled by less than one cell of 0.1 mm, on the snapped mesh it is exact. The flow still comes off at the edge in both.'''
FIGURE = 'Share of the ideal flow over the driving pressure; black: formula of Nurick.'
R1, R2, PV, P2, RHO = 0.0115, 0.004, 3540.0, 95000.0, 1000.0


def nurick(p1):
    return 0.62 * np.sqrt((p1 - PV) / (p1 - P2))


def spec(variant, kind):
    p1 = float(variant[1:]) * 1e5
    U = math.sqrt(2 * (p1 - P2) / RHO)
    T = 0.048 / U
    c = 'px.cavitation.'
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': G.half_orifice(11.5, 16, 4, 32, 3.2), 'types': dict(M.SIDES, axis='symmetryPlane', wallBig='wall', face='wall', hole='wall', inlet='patch', outlet='patch'),
            'only': ['Cd(2.5 bar)' if variant == 'p2.5' else 'Cd(5 bar)'], 'mesh': {'maxCellSize': 0.0008, 'localRefinement': {'hole': {'cellSize': 0.0001, 'refinementThickness': 0.0015}}}, 'cores': 3, 'threads': 2, 'limitMinutes': 60,
            'setup': [('physics.flow', 'vof'), ('px.cavitation.on', True), ('physics.turbulence', 'kOmegaSST'), ('physics.gravity', [0, 0, 0]), ('physics.rho1', RHO), ('physics.mu1', 1e-3), ('physics.rho2', 0.02558), ('physics.mu2', 1.26e-6), ('physics.sigma', 0.0),
                      (c + 'model', 'SchnerrSauer'), (c + 'pSatBy', 'given'), (c + 'pSat', PV), ('boundaries.inlet.role', 'totalPressureInlet'), ('boundaries.inlet.p0', p1), ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.outlet.p', P2),
                      ('initial.fill', 'none'), ('+surface.regions', 'box'), ('px.surface.regions.r1.fluid', 'phase1'), ('px.surface.regions.r1.min', [-1, -1, -1]), ('px.surface.regions.r1.max', [1, 1, 1]), ('initial.p', P2), ('initial.U', [0.1 * U, 0, 0]),
                      ('run.endTime', round(8 * T, 5)), ('run.deltaT', 1e-7), ('run.writeInterval', round(2 * T, 5))],
            'view': {'field': 'alpha.water', 'label': 'share of water', 'unit': '-', 'whole': [0.010, 0.048, 0, 0.0116], 'detail': [0.0145, 0.0195, 0.002, 0.0055], 'range': [0, 1], 'ticks': 3}}


def post(ctx):
    p1 = float(ctx.variant[1:]) * 1e5
    f = ctx.dat('flow_outlet')
    t, q = f[:, 0], np.abs(f[:, 1])
    late = t > 2 / 3 * t[-1]
    wedge = 2.0 / 360.0
    ideal = math.pi * R2**2 * wedge * math.sqrt(2 * RHO * (p1 - P2))
    cd = q / ideal
    name = 'Cd(2.5 bar)' if ctx.variant == 'p2.5' else 'Cd(5 bar)'
    a = ctx.field(ctx.time, 'alpha.water')
    return {'values': {name: float(np.trapezoid(cd[late], t[late]) / (t[late][-1] - t[late][0])) if hasattr(np, 'trapezoid') else float(np.trapz(cd[late], t[late]) / (t[late][-1] - t[late][0]))},
            'more': {'lowest and highest over the last third': '%.3f, %.3f' % (cd[late].min(), cd[late].max()), 'largest share of vapour in a cell at the end': '%.3f' % (1 - a.min())}, 'curves': {'cd': {'x': t * 1000, 'y': cd}, 'point': {'x': [p1 / 1e5], 'y': [float(cd[late].mean())]}}}


def figure(ax, res):
    import report as RP
    p = np.linspace(1.8e5, 6e5, 200)
    RP.reference(ax, p / 1e5, nurick(p), label='Nurick')
    seen = set()
    for (v, k), q in res.items():
        RP.curve(ax, q, 'point', k, ls='none', every=1, **({'label': '_'} if k in seen else {}))
        seen.add(k)
    ax.set_xlabel('driving pressure (bar)'), ax.set_ylabel('share of the ideal flow Cd'), ax.set_ylim(0.5, 0.95)
    ax.legend(frameon=False)
