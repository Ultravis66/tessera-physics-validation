"""Pictures of one run: the cells near the body (mesh) and the flow on a plane (flow), from the GUI's own field reader.

spec['view'] = {field, label, normal, u, origin, whole: [u0, u1, v0, v1], detail: [u0, u1, v0, v1], range: [lo, hi],
                time, meshTime: the saved time whose mesh is shown, log: False, ticks: how many numbers under the picture at most, dots: function(ctx) -> points to
                mark on the flow (particles)}; whatever is missing is taken from the mesh."""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.collections import LineCollection  # noqa: E402
from matplotlib.tri import Triangulation  # noqa: E402

UNITS = {'U': 'm/s', 'U:x': 'm/s', 'U:y': 'm/s', 'p': 'Pa', 'T': 'K', 'Ma': '-', 'k': 'm2/s2'}
NAMES = {'U': 'speed', 'U:x': 'velocity x', 'U:y': 'velocity y', 'p': 'pressure', 'T': 'temperature', 'Ma': 'Mach number'}
plt.rcParams.update({'font.size': 10, 'axes.titlesize': 10, 'savefig.facecolor': 'white'})


def frame(spec, data):
    n = np.asarray(spec.get('normal', [0, 0, 1]), float)
    n /= np.linalg.norm(n)
    u = np.asarray(spec.get('u', [1, 0, 0]), float)
    u -= (u @ n) * n
    u /= np.linalg.norm(u)
    b = np.array(data.grid.GetBounds()).reshape(3, 2)
    c = b.mean(1) + 0.0137 * n * (b[:, 1] - b[:, 0])
    return n, u, np.cross(n, u), np.asarray(spec.get('origin') or c, float), b


def segments(case, o, n, u, v, box, time=None):
    """(inner, wall) edges of the cells the plane cuts, inside the box; time: of the mesh saved with that time (one that changes during the run)."""
    import tempfile
    from layer_report import Mesh
    from mesh_slice import cut_polys
    with tempfile.TemporaryDirectory() as d:
        if time and (Path(case) / time / 'polyMesh/faces').exists():
            (Path(d) / 'constant').mkdir()
            (Path(d) / 'constant/polyMesh').symlink_to((Path(case) / time / 'polyMesh').resolve())
            case = d
        m = Mesh(str(case))
    s = max(box[1] - box[0], box[3] - box[2])
    c = m.fCentre
    cu, cv = c @ u, c @ v
    near = (np.abs((c - o) @ n) < s) & (cu > box[0] - s) & (cu < box[1] + s) & (cv > box[2] - s) & (cv < box[3] + s)
    wall = np.zeros(m.nFaces, bool)
    for q in m.patches:
        if q['type'] == 'wall':
            wall[q['start']:q['start'] + q['n']] = True
    ids = np.where(near)[0]
    shift = np.array([o @ u, o @ v])
    local = [box[0] - shift[0], box[1] - shift[0], box[2] - shift[1], box[3] - shift[1]]
    out = []
    for which in (False, True):
        q = cut_polys(m.P, [m.face_points(f) for f in ids if wall[f] == which], o, n, u, v, local)
        out.append([(np.add(a, shift), np.add(b, shift)) for a, b in q])
    return out


def shape(box, width=7.0, lo=2.2, hi=6.0):
    w, h = box[1] - box[0], box[3] - box[2]
    return width, min(max(width * 0.88 * h / w, lo), hi) + 0.7


def few_ticks(fig, axes):
    """No more numbers on the x axis than fit side by side: one for each 0.8 inch."""
    fig.canvas.draw()
    for a in axes:
        a.locator_params(axis='x', nbins=max(2, min(9, int(a.get_window_extent().width / fig.dpi / 0.8))))


def axis_name(w):
    """'x (m)', or '-x (m)' where the axis of the picture runs against it."""
    i = int(np.argmax(np.abs(w)))
    return ('-' if w[i] < 0 else '') + 'xyz'[i] + ' (m)'


def of_regions(ctx, folder, view):
    """The mesh and one field over all regions of a case (view['regions']): plane through 'at' for the field, 'meshAt' for the mesh."""
    import runner
    from several_parts import region_case
    cs = [runner.Ctx(region_case(ctx, r), ctx.model, ctx.time) for r in view['regions']]
    out, colour = {}, '#D55E00' if ctx.kind == 'cut' else '#0072B2'
    folder = Path(folder) / 'pictures'
    folder.mkdir(exist_ok=True)

    def plane(normal, at, u):
        n, u, v, o, _ = frame({'normal': normal, 'u': u}, cs[0].data)
        return n, u, v, o + (at - o @ n) * n
    n, u, v, o = plane(view['meshNormal'], view.get('meshAt', view['at']), view.get('meshU', [0, 1, 0]))
    box = view['detail']
    fig, a = plt.subplots(figsize=shape(box), constrained_layout=True)
    for c in cs:
        inner, wall = segments(c.case, o, n, u, v, box)
        a.add_collection(LineCollection(inner, colors='0.25', linewidths=0.5))
        a.add_collection(LineCollection(wall, colors=colour, linewidths=1.5))
    a.set_xlim(box[0], box[1]), a.set_ylim(box[2], box[3]), a.set_aspect('equal')
    a.set_xlabel(axis_name(u)), a.set_ylabel(axis_name(v))
    few_ticks(fig, [a])
    out['mesh'] = folder / 'mesh.png'
    fig.savefig(out['mesh'], dpi=130)
    plt.close(fig)
    n, u, v, o = plane(view['normal'], view['at'], view.get('u', [1, 0, 0]))
    fid, cut = view['field'], []
    for c in cs:
        P, T, cd = c.plane(o, n, cells=False)
        cut.append((Triangulation(P @ u, P @ v, T), np.asarray(c.values(cd, fid), float)))
    lo, hi = view.get('range') or (min(q[1].min() for q in cut), max(q[1].max() for q in cut))
    whole = view['whole']
    fig, a = plt.subplots(figsize=shape(whole, lo=1.9), constrained_layout=True)
    for tri, val in cut:
        pc = a.tripcolor(tri, val, shading='gouraud', cmap='viridis', vmin=lo, vmax=hi, rasterized=True)
    for y in view.get('lines', []):
        a.axhline(y, color='white', lw=0.8)
    a.set_xlim(whole[0], whole[1]), a.set_ylim(whole[2], whole[3]), a.set_aspect('equal' if not view.get('stretch') else 'auto')
    a.set_xlabel(axis_name(u)), a.set_ylabel(axis_name(v))
    fig.colorbar(pc, ax=a, orientation='horizontal', shrink=0.8, aspect=40, label='%s (%s)' % (NAMES.get(fid, fid), UNITS.get(fid, '-')))
    few_ticks(fig, [a])
    out['flow'] = folder / 'flow.png'
    fig.savefig(out['flow'], dpi=130)
    plt.close(fig)
    return {k: str(f) for k, f in out.items()}


def make(ctx, folder, spec):
    view = dict(spec.get('view') or {})
    if view.get('regions'):
        return of_regions(ctx, folder, view)
    out = {}
    sub = ctx.at_time(view['time'](ctx.times) if callable(view['time']) else view['time']) if view.get('time') else ctx
    data = sub.data
    n, u, v, o, b = frame(view, data)
    pts = np.array([[x, y, z] for x in b[0] for y in b[1] for z in b[2]])
    whole = view.get('whole') or [(pts @ u).min(), (pts @ u).max(), (pts @ v).min(), (pts @ v).max()]
    detail = view.get('detail') or whole
    ax_names = [axis_name(w) for w in (u, v)]
    colour = '#D55E00' if ctx.kind == 'cut' else '#0072B2'

    m = frame(dict(view, normal=view['meshNormal'], u=view.get('meshU', [0, 1, 0])), data) if view.get('meshNormal') else (n, u, v, o, b)      # the cells may be shown in another plane than the flow
    inner, wall = segments(ctx.case, m[3], m[0], m[1], m[2], detail, view.get('meshTime'))
    names = [axis_name(w) for w in m[1:3]]
    fig, a = plt.subplots(figsize=shape(detail), constrained_layout=True)
    a.add_collection(LineCollection(inner, colors='0.25', linewidths=0.6))
    a.add_collection(LineCollection(wall, colors=colour, linewidths=1.8))
    a.set_xlim(detail[0], detail[1]), a.set_ylim(detail[2], detail[3]), a.set_aspect('equal')
    a.set_xlabel(names[0]), a.set_ylabel(names[1])
    few_ticks(fig, [a])
    out['mesh'] = Path(folder) / 'pictures' / 'mesh.png'
    out['mesh'].parent.mkdir(exist_ok=True)
    fig.savefig(out['mesh'], dpi=130)
    plt.close(fig)

    fid = view.get('field', 'U')
    panels = [(c.at_time(c.times[-1] if q[0] == 'last' else q[0]), q[1]) for q in view['times'] for c in [ctx.second if len(q) > 2 else ctx]] if view.get('times') else [(sub, None)]         # several times one below the other, on one colour scale
    planes = []
    for c, text in panels:
        P, T, cd = c.plane(o, n, cells=False)
        planes.append((c, text, P, T, cd, np.asarray(c.values(cd, fid), float) * view.get('factor', 1.0)))
    lo, hi = view.get('range') or np.nanpercentile(np.concatenate([q[-1] for q in planes]), [0.3, 99.7])
    w, h = shape(whole, lo=1.6 if len(panels) == 1 else 0.6)
    fig, axes = plt.subplots(len(panels), 1, figsize=(w, h * len(panels) + (0.4 if len(panels) > 1 else 0)), constrained_layout=True, squeeze=False)
    for a, (c, text, P, T, cd, val) in zip(axes[:, 0], planes):
        pc = a.tripcolor(Triangulation(P @ u, P @ v, T), val, shading='gouraud', cmap=view.get('cmap', 'viridis'), vmin=lo, vmax=hi, rasterized=True)
        if view.get('contour') is not None:
            level, line = view['contour'], val
            if isinstance(level, str):                                       # the name of a phase: its surface is where it takes half of the cell
                level, line = 0.5, np.asarray(c.values(cd, level), float)
            a.tricontour(Triangulation(P @ u, P @ v, T), line, levels=[level], colors='white', linewidths=1)
        if view.get('dots'):
            d = np.asarray(view['dots'](c), float)
            a.plot(d @ u, d @ v, 'o', color='white', ms=4, mec='k', mew=0.5)
        a.set_xlim(whole[0], whole[1]), a.set_ylim(whole[2], whole[3]), a.set_aspect('equal' if not view.get('stretch') else 'auto')
        a.set_ylabel(ax_names[1])
        if text:
            a.set_title(text, loc='left')
    a.set_xlabel(ax_names[0])
    if view.get('ticks'):
        a.locator_params(axis='x', nbins=view['ticks'])
    fig.colorbar(pc, ax=axes[:, 0], orientation='horizontal' if whole[1] - whole[0] > 1.6 * (whole[3] - whole[2]) else 'vertical', shrink=0.8, aspect=40,
                 label='%s (%s)' % (view.get('label') or NAMES.get(fid, fid), view.get('unit') or UNITS.get(fid, '-')))
    if not view.get('ticks'):
        few_ticks(fig, axes[:, 0])
    out['flow'] = Path(folder) / 'pictures' / 'flow.png'
    fig.savefig(out['flow'], dpi=130)
    plt.close(fig)
    return {k: str(f) for k, f in out.items()}


def movie(case, folder, m, build_env):
    """A short animated GIF of a recorded view, drawn and stitched by Tessera's own programs (tools/post/scene_frames.py, stitch.py).
    m = {scene, fps, width, every, size, flat: True (drawn face-on without a display), results: True (from the saved fields), last: N (only the last N pictures)}"""
    import shutil
    import subprocess
    import sys
    from bench import TESSERA, BASHRC
    out = Path(folder) / 'pictures' / 'frames'
    shutil.rmtree(out, ignore_errors=True)
    post = Path(TESSERA) / 'tools/post'
    cmd = [sys.executable, '-B', str(post / 'scene_frames.py'), str(case), m['scene'], '--out', str(out), '--size', m.get('size', '900x600'), '--every', str(m.get('every', 1))]
    cmd += (['--2d'] if m.get('flat') else []) + (['--from-results', '--bashrc', str(BASHRC)] if m.get('results') else [])
    cmd += ['--title', m['title']] if m.get('title') else []
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1500, env=build_env)
    if r.returncode:
        raise RuntimeError('scene_frames: ' + (r.stderr or r.stdout)[-400:])
    for f in sorted(out.glob('frame_*'))[:-m['last']] if m.get('last') else []:        # only the last ones
        f.unlink()
    if m.get('crop'):                                              # (left, top, right, bottom) as shares of the picture; the right edge is then a plane of symmetry: the other half is its mirror image
        from PIL import Image, ImageOps
        for f in sorted(out.glob('frame_*')):
            q = Image.open(f).convert('RGB')
            q = q.crop([int(a * b) for a, b in zip(m['crop'], q.size * 2)])
            seen = np.where((np.asarray(q)[2] < 250).any(1))[0]                     # the picture ends where the white margin begins
            q = q.crop((0, 0, seen[-1] - 2, q.height))
            both = Image.new('RGB', (2 * q.width, q.height))
            both.paste(q, (0, 0)), both.paste(ImageOps.mirror(q), (q.width, 0))
            both.save(f)
    gif = out.parent / 'movie.gif'
    r = subprocess.run([sys.executable, '-B', str(post / 'stitch.py'), str(out), '--fps', str(m.get('fps', 10)), '--formats', 'gif', '--width', str(m.get('width', 600)), '--out', str(gif)],
                       capture_output=True, text=True, timeout=900, env=build_env)
    if r.returncode or not gif.is_file():
        raise RuntimeError('stitch: ' + (r.stderr or r.stdout)[-400:])
    shutil.rmtree(out, ignore_errors=True)
    if gif.stat().st_size > 5e6:
        raise RuntimeError('the GIF has %.1f MB, more than 5' % (gif.stat().st_size / 1e6))
    return str(gif)
