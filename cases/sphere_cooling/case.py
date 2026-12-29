"""A hot ball cooling in air: heat conduction over time."""
import numpy as np
import shapes as G

TITLE = 'Hot ball cooling in air'
ABOUT = '''A steel ball of 100 mm at 400 K is cooled by air of 300 K with a heat transfer coefficient that makes the Biot number 1: the inside is then clearly warmer than the
surface. The exact solution is a series (Heisler chart).'''
VARIANTS = ['main']
MESH_TEXT = '3D ball, cells 5 mm (20 across), no layers'
FIGURE = 'Share of the starting temperature difference that is left in the middle and on the surface, over the Fourier number (time x diffusivity / radius squared).'
NOTES = ''
R, K, RHO, CP, H = 0.05, 16.2, 8000.0, 500.0, 324.0
TAU = R * R / (K / RHO / CP)


def spec(variant, kind):
    return {'form': '3D', 'ops': [G.ball(R, 'surface')], 'types': {'surface': 'wall'}, 'mesh': {'maxCellSize': 0.005}, 'cores': 1, 'threads': 2, 'limitMinutes': 15,
            'setup': [('physics.flow', 'solid'), ('physics.time', 'transient'), ('px.solid.rho', RHO), ('px.solid.Cp', CP), ('px.solid.kappa', K),
                      ('boundaries.surface.thermal', 'convection'), ('boundaries.surface.h', H), ('boundaries.surface.Ta', 300.0), ('initial.T', 400.0),
                      ('numerics.timeScheme', 'backward'), ('run.endTime', 1200.0), ('run.deltaT', 2.0), ('run.writeInterval', 1200.0)],
            'monitors': [{'kind': 'probe', 'name': 'middle', 'field': 'T', 'point': [1e-5, 1e-5, 1e-5]}, {'kind': 'surface', 'name': 'skin', 'patches': ['surface'], 'field': 'T', 'operation': 'areaAverage'}],
            'view': {'field': 'T', 'normal': [0, 0, 1], 'whole': [-0.052, 0.052, -0.052, 0.052], 'detail': [0, 0.052, 0, 0.052]}}


def post(ctx):
    c, s = ctx.mon('middle'), ctx.mon('skin')
    th = lambda a: (a[:, 1] - 300) / 100                # noqa: E731
    one = lambda a: float(np.interp(TAU, a[:, 0], th(a)))                # noqa: E731
    return {'values': {'theta_centre(Fo 1)': one(c), 'theta_surface(Fo 1)': one(s)},
            'curves': {'centre': {'x': c[::5, 0] / TAU, 'y': th(c)[::5]}, 'surface': {'x': s[::5, 0] / TAU, 'y': th(s)[::5]}}}


def figure(ax, res):
    import bench as PH
    import report as RP
    d = PH.csv(PH.ROOT / 'references/data/sphere_cooling.csv')
    RP.reference(ax, d['Fo'], d['theta_centre'], label='series')
    RP.reference(ax, d['Fo'], d['theta_surface'], label=None)
    for (v, k), q in res.items():
        RP.curve(ax, q, 'centre', k, every=(0 if k == 'cut' else 5, 10))
        RP.curve(ax, q, 'surface', k, every=(0 if k == 'cut' else 5, 10), label='_')
    ax.text(0.55, 0.42, 'middle'), ax.text(0.22, 0.42, 'surface', ha='right')
    ax.set_xlabel('Fourier number (-)'), ax.set_ylabel('(temperature - air) / (start - air)')
    ax.legend(frameon=False)
