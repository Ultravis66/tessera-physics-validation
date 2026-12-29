"""Length of a small methane flame, with and without gravity."""
import numpy as np

import more_shapes as M

TITLE = 'Height of a small gas flame'
ABOUT = '''Methane streams out of a thin tube into air and burns where the two meet. How long the flame gets follows a simple measured law: the length over the tube width grows in proportion
to the Reynolds number of the gas. Without gravity the flame is half as long again.'''
VARIANTS = ['nogravity', 'gravity']
VARIANT_TEXT = {'nogravity': 'no gravity', 'gravity': 'normal gravity, flame upwards'}
MESH_TEXT = 'wedge one cell thick; tube 2 mm wide inside, 0.3 mm wall, sticking up 5 mm; domain 30 mm in radius, 60 mm above the tube; cells 0.125 mm around the flame, 1 mm far away'
NOTES = '''With gravity: the pressure at the open sides falls with height as in still air: OpenFOAM's entrainmentPressure for p_rgh, added with "More models and settings";
with the GUI's total pressure alone, which is the same at every height, the outside air falls through the domain.'''
FIGURE = 'Mixture fraction along the axis. Where it falls to 0.055 the flame ends. Dotted: measured lengths.'
D, RE, NU, ZST = 0.002, 50.0, 1.70e-5, 0.055
U = RE * NU / D
LAW = {'nogravity': 0.192, 'gravity': 0.129}
END = 0.30


def spec(variant, kind):
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                    # noqa: E731
    r, w, b, R, L = D / 2, 0.0003, -0.005, 0.030, 0.060
    rows = [dict(kind='start', x=b, y=0, patch='fuel'), line(L, 0, 'axis'), line(L, R, 'top'), line(b, R, 'side'), line(b, r + w, 'air'), line(0, r + w, 'tube'), line(0, r, 'tube'), line(b, r, 'tube'), line(b, 0, 'fuel')]
    p = 'px.species.'
    s = lambda path, value: ('solve/set', {'path': path, 'value': value})                  # noqa: E731
    box = lambda size, x1, y1: {'type': 'box', 'cellSize': size, 'centre': [(x1 - 0.006) / 2, 0, 0.002], 'lengthX': x1 + 0.006, 'lengthY': 2 * y1, 'lengthZ': 0.02}            # noqa: E731
    grav = [(p + 'gravityOn', True), (p + 'gravity', [-9.81, 0, 0])] if variant == 'gravity' else []
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': [['add_outline', dict(rows=rows, thickness=0.004)]],
            'types': dict(M.SIDES, axis='symmetryPlane', fuel='patch', air='patch', top='patch', side='patch', tube='wall'),
            'mesh': {'maxCellSize': 0.001, 'objectRefinements': {'flame': box(0.000125, 0.028, 0.006), 'round': box(0.00025, 0.04, 0.010)}},
            'cores': 14, 'threads': 14, 'limitMinutes': 60,
            'setup': [('physics.flow', 'compressible')] + [('boundaries.%s.%s' % (n, k), v) for n in ('side', 'top') for k, v in (('role', 'totalPressureInlet'), ('direction', 'normal'))] + [('physics.flow', 'species'), ('physics.turbulence', 'laminar'), ('physics.time', 'transient'), ('initial.T', 298.0), ('initial.p', 101325.0), ('initial.U', [0.05, 0, 0])] + grav + [
                      (p + 'mix', 'air 1'), (p + 'chemistry', 'list'), (p + 'combustion', 'laminar'), ('numerics.outerCorrectors', 2),
                      ('run.endTime', END), ('run.deltaT', 2e-6), ('run.maxCo', 0.4), ('run.writeInterval', END / 3)],
            'requests': [('solve/rows', {'module': 'species', 'list': 'gases', 'action': 'add', 'kind': 'CO2'}), ('solve/rows', {'module': 'species', 'list': 'gases', 'action': 'add', 'kind': 'H2O'}),
                         ('solve/rows', {'module': 'species', 'list': 'reactions', 'action': 'add', 'kind': 'CH4'}),
                         s('boundaries.fuel.role', 'velocityInlet'), s('boundaries.fuel.speed', U), s('boundaries.fuel.T', 298.0), s('boundaries.fuel.mix', 'CH4 1'), s('boundaries.fuel.profile', 'laminar'),
                         s('boundaries.air.role', 'velocityInlet'), s('boundaries.air.speed', 0.05), s('boundaries.air.T', 298.0), s('boundaries.air.mix', 'air 1')] +
                        [s('boundaries.%s.%s' % (n, k), v) for n in ('side', 'top') for k, v in (('p0', 101325.0), ('T0', 298.0), ('mix', 'air 1'))] + [
                         ('solve/rows', {'module': 'species', 'list': 'zones', 'action': 'add', 'kind': 'zone'}),
                         ('NEWEST', 'species', 'zones', {'min': [0, -1, -1], 'max': [0.006, 0.004, 1], 'mix': 'air 1', 'T': 2000.0})] + ([('solve/extra', {'action': 'add', 'item': {'table': 'fvPatchField', 'name': 'entrainmentPressure', 'field': 'p_rgh', 'patch': n, 'values': {'p0': 'uniform 0'}}}) for n in ('side', 'top')] if grav else []),
            'view': {'field': 'T', 'origin': [0, 0, 0], 'cmap': 'inferno', 'whole': [-0.005, 0.045, 0, 0.012], 'detail': [-0.004, 0.003, 0, 0.004]}}


def fraction(c, x):
    """Mixture fraction (share of the mass that came out of the tube) on the axis, from the carbon in methane and carbon dioxide."""
    pts = np.stack([x, 0 * x + 1e-4, 0 * x], 1)
    return np.asarray(c.probe('CH4', pts), float) + 16.043 / 44.01 * np.asarray(c.probe('CO2', pts), float)


def post(ctx):
    x = np.arange(0.0005, 0.055, 0.0001)
    long = []
    for t in ctx.times[-2:]:
        z = fraction(ctx.at_time(t), x)
        i = np.where((z[:-1] >= ZST) & (z[1:] < ZST))[0][-1]
        long.append(x[i] + (ZST - z[i]) / (z[i + 1] - z[i]) * (x[i + 1] - x[i]))
    T = np.asarray(ctx.probe('T', np.stack([x, 0 * x + 1e-4, 0 * x], 1)), float)
    return {'values': {'length_over_dRe': float(long[-1] / D / RE)}, 'more': {'flame length (mm)': 1000 * long[-1], 'change of the length in the last third of the run (%)': 100 * (long[-1] / long[0] - 1), 'hottest point on the axis (K)': float(T.max())},
            'curves': {'z': {'x': 1000 * x, 'y': z}, 'T': {'x': 1000 * x, 'y': T}}}


def figure(ax, res):
    import report as RP
    for i, ((v, k), q) in enumerate(res.items()):
        RP.curve(ax, q, 'z', k, every=(8 * i, 40), label='%s, %s' % ('cut cells' if k == 'cut' else 'snapped', VARIANT_TEXT[v]), alpha=1 if v == 'nogravity' else 0.5)
    for v in VARIANTS:
        ax.axvline(1000 * LAW[v] * D * RE, color='k', lw=1, ls=':', label='measured' if v == 'gravity' else None)
    ax.axhline(ZST, color='k', lw=0.6)
    ax.set_ylim(0, 0.3), ax.set_xlim(0, 45), ax.set_xlabel('height above the tube (mm)'), ax.set_ylabel('mixture fraction on the axis (-)')
    ax.legend(frameon=False)
