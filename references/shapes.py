"""Geometry of the validation cases as a list of the pre-processor's own operations (each entry is one click in the GUI's
Pre-processor tab: gui/prep.py apply(op, args), POST /api/prep/apply). Used by cases.json and by the runner."""

def box(lo, hi, faces): return ['add_box', dict(min=lo, max=hi, faces=faces)]
def cyl(p0, p1, r, name, ends=None, n=128): return ['add_cylinder', dict(p0=p0, p1=p1, radius=r, name=name, segments=n, **({'ends': ends} if ends else {}))]
def ball(r, name, n=96, c=(0, 0, 0)): return ['add_sphere', dict(centre=list(c), radius=r, name=name, segments=n)]
def sub(a, b): return ['boolean', dict(operation='difference', a=a, b=b)]
def uni(a, b): return ['boolean', dict(operation='union', a=a, b=b)]
def turn(axis, angle, origin=(0, 0, 0)): return ['rotate', dict(axis=axis, angle=angle, origin=list(origin))]
S2 = ['sides', 'sides']

def pipe(R, L): return [cyl([0, 0, 0], [L, 0, 0], R, 'wall', ['inlet', 'outlet'])]
def tank(R, H): return [cyl([0, 0, 0], [0, 0, H], R, 'wall', ['bottom', 'top'])]
def tube_closed(R, L): return [cyl([0, 0, 0], [L, 0, 0], R, 'wall', ['endLeft', 'endRight'])]
def annulus_slab(Ri, Ro, t): return [cyl([0, 0, 0], [0, 0, t], Ro, 'outer', S2), cyl([0, 0, -t], [0, 0, 2 * t], Ri, 'inner'), sub(['outer', 'sides'], ['inner'])]
def tilted_box(L, t, angle): return [box([0, 0, 0], [L, L, t], ['wall'] * 4 + S2), turn('z', angle)]
def shell(Ri, Ro): return [ball(Ro, 'outer'), ball(Ri, 'inner')]      # one closed surface inside another: the mesher fills the space between
def slab_cylinder(lo, hi, c, r, n=128): return [box(lo, hi, ['inlet', 'outlet', 'bottom', 'top'] + S2), cyl([c[0], c[1], lo[2] - 1.], [c[0], c[1], hi[2] + 1.], r, 'cylinder', None, n), sub(['inlet', 'outlet', 'bottom', 'top', 'sides'], ['cylinder'])]
def quarter_plate(W, r, t): return [box([0, 0, 0], [W, W, t], ['left', 'right', 'bottom', 'top'] + S2), cyl([0, 0, -t], [0, 0, 2 * t], r, 'hole'), sub(['left', 'right', 'bottom', 'top', 'sides'], ['hole'])]
def mm(ops): return ops + [['scale', dict(factor=0.001)]]            # drawn in mm, then scaled to metres
def orifice(R1, L1, R2, L2): return mm([cyl([0, 0, 0], [L1, 0, 0], R1, 'wallBig', ['inlet', 'face']), cyl([L1 - R2, 0, 0], [L1 + L2, 0, 0], R2, 'hole', ['inside', 'outlet']), uni(['wallBig', 'inlet', 'face'], ['hole', 'inside', 'outlet'])])
def ramp(L0, L1, H, t, deg):
    """The lower wall rises by deg from x = 0 (compression): a box, turned back, cut along y = 0, turned again."""
    return [box([-L0, 0, 0], [L1, H, t], ['inlet', 'outlet', 'bottom', 'top'] + S2), turn('z', -deg),
            ['cut_plane', dict(axis='y', position=0.0, keep='+', cap=True, name='ramp', type='wall')], turn('z', deg)]
def expansion(L0, L1, H, h, t, deg):
    """The lower wall falls away by deg from x = 0: the solid under it is made first, then taken out of a box."""
    return [box([-3 * L0, -3 * h, -t], [3 * L1, 0, 2 * t], ['solid'] * 6), turn('z', deg),
            ['cut_plane', dict(axis='y', position=0.0, keep='-', cap=True, name='ramp', type='wall')], turn('z', -deg),
            box([-L0, -h, 0], [L1, H, t], ['inlet', 'outlet', 'bottom', 'top'] + S2), sub(['inlet', 'outlet', 'bottom', 'top', 'sides'], ['solid', 'ramp'])]
def block(lo, hi, faces): return [box(lo, hi, faces)]

# ---- slabs that become 2D or wedge meshes: the side faces need names of their own (back at z = 0, front), see wedge_try/NOTES.md
def two_sides(ops):
    """The same slab with 'back' and 'front' in place of the two 'sides'."""
    def f(v):
        if v == S2: return ['back', 'front']
        if isinstance(v, list): return sum([['back', 'front'] if x == S2 or x == 'sides' else [f(x)] for x in v], []) if S2 != v[-2:] else [f(x) for x in v[:-2]] + ['back', 'front']
        return {k: f(x) for k, x in v.items()} if isinstance(v, dict) else v
    return [[op, f(a)] for op, a in ops]
def half_pipe(R, L, t): return [box([0, 0, 0], [L, R, t], ['inlet', 'outlet', 'axis', 'wall', 'back', 'front'])]       # x is the axis, y the radius
def half_ball(R, t, name='wall'): return [cyl([0, 0, 0], [0, 0, t], R, name, ['back', 'front']), ['cut_plane', dict(axis='y', position=0.0, keep='+', cap=True, name='axis', type='patch')]]
def half_orifice(R1, L1, R2, L2, t):
    return mm([box([0, 0, 0], [L1 + L2, R1, t], ['inlet', 'outlet', 'axis', 'wallBig', 'back', 'front']), box([L1, R2, -t], [L1 + 2 * L2, 2 * R1, 2 * t], ['face', 'cutaway', 'hole', 'cutaway', 'cutaway', 'cutaway']),
               sub(['inlet', 'outlet', 'axis', 'wallBig', 'back', 'front'], ['face', 'cutaway', 'hole'])])

def build(Model, ops):
    import numpy as np
    m = Model(np.zeros((0, 3)), np.zeros((0, 3), np.int64), np.zeros(0, np.int64), [], 'new')
    for op, a in ops: m.apply(op, **a)
    return m
