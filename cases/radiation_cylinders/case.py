"""Radiation between two concentric grey walls: cylinders with discrete ordinates, spheres with view factors."""
import math
import numpy as np
import shapes as G
import more_shapes as M

TITLE = 'Radiation between two round walls'
ABOUT = '''A gas that neither takes up nor gives off radiation stands still between a small wall at 400 K and a large one at 800 K round it. Both are grey with emissivity 0.5, so part of the radiation is thrown back and forth.
The net heat flow has a closed formula for long cylinders and for spheres (radii 0.1 and 0.5 m).'''
VARIANTS = ['cylinders', 'spheres']
VARIANT_TEXT = {'cylinders': 'long cylinders, discrete ordinates (fvDOM) with 32 directions round the axis', 'spheres': 'spheres, view factors between the wall faces'}
MESH_TEXT = 'cylinders: slab one cell thick, cells 20 mm; spheres: cells 40 mm, 20 mm at the inner sphere; no wall layers'
BOUNDARIES = 'inner wall 400 K, outer wall 800 K, both with emissivity 0.5; gas at rest'
NUMERICS = 'flow "Buoyant" with the flow switched off (gas at rest), radiation "Discrete ordinates" or "View factors", absorption 0'
NOTES = '''The gas takes no part in the radiation; the temperature in the pictures is that of the still gas, which only conducts heat.
With view factors the two walls do not balance exactly: the outer sphere gives off 1.4 % (snapped) and 3.7 % (cut) less than the inner one takes up. The likely reason (not tested): the page joins wall faces into groups of about ten for this method, and the view factors between such groups need not add up exactly. With discrete ordinates in the
cylinders both walls agree to the last digit.'''
FIGURE = 'Net heat flow into the inner wall over the exact value, while the reflections are worked out.'
R1, R2, T1, T2, E, SIGMA = 0.1, 0.5, 400.0, 800.0, 0.5, 5.670374419e-8
THICK = 0.04


def exact(variant):
    if variant == 'cylinders':
        return SIGMA * (T2**4 - T1**4) * 2 * math.pi * R1 / (1 / E + R1 / R2 * (1 / E - 1))
    return SIGMA * (T2**4 - T1**4) * 4 * math.pi * R1**2 / (1 / E + (R1 / R2)**2 * (1 / E - 1))


def spec(variant, kind):
    setup = [('physics.flow', 'buoyant'), ('physics.turbulence', 'laminar'), ('initial.T', 600.0), ('px.radiation.on', True),
             ('px.radiation.model', 'fvDOM' if variant == 'cylinders' else 'viewFactor'), ('px.radiation.still', True)]
    setup += [('px.radiation.a', 0.0), ('px.radiation.nPhi', 8), ('px.radiation.nTheta', 1)] if variant == 'cylinders' else []
    for w, t in (('inner', T1), ('outer', T2)):
        setup += [('boundaries.%s.thermal' % w, 'temperature'), ('boundaries.%s.T' % w, t), ('boundaries.%s.emissivity' % w, E)]
    n = 400 if variant == 'cylinders' else 100
    setup += [('run.iterations', n), ('run.writeEvery', n)]
    if variant == 'cylinders':
        return {'only': ['q_rad_cylinders'], 'form': 'flat', 'flatten': {'thickness': THICK}, 'ops': G.two_sides(G.annulus_slab(R1, R2, 2 * THICK)), 'types': dict(M.SIDES, inner='wall', outer='wall'), 'mesh': {'maxCellSize': 0.02},
                'cores': 2, 'threads': 2, 'limitMinutes': 15, 'setup': setup,
                'view': {'field': 'T', 'whole': [-R2, R2, -R2, R2], 'detail': [0.0, 0.2, 0.0, 0.2]}}
    return {'only': ['q_rad_spheres'], 'form': '3D', 'ops': G.shell(R1, R2), 'types': {'inner': 'wall', 'outer': 'wall'}, 'mesh': {'maxCellSize': 0.04, 'localRefinement': {'inner': {'cellSize': 0.02}}},
            'cores': 1, 'threads': 4, 'limitMinutes': 20, 'setup': setup,
            'view': {'field': 'T', 'whole': [-R2, R2, -R2, R2], 'detail': [0.0, 0.2, 0.0, 0.2]}}


def post(ctx):
    h = {w: ctx.dat('radiation_' + w, 'surfaceFieldValue.dat') for w in ('inner', 'outer')}
    over = THICK if ctx.variant == 'cylinders' else 1.0
    q = h['inner'][:, 1] / over
    name = 'q_rad_cylinders' if ctx.variant == 'cylinders' else 'q_rad_spheres'
    return {'values': {name: q[-1]}, 'more': {'net heat flow out of the outer wall': '%.2f' % (-h['outer'][-1, 1] / over), 'change over the last 50 steps (%)': '%.4f' % (100 * (q[-1] / q[-50] - 1))},
            'curves': {'q': {'x': h['inner'][:, 0], 'y': q / exact(ctx.variant)}}}


def figure(ax, res):
    import report as RP
    for (v, k), q in res.items():
        RP.curve(ax, q, 'q', k, label='%s, %s' % (v, {'cut': 'cut cells', 'snapped': 'snapped'}[k]), alpha=1.0 if v == 'cylinders' else 0.5, marker=None)
    RP.reference(ax, [0, 400], [1, 1], label='exact')
    ax.set_ylim(0.9, 1.1)
    ax.set_xlabel('step'), ax.set_ylabel('heat flow over the exact one')
    ax.legend(frameon=False)
