"""A dye and the age of the water in a laminar pipe."""
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Dye and age of the water in a laminar pipe'
ABOUT = '''Water with a dye (Schmidt number 5) flows through a pipe of 20 mm at Reynolds number 20; the wall takes the dye up, so its concentration there is 0. Far from the inlet the
mean concentration falls evenly on a log scale: the Sherwood number is 3.657, as for heat. The age of the water at the outlet, weighted with the flow, is the volume over the flow rate: 400 s.'''
VARIANTS = ['main']
MESH_TEXT = 'wedge of 2 degrees, one cell thick, cells 0.5 mm (20 over the radius), no wall layers'
BOUNDARIES = 'inlet: 0.001 m/s (parabola), dye 1; wall: dye 0; outlet: pressure'
NUMERICS = 'steady SIMPLE, linearUpwind (GUI "balanced"); dye and age as function objects beside the flow'
NOTES = '''Dye and age come from "Additional models and settings": the function objects scalarTransport and age. The wall value of the dye is set with "Any OpenFOAM condition..." because the GUI starts the dye
with a wall that lets nothing through. The Monitors do not offer the dye as a quantity, so both are read from the saved fields.

**The age needs its switch "diffusion".** In a first run the age was left as the GUI adds it, without diffusion. Snapped cells gave 399.7 s, cut cells 66 s in place of 400 s: the equation solver for the age ran away
in the smallest cells ("solution singularity" and residuals of 1e17 in the log), and nothing else warned. With "diffusion" on, as here, or with an upwind scheme for the age it settles on both meshes. The mean age at the outlet
is volume / flow rate with or without diffusion.'''
FIGURE = 'Mixed mean of the dye along the pipe (log scale), and the mean age of the water passing each section.'
PANELS = 2
R, L, U, NU, SC = 0.01, 0.4, 0.001, 1e-6, 5.0


def spec(variant, kind):
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': G.half_pipe(R, L, 0.002), 'types': dict(M.SIDES, axis='symmetryPlane', wall='wall', inlet='patch', outlet='patch'),
            'mesh': {'maxCellSize': 0.0005}, 'cores': 2, 'threads': 2, 'limitMinutes': 15,
            'setup': [('physics.turbulence', 'laminar'), ('physics.rho', 1000.0), ('physics.mu', 1000 * NU), ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', U),
                      ('boundaries.inlet.profile', 'laminar'), ('boundaries.outlet.role', 'pressureOutlet'), ('initial.U', [U, 0, 0]),
                      ('add', {'table': 'functionObject', 'name': 'scalarTransport', 'entry': 'dye', 'values': {'field': 's', 'diffusivity': 'constant', 'D': '%g' % (NU / SC), 'schemesField': 's', 'writeControl': 'writeTime'}}),
                      ('add', {'table': 'fvPatchField', 'name': 'fixedValue', 'field': 's', 'patch': 'wall', 'values': {'value': 'uniform 0'}}),
                      ('add', {'table': 'functionObject', 'name': 'age', 'entry': 'age1', 'values': {'diffusion': 'true', 'executeControl': 'writeTime', 'writeControl': 'writeTime'}}),
                      ('numerics.residualTarget', 1e-8), ('run.iterations', 1500), ('run.writeEvery', 1500)],
            'view': {'field': 's', 'label': 'dye', 'unit': '-', 'origin': [0, 0.005, 0], 'whole': [0, 0.4, 0, 0.01], 'detail': [0, 0.012, 0, 0.0102], 'stretch': True, 'range': [0, 1]}}


def post(ctx):
    x = np.linspace(0.01, 0.39, 39)
    s = np.array([ctx.plane_average('s', [a, 0, 0], [1, 0, 0], 'flux') for a in x])
    age = np.array([ctx.plane_average('age', [a, 0, 0], [1, 0, 0], 'flux') for a in x])
    w = (x >= 0.2) & (x <= 0.35)
    slope = np.polyfit(x[w], np.log(s[w]), 1)[0]
    co, to, area = ctx.patch_cells('age', 'outlet', areas=True)
    _, uo = ctx.patch_cells('U:x', 'outlet')
    return {'values': {'Sh_developed': -slope * U * R * R / (NU / SC), 'mean_age_outlet': (to * uo * area).sum() / (uo * area).sum()}, 'curves': {'s': {'x': x, 'y': s}, 'age': {'x': x, 'y': age}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    d = PH.csv(PH.ROOT / 'references/data/graetz.csv')
    x = d['x/(R Re Pr)'] * R * 20 * SC
    w = x <= 0.41
    RP.reference(ax[0], x[w], d['bulk_theta'][w], label='series of Graetz')
    RP.reference(ax[1], [0, L], [0, L / U], label='exact: x / mean speed')
    for (v, k), q in res.items():
        RP.curve(ax[0], q, 's', k, every=(0 if k == 'cut' else 2, 4))
        RP.curve(ax[1], q, 'age', k, every=(0 if k == 'cut' else 2, 4))
    ax[0].set_yscale('log'), ax[0].set_ylabel('dye, mixed mean (-)'), ax[1].set_ylabel('mean age (s)')
    for a in ax:
        a.set_xlabel('distance from the inlet (m)'), a.legend(frameon=False)
