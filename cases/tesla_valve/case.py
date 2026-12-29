"""Tesla's valve, forward and backward in one run."""
import numpy as np
import more_shapes as M
import tesla_outline as T

TITLE = "Tesla's valve: a pipe without moving parts that likes one direction"
ABOUT = '''A channel with eleven loops, patented by Nikola Tesla in 1920. One way the water runs through almost straight; the other way every loop turns part of it round
and throws it against the rest, and the channel needs about twice the pressure for the same flow. At slow flow both ways cost the same.'''
VARIANTS = ['re500', 're100']
VARIANT_TEXT = {'re500': 'Reynolds number 500, unsteady', 're100': 'Reynolds number 100, steady'}
MESH_TEXT = 'channel 300 mm long, half of its depth of 19 mm; cells 0.7 mm (4 to 5 across the narrow loops), no wall layers'
NOTES = '''The outline is read off the picture of the channel in the paper (references/tesla_outline.py). Hydraulic diameter 7.9 mm (paper: 8 mm), mean width 10.2 mm (paper: 9 mm).
The flow rate is the one of the paper's Reynolds number, so the flow in the slightly wider drawing is the same in litres per second.'''
FIGURE = 'Pressure needed to push the flow through, first the easy way, then backward (Reynolds number 500).'
RHO, NU, W, D, DH = 1000.0, 0.89e-6, 0.009, 0.019, 0.008
TIME = 10.0


def spec(variant, kind):
    re = 500 if variant == 're500' else 100
    u = re * NU / DH                                      # mean speed of the paper, over its width of 9 mm
    n = T.numbers()
    left, right = u * W / n['inlet'], u * W / n['outlet']
    s = {'ops': [['add_outline', dict(rows=T.rows(), thickness=D / 2)]], 'types': {'back': 'wall', 'front': 'symmetryPlane', 'walls': 'wall', 'islands': 'wall', 'left': 'patch', 'right': 'patch'},
         'mesh': {'maxCellSize': 0.0007}, 'cores': 8, 'threads': 8, 'limitMinutes': 45,
         'monitors': [{'kind': 'surface', 'name': 'pleft', 'patches': ['left'], 'field': 'p', 'operation': 'areaAverage'}, {'kind': 'surface', 'name': 'pright', 'patches': ['right'], 'field': 'p', 'operation': 'areaAverage'}]}
    setup = [('physics.turbulence', 'laminar'), ('physics.rho', RHO), ('physics.mu', RHO * NU), ('boundaries.left.role', 'velocityInlet'), ('boundaries.left.speed', left), ('boundaries.right.role', 'pressureOutlet')]
    turn = [('boundaries.left.role', 'pressureOutlet'), ('boundaries.right.role', 'velocityInlet'), ('boundaries.right.speed', right)]
    view = {'field': 'U', 'origin': [0.15, 0, 0.0094], 'detail': [0.03, 0.09, -0.012, 0.0105]}
    if variant == 're500':
        return dict(s, setup=setup + [('physics.time', 'transient'), ('numerics.timeScheme', 'backward'), ('run.endTime', TIME), ('run.deltaT', 1e-3), ('run.maxCo', 2), ('run.writeInterval', TIME)],
                    then=[turn + [('run.endTime', 2 * TIME)]], view=dict(view, times=[('%g' % TIME, 'the easy way, left to right'), ('%g' % (2 * TIME), 'backward, right to left')], whole=[0.0, 0.3, -0.0125, 0.0105]))
    return dict(s, setup=setup + [('numerics.residualTarget', 1e-6), ('run.iterations', 1500), ('run.writeEvery', 1500)], then=[turn + [('run.iterations', 1500)]],
                view=dict(view, whole=[0.0, 0.3, -0.0125, 0.0105]))


def post(ctx):
    a, b = ctx.mon('pleft'), ctx.mon('pright')
    u = (500 if ctx.variant == 're500' else 100) * NU / DH
    n = T.numbers()
    ql, qr = 0.5 * RHO * (u * W / n['inlet']) ** 2, 0.5 * RHO * (u * W / n['outlet']) ** 2
    t, d = a[:, 0], RHO * (a[:, 1] - b[:, 1])                    # the solver's p is pressure over density
    if ctx.variant == 're500':
        w1, w2 = (t > TIME / 2) & (t <= TIME), t > 1.5 * TIME
        mean = lambda w: np.trapz(d[w], t[w]) / (t[w][-1] - t[w][0])         # noqa: E731
        one, two = mean(w1) + ql, -mean(w2) + qr
    else:
        turned = np.where(d > 0)[0].max() + 1
        one, two = d[turned - 1] + ql, -d[-1] + qr
    k = np.unique(np.linspace(0, len(t) - 1, 400).astype(int))
    head = np.where(d > 0, d + ql, -d + qr)
    return {'values': {'diodicity': two / one}, 'more': {'pressure drop the easy way (Pa)': one, 'pressure drop backward (Pa)': two}, 'curves': {'dp': {'x': t[k], 'y': head[k]}}}


def figure(ax, res):
    import report as RP
    for (v, k), q in res.items():
        if v == 're500':
            RP.curve(ax, q, 'dp', k, every=(0 if k == 'cut' else 12, 25))
    top = max([np.percentile(q['curves']['dp']['y'], 97) for (v, k), q in res.items() if v == 're500'] or [1])
    ax.axvline(TIME, color='k', lw=1, ls=':', label='flow turned round')
    ax.set_ylim(0, 1.4 * top), ax.set_xlabel('time (s)'), ax.set_ylabel('pressure drop (Pa)')
    ax.legend(frameon=False)
