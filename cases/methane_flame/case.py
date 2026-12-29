"""Length of a small methane flame, with and without gravity."""
import numpy as np

import more_shapes as M
import open_air as A

TITLE = 'Height of a small gas flame'
ABOUT = '''Methane streams out of a thin tube into air and burns where the two meet. How long the flame gets follows a simple measured law: the length over the tube width grows in proportion
to the Reynolds number of the gas. Without gravity the flame is half as long again.'''
VARIANTS = ['nogravity', 'gravity', 'gravityfine']
VARIANT_TEXT = {'nogravity': 'no gravity', 'gravity': 'normal gravity, flame upwards', 'gravityfine': 'a control: normal gravity, cells in and around the flame half as big, 0.35 s, cut cells only'}
MESH_TEXT = 'wedge one cell thick; tube 2 mm wide inside, 0.3 mm wall, sticking up 5 mm; domain 30 mm in radius, 60 mm above the tube; cells 0.2 mm around the flame, 0.1 mm at the lip of the tube, 1.6 mm far away'
NOTES = '''**What fits and what does not.** The burning is in balance: the heat released settles at 0.243 W in the wedge, exactly what the methane that flows in can give. The shapes are as expected: a wide bell without gravity, a slim flame with it, where the gas rises at up to 1.6 m/s.
But in our runs the two flames are almost equally high, while the measured one is half as long again without gravity. So the flame without gravity comes out 16 % too short (within the limit of 20 %) and the one with gravity 23 % too long (a miss).

**The finer mesh does not settle it; it is listed for information, not as a pass.** With cells half as big (cut cells, gravity) the flame does not come to rest: it flickers steadily, 37 times per second, until the end. At the three saved moments it was 14.5, 14.0 and 13.2 mm high (measured: 12.9; the coarser meshes: 15.9).
That is closer, but these are single moments, all in the lower part of the beat, and not a mean. So the result depends on the cells, and we do not know whether the flicker is real or made by the calculation. A first try ended at 0.15 s with 14.0 mm; this run was stopped by its time limit at 0.31 s instead of 0.35 s.

Two more things differ from the measurement and could matter; we did not test either. The experiment took the height from the light of the flame, and soot can make that longer; we take the point where there is just enough air. And our gas burns in one step, with heat and gases spreading equally fast.

**The first runs were thrown away: my mistake in the set-up.** The open sides had the role "total pressure inlet". Without gravity that held the gas at 298 K at the opening even where hot gas left. Heat piled up there to 3500 K. The flame on cut cells also pulsed, and gave 0.024 instead of 0.192; that began before hot gas reached the opening, so the finer cells of that run may have had a part in it, as in the control above.
The sides are now "pressure outlet, let it in". The runs also became longer (0.6 s instead of 0.3 s), with cells of 0.2 mm instead of 0.125 mm. The limits are as before. On snapped cells the Courant number is 0.8 instead of 0.4, because a few small cells at the lip of the tube halved the time step.

**The mass balance of 0.66 without gravity is no error.** The heat of the flame stays in the domain there: 0.243 W warm the gas, it expands, and about 6e-7 kg/s more flow out than in, what one expects from heating air near room temperature at that rate. The flame height had settled (0.5 % change in the last third of the run), the warm region round it had not.

With gravity: ''' + A.NOTE[0].lower() + A.NOTE[1:]
FIGURE = 'Mixture fraction along the axis. Where it falls to 0.055 the flame ends. Dotted: measured lengths.'
D, RE, NU, ZST = 0.002, 50.0, 1.70e-5, 0.055
U = RE * NU / D
LAW = {'nogravity': 0.192, 'gravity': 0.129, 'gravityfine': 0.129}
END = 0.60


def spec(variant, kind):
    A.needed()
    line = lambda x, y, patch: dict(kind='line', x=x, y=y, patch=patch)                    # noqa: E731
    fine = variant == 'gravityfine'
    h, end = (0.5, 0.35) if fine else (1, END)
    r, w, b, R, L = D / 2, 0.0003, -0.005, 0.030, 0.060
    rows = [dict(kind='start', x=b, y=0, patch='fuel'), line(L, 0, 'axis'), line(L, R, 'top'), line(b, R, 'side'), line(b, r + w, 'air'), line(0, r + w, 'tube'), line(0, r, 'tube'), line(b, r, 'tube'), line(b, 0, 'fuel')]
    p = 'px.species.'
    s = lambda path, value: ('solve/set', {'path': path, 'value': value})                  # noqa: E731
    box = lambda size, x1, y1: {'type': 'box', 'cellSize': size, 'centre': [(x1 - 0.006) / 2, 0, 0.002], 'lengthX': x1 + 0.006, 'lengthY': 2 * y1, 'lengthZ': 0.02}            # noqa: E731
    grav = [(p + 'gravityOn', True), (p + 'gravity', [-9.81, 0, 0])] if variant != 'nogravity' else []
    return {'form': 'round', 'flatten': {'angle': 2.0}, 'ops': [['add_outline', dict(rows=rows, thickness=0.004)]],
            'types': dict(M.SIDES, axis='symmetryPlane', fuel='patch', air='patch', top='patch', side='patch', tube='wall'),
            'mesh': {'maxCellSize': 0.0016, 'objectRefinements': {'flame': box(0.0002 * h, 0.030, 0.008), 'round': box(0.0004 * h, 0.045, 0.012),
                                                                      'lip': {'type': 'box', 'cellSize': 0.0001, 'centre': [0, 0, 0.002], 'lengthX': 0.002, 'lengthY': 0.0032, 'lengthZ': 0.02}}},
            'cores': 14, 'threads': 14, 'limitMinutes': 75 if fine else 60,
            'setup': [('physics.flow', 'compressible')] + [('boundaries.%s.%s' % (n, k), v) for n in ('side', 'top') for k, v in (('role', 'pressureOutlet'), ('backflow', 'allow'))] + [('physics.flow', 'species'), ('physics.turbulence', 'laminar'), ('physics.time', 'transient'), ('initial.T', 298.0), ('initial.p', 101325.0), ('initial.U', [0.05, 0, 0])] + grav + [
                      (p + 'mix', 'air 1'), (p + 'chemistry', 'list'), (p + 'combustion', 'laminar'), ('numerics.outerCorrectors', 2),
                      ('run.endTime', end), ('run.deltaT', 2e-6), ('run.maxCo', 0.4 if kind == 'cut' else 0.8), ('run.writeInterval', end / 3)],
            'requests': [('solve/rows', {'module': 'species', 'list': 'gases', 'action': 'add', 'kind': 'CO2'}), ('solve/rows', {'module': 'species', 'list': 'gases', 'action': 'add', 'kind': 'H2O'}),
                         ('solve/rows', {'module': 'species', 'list': 'reactions', 'action': 'add', 'kind': 'CH4'}),
                         s('boundaries.fuel.role', 'velocityInlet'), s('boundaries.fuel.speed', U), s('boundaries.fuel.T', 298.0), s('boundaries.fuel.mix', 'CH4 1'), s('boundaries.fuel.profile', 'laminar'),
                         s('boundaries.air.role', 'velocityInlet'), s('boundaries.air.speed', 0.05), s('boundaries.air.T', 298.0), s('boundaries.air.mix', 'air 1')] +
                        [s('boundaries.%s.%s' % (n, k), v) for n in ('side', 'top') for k, v in (('p', 101325.0), ('T', 298.0), ('mix', 'air 1'))] + [
                         ('solve/rows', {'module': 'species', 'list': 'zones', 'action': 'add', 'kind': 'zone'}),
                         ('NEWEST', 'species', 'zones', {'min': [0, -1, -1], 'max': [0.006, 0.004, 1], 'mix': 'air 1', 'T': 2000.0})],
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
        RP.curve(ax, q, 'z', k, every=(8 * i, 40), label='%s, %s' % ('cut cells' if k == 'cut' else 'snapped', {'nogravity': 'no gravity', 'gravity': 'gravity', 'gravityfine': 'gravity, finer mesh'}[v]), alpha=1 if v == 'nogravity' else 0.5 if v == 'gravity' else 0.25)
    for v in VARIANTS[:2]:
        ax.axvline(1000 * LAW[v] * D * RE, color='k', lw=1, ls=':', label='measured' if v == 'gravity' else None)
    ax.axhline(ZST, color='k', lw=0.6)
    ax.set_ylim(0, 0.3), ax.set_xlim(0, 45), ax.set_xlabel('height above the tube (mm)'), ax.set_ylabel('mixture fraction on the axis (-)')
    ax.legend(frameon=False)
