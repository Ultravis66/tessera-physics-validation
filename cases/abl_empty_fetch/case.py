"""The wind over open, flat ground must leave as it came in."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Wind profile over open ground'
ABOUT = '''Wind blows over a kilometre of flat, open country. It comes in with the usual logarithmic profile and the turbulence that belongs to it. Nothing stands in its way, so it has to leave with the same profile (Richards and Hoxey 1993).
Every wind study of a building starts from this: if the empty country already changes the wind, the building stands in the wrong wind.'''
VARIANTS = ['main']
EXTRA = ['capped']
VARIANT_TEXT = {'main': 'limit of the turbulent viscosity raised (nutMaxCoeff 1e8)', 'capped': 'as the GUI sets it up: nutMaxCoeff at OpenFOAM\'s own value, 1e5'}
MESH_TEXT = 'slice one cell thick, 1000 m long and 200 m high, cells 8 m, 2 m near the ground'
BOUNDARIES = 'inlet: logarithmic profile, 5.67 m/s at 10 m, roughness length 0.03 m; ground: wall function for rough ground; top: speed and turbulence of the profile held; outlet: pressure'
NUMERICS = 'steady SIMPLE, k-epsilon, linearUpwind (GUI "balanced")'
NOTES = '''Two runs are shown: with OpenFOAM's cap on the turbulent viscosity as it stands ("capped"), and with the cap raised (the result above). OpenFOAM holds the turbulent viscosity of its RAS models below 100 000 times that of the fluid ("nutMaxCoeff"). In real wind it is over a million times that of air from 100 m up, so with the cap as it stands the dissipation is raised and the turbulence dies away over the fetch. That was the first result here.
OpenFOAM's own wind example (turbineSiting) sets 1e8, and so does this case, through the GUI's list of models. The version of the GUI used here has no field for it and does not point it out; the newer one has the setting ("Maximum turbulent viscosity ratio" under Numerics) and warns in cases of this size.
The GUI has no wind profile of its own: inlet, rough ground and the values at the top come from the list of models, and the numbers of the wind (constant/atmosphericBoundaryLayerProperties) from its "own file" entry.'''
FIGURE = 'Wind speed (marks, lower axis) and energy of the turbulence k (thin lines, upper axis) over the height at the outlet; black: the profile that came in.'
US, Z0, KAP, CMU, L, H = 0.4, 0.03, 0.41, 0.09, 1000.0, 200.0


def wind(z):
    return US / KAP * np.log((np.asarray(z, float) + Z0) / Z0)


def spec(variant, kind):
    abl = ('flowDir         (1 0 0);\nzDir            (0 1 0);\nUref            %.6f;\nZref            10;\nz0              constant %g;\nzGround         constant 0;\n' % (float(wind(10.0)), Z0))
    add = lambda name, field, patch, values: ('add', {'table': 'fvPatchField', 'name': name, 'field': field, 'patch': patch, 'values': values})       # noqa: E731
    k, eps = US**2 / math.sqrt(CMU), US**3 / KAP / (H + Z0)
    cap = [] if variant == 'capped' else [('add', {'table': 'RAS', 'name': 'kEpsilon', 'values': {'nutMaxCoeff': 1e8}})]
    return {'form': 'flat', 'flatten': {'thickness': 8.0}, 'ops': [G.box([0, 0, 0], [L, H, 32.0], ['inlet', 'outlet', 'ground', 'top', 'back', 'front'])],
            'types': dict(M.SIDES, inlet='patch', outlet='patch', ground='wall', top='patch'), 'mesh': {'maxCellSize': 8.0, 'localRefinement': {'ground': {'cellSize': 2.0, 'refinementThickness': 20.0}}},
            'cores': 2, 'threads': 2, 'limitMinutes': 20,
            'setup': [('physics.turbulence', 'kEpsilon')] + cap + [('physics.rho', 1.225), ('physics.mu', 1.8e-5), ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', float(wind(10.0))),
                      ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.top.role', 'velocityInlet'), ('boundaries.top.speed', 0.0),
                      ('add', {'file': 'constant/atmosphericBoundaryLayerProperties', 'text': abl}),
                      add('atmosphericBoundaryLayerVelocity', 'U', 'inlet', {'value': 'uniform (5 0 0)'}), add('atmosphericBoundaryLayerTurbulentKineticEnergy', 'k', 'inlet', {'value': 'uniform %g' % k}),
                      add('atmosphericBoundaryLayerTurbulentEpsilon', 'epsilon', 'inlet', {'value': 'uniform 0.01'}), add('nutAtmosphericBoundaryLayerWallFunction', 'nut', 'ground', {'value': 'uniform 0'}),
                      add('fixedValue', 'U', 'top', {'value': 'uniform (%.6f 0 0)' % float(wind(H))}), add('fixedValue', 'k', 'top', {'value': 'uniform %.6f' % k}), add('fixedValue', 'epsilon', 'top', {'value': 'uniform %.6g' % eps}),
                      ('initial.U', [6.0, 0, 0]), ('numerics.residualTarget', 1e-6), ('run.iterations', 3000), ('run.writeEvery', 3000), ('run.steadyStop', False)],
            'view': {'field': 'U', 'whole': [0, L, 0, H], 'detail': [0, 60, 0, 40]}}


def post(ctx):
    z = np.r_[1.0, 2.0, 3.0, np.arange(4, 200, 4.0)]
    zc = float(ctx.cells()[0][0, 2])
    line = lambda x, f: ctx.probe(f, np.stack([0 * z + x, z, 0 * z + zc], 1))                     # noqa: E731
    u, k = line(L - 6.0, 'U:x'), line(L - 6.0, 'k')
    c, uw = ctx.cells()[0], ctx.field(ctx.time, 'U')[:, 0]
    low = c[:, 1][np.abs(c[:, 0] - L / 2) < 8].min()
    return {'values': {'U(10 m) at the outlet': float(np.interp(10, z, u)), 'k(10 m) at the outlet': float(np.interp(10, z, k))},
            'more': {'largest k over the height at the outlet (exact 0.533)': '%.3f' % k.max(), 'height of the lowest cell centre (m)': '%.2f' % low}, 'curves': {'U': {'x': u, 'y': z}, 'k': {'x': k, 'y': z}}}


def figure(ax, res):
    import report as RP
    z = np.linspace(0.5, H, 300)
    RP.reference(ax, wind(z), z, label='profile that came in')
    b = ax.twiny()
    b.plot([US**2 / math.sqrt(CMU)] * 2, [0, H], 'k-', lw=0.8)
    for (v, k), q in res.items():
        if v == 'capped':
            continue
        RP.curve(ax, q, 'U', k, ls='none', every=(0 if k == 'cut' else 2, 4))
        RP.curve(b, q, 'k', k, marker=None, lw=1.0, label='_')
    b.set_xlim(0, 1.2), b.set_xlabel('energy of the turbulence k (m2/s2), lines without marks')
    ax.set_xlim(0, 10), ax.set_xlabel('wind speed (m/s)'), ax.set_ylabel('height (m)')
    ax.legend(frameon=False, loc='upper left')
