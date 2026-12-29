"""Tesla's valve, forward and backward."""
import numpy as np
import more_shapes as M
import tesla_outline as T

TITLE = "Tesla's valve: a pipe without moving parts that likes one direction"
ABOUT = '''A channel with eleven loops, patented by Nikola Tesla in 1920. One way the water runs through almost straight; the other way every loop turns part of it round
and throws it against the rest, and the channel needs about twice the pressure for the same flow. At slow flow both ways cost the same.'''
VARIANTS = ['re500', 're500narrow', 're500fine', 're100']
VARIANT_TEXT = {'re500': 'Reynolds number 500, unsteady', 're500narrow': 'Reynolds number 500, every wall moved 0.36 mm into the channel (mean width 9 mm as in the paper), 4 s per direction, snapped only', 're500fine': 'Reynolds number 500, finer mesh, 4 s per direction, snapped only', 're100': 'Reynolds number 100, steady'}
MESH_TEXT = 'channel 300 mm long, half of its depth of 19 mm; cells 0.7 mm (4 to 5 across the narrow loops), 0.5 mm in the finer mesh, no wall layers'
NOTES = '''**This case is no proof either way, neither its misses nor its pass.** The outline was traced from a small picture in the paper, and the result depends strongly on it.

The traced channel has a hydraulic diameter of 7.9 mm (paper: 8 mm) but a mean width of 10.2 mm (paper: 9 mm). Both cannot be right at once, so the tracing is off by some tenths of a millimetre.
The flow rate is the one of the paper's Reynolds number, in litres per second.

The published result is the first one (re500). Two side runs, both snapped, looked for the reason of the miss:

- Finer mesh (re500fine): 4.14 instead of 3.61, further from the paper and level with the cut cells (4.12). So the cells do not explain the miss; this drawing gives about 4.1, and the first snapped mesh was too coarse for it.
- Every wall moved 0.36 mm into the channel, which makes the mean width 9 mm (re500narrow): 2.48 on the coarser mesh, still a miss. A third of a millimetre changes the result by a third. The hydraulic diameter is then 7.0 mm, so this is not the paper's channel either.

The shape is therefore the most likely reason, but this is not proven. A test would need the drawing of the channel itself.

The backward run on cut cells was stopped by the time limit at 7.1 of 10 s; its pressure had been steady since about 2 s.'''
FIGURE = 'Pressure needed to push the flow through, the easy way and backward (Reynolds number 500), each started from rest.'
RHO, NU, W, D, DH = 1000.0, 0.89e-6, 0.009, 0.019, 0.008
TIME = {'re500': 10.0, 're500fine': 4.0, 're500narrow': 4.0}             # the pressure is steady from 2 s on (seen in the first runs)

SHIFT = {'re500narrow': 0.3644e-3}                        # makes the mean width 9 mm, as the paper says; the hydraulic diameter is then 7.0 mm (paper: 8 mm)


def spec(variant, kind):
    re = 500 if variant in TIME else 100
    u = re * NU / DH                                      # mean speed of the paper, over its width of 9 mm
    n = T.numbers(shift=SHIFT.get(variant, 0))
    left, right = u * W / n['inlet'], u * W / n['outlet']
    s = {'ops': [['add_outline', dict(rows=T.rows(SHIFT.get(variant, 0)), thickness=D / 2)]], 'types': {'back': 'wall', 'front': 'symmetryPlane', 'walls': 'wall', 'islands': 'wall', 'left': 'patch', 'right': 'patch'},
         'mesh': {'maxCellSize': 0.0005 if variant == 're500fine' else 0.0007}, 'cores': 14, 'threads': 14, 'limitMinutes': 75,
         'monitors': [{'kind': 'surface', 'name': 'pleft', 'patches': ['left'], 'field': 'p', 'operation': 'areaAverage'}, {'kind': 'surface', 'name': 'pright', 'patches': ['right'], 'field': 'p', 'operation': 'areaAverage'}]}
    setup = [('physics.turbulence', 'laminar'), ('physics.rho', RHO), ('physics.mu', RHO * NU), ('boundaries.left.role', 'velocityInlet'), ('boundaries.left.speed', left), ('boundaries.right.role', 'pressureOutlet')]
    turn = [('boundaries.left.role', 'pressureOutlet'), ('boundaries.right.role', 'velocityInlet'), ('boundaries.right.speed', right)]
    view = {'field': 'U', 'origin': [0.15, 0, 0.0094], 'detail': [0.03, 0.09, -0.012, 0.0105]}
    if variant in TIME:
        end = TIME[variant]
        return dict(s, setup=setup + [('physics.time', 'transient'), ('numerics.timeScheme', 'backward'), ('run.endTime', end), ('run.deltaT', 1e-3), ('run.maxCo', 2), ('run.writeInterval', end)],
                    second={'setup': turn}, view=dict(view, times=[('last', 'the easy way, left to right'), ('last', 'backward, right to left', 'second')], whole=[0.0, 0.3, -0.0125, 0.0105]))
    return dict(s, setup=setup + [('numerics.residualTarget', 1e-6), ('run.iterations', 1500), ('run.writeEvery', 1500)], second={'setup': turn},
                view=dict(view, whole=[0.0, 0.3, -0.0125, 0.0105]))


def drop(ctx, speed, first):
    """(time, pressure drop in Pa): the total pressure at the inlet over the pressure at the outlet. The solver's p is pressure over density."""
    a, b = ctx.mon('pleft'), ctx.mon('pright')
    return a[:, 0], first * RHO * (a[:, 1] - b[:, 1]) + 0.5 * RHO * speed ** 2


def post(ctx):
    u, n = (500 if ctx.variant in TIME else 100) * NU / DH, T.numbers(shift=SHIFT.get(ctx.variant, 0))
    out, curves = [], {}
    for name, c, end, sign in (('easy', ctx, 'inlet', 1), ('back', ctx.second, 'outlet', -1)):
        t, d = drop(c, u * W / n[end], sign)
        flow = np.abs(c.dat('flow_left')[-1, 1]) / (u * W * D / 2)
        if abs(flow - 1) > 0.01 or np.sign(c.dat('flow_left')[-1, 1]) != -sign:
            raise ValueError('the flow %s is not the one asked for' % name)
        w = t > TIME[ctx.variant] / 2 if ctx.variant in TIME else t >= t[-1]
        out.append(np.trapz(d[w], t[w]) / (t[w][-1] - t[w][0]) if w.sum() > 1 else d[-1])
        k = np.unique(np.linspace(0, len(t) - 1, 300).astype(int))
        curves[name] = {'x': t[k], 'y': d[k]}
    return {'values': {'diodicity': out[1] / out[0]}, 'more': {'pressure drop the easy way (Pa)': out[0], 'pressure drop backward (Pa)': out[1]}, 'curves': curves}


def figure(ax, res):
    import report as RP
    top = 0
    for (v, k), q in res.items():
        if v == 're500':
            for name, text, a in (('back', 'backward', 1), ('easy', 'the easy way', 0.45)):
                RP.curve(ax, q, name, k, every=(0 if k == 'cut' else 12, 25), label='%s, %s' % ('cut cells' if k == 'cut' else 'snapped', text), alpha=a)
                top = max(top, np.percentile(q['curves'][name]['y'], 97))
    ax.set_ylim(0, 1.5 * top or 1), ax.set_xlabel('time (s)'), ax.set_ylabel('pressure drop (Pa)')
    ax.legend(frameon=False, ncol=2)
