"""A small glass ball sinking in water at rest."""
import numpy as np
import shapes as G

TITLE = 'Small glass ball sinking in water'
ABOUT = '''One glass ball of 0.1 mm falls through a vessel of resting water. After a few milliseconds its weight, less the buoyancy, is balanced by the drag, and it sinks at a
constant speed: 7.21 mm/s with the drag law written into OpenFOAM ("sphereDrag"), 7.29 mm/s with the usual law of Schiller and Naumann.'''
VARIANTS = ['main']
MESH_TEXT = '3D vessel of 20 mm, 50 mm high, cells 2 mm, no layers'
BOUNDARIES = 'all walls'
FIGURE = 'Speed of the ball over time; black: the balance of forces with the law of OpenFOAM.'
NOTES = '''The pictures show the water at rest and the place of the ball every 0.1 s (from the top down). The ball does not act on the water here.'''
R, H, D, RP, RF, MU = 0.01, 0.05, 1e-4, 2500.0, 998.2, 1.002e-3


def spec(variant, kind):
    i = 'px.particles.injectors.r1.'
    return {'form': '3D', 'ops': G.tank(R, H), 'types': {'wall': 'wall', 'bottom': 'wall', 'top': 'wall'}, 'mesh': {'maxCellSize': 0.002}, 'cores': 1, 'threads': 2, 'limitMinutes': 15,
            'setup': [('physics.time', 'transient'), ('physics.turbulence', 'laminar'), ('physics.rho', RF), ('physics.mu', MU), ('px.particles.on', True), ('px.particles.kind', 'solid'), ('px.particles.rho', RP),
                      ('px.particles.drag', 'sphereDrag'), ('px.particles.gravity', [0, 0, -9.81]), ('px.particles.coupled', False), ('+particles.injectors', 'points'),
                      (i + 'points', '0.0007 0.0004 0.045'), (i + 'd', D), (i + 'U0', [0, 0, 0]),
                      ('initial.U', [0, 0, 0]), ('run.endTime', 3.0), ('run.deltaT', 1e-3), ('run.adjustTimeStep', False), ('run.writeInterval', 0.1)],
            'view': {'field': 'U', 'label': 'speed of the water', 'normal': [0, -1, 0], 'whole': [-R, R, 0, H], 'detail': [0.002, 0.0102, 0, 0.008], 'range': [0, 0.01], 'ticks': 4, 'dots': way}}


def way(ctx):
    """Where the ball is at the saved times, for the picture."""
    return [ctx.particles(x)['P'][0] for x in ctx.times if float(x) > 0]


def post(ctx):
    t, w, z = [], [], []
    for x in ctx.times:
        u = ctx.particles(x) if float(x) > 0 else None
        if u is not None and len(u['P']):
            t.append(float(x)), w.append(-u['U'][0, 2]), z.append(u['P'][0, 2])
    t, w, z = np.array(t), np.array(w), np.array(z)
    v = w[t > 1.0].mean()
    return {'values': {'u_terminal': v, 'u_terminal_SN': v}, 'more': {'the way over the time from 1 s to 3 s (m/s)': (z[t >= 0.9999][0] - z[-1]) / (t[-1] - t[t >= 0.9999][0])}, 'curves': {'w': {'x': t, 'y': w * 1000}}}


def figure(ax, res):
    import report as R_
    from scipy.integrate import solve_ivp
    m = np.pi / 6 * D ** 3 * RP

    def f(t, y):
        re_ = RF * abs(y[0]) * D / MU
        return [9.81 * (1 - RF / RP) - 3 * np.pi * MU * D * y[0] * (1 + re_ ** (2 / 3) / 6) / m]
    s = solve_ivp(f, (0, 3), [0.0], max_step=0.01, rtol=1e-8)
    R_.reference(ax, s.t, s.y[0] * 1000, label='balance of forces')
    ax.axhline(7.2906, color='0.6', lw=1, ls=':', label='Schiller-Naumann')
    for (v, k), q in res.items():
        R_.curve(ax, q, 'w', k, ls='none', every=(0 if k == 'cut' else 1, 2))
    ax.set_xlabel('time (s)'), ax.set_ylabel('speed downwards (mm/s)'), ax.set_ylim(0, 8)
    ax.legend(frameon=False, loc='lower right')
