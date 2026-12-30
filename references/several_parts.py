"""Cases of several parts (fluids and solids) from one CAD file, through the GUI: open the file, name faces by a click, find the
parts, mesh them all, join them. And the fields of one region of the joined case."""
import base64
import fcntl
import json
import os
import shutil
import tempfile
import time
from pathlib import Path

import numpy as np


def _array(text, kind):
    return np.frombuffer(base64.b64decode(text), kind).reshape(-1, 3)


def _away(p, A, B, C):
    """How far the point p is from each triangle: from its plane where p lies over it, else from its nearest corner."""
    n = np.cross(B - A, C - A)
    n /= np.maximum(np.linalg.norm(n, axis=1), 1e-300)[:, None]
    high = ((p - A) * n).sum(1)
    q = p - high[:, None] * n
    over = np.all([(np.cross(Y - X, q - X) * n).sum(1) >= -1e-15 for X, Y in ((A, B), (B, C), (C, A))], axis=0)
    return np.where(over, np.abs(high), np.min([np.linalg.norm(p - X, axis=1) for X in (A, B, C)], axis=0))


def click(gui, point, name, kind='patch', angle=30):
    """Right-click on the face at this point, "Split off the face under the cursor and name it"."""
    best = None
    for p in gui.get('prep/geometry')['patches']:
        P, T = _array(p['positions'], np.float32), _array(p['triangles'], np.uint32)
        d = _away(np.asarray(point, float), *(P[T[:, i]].astype(float) for i in range(3)))
        if best is None or d.min() < best[0]:
            best = d.min(), p['name'], int(d.argmin())
    gui.post('prep/op', {'op': 'assign_region', 'args': {'patch': best[1], 'triangle': best[2], 'name': name, 'type': kind, 'angle': angle}})


def _verdict(status):
    return status.split(' ')[0]


def parts_from_cad(gui, folder, spec, kind, res):
    """spec: cad (the file, in mm), clicks [(point in m, name)], parts {name: (a patch only it has, 'fluid' or 'solid')}, mesh, setup."""
    import bench as B
    t0 = time.time()
    with open(B.RUNS / '.prep.lock', 'w') as lock:              # the tab holds one surface at a time
        fcntl.flock(lock, fcntl.LOCK_EX)
        gui.post('prep/open', {'path': str(spec['cad'])})
        gui.post('prep/op', {'op': 'scale', 'args': {'factor': 0.001}})
        for point, name in spec['clicks']:
            click(gui, point, name)
        out = gui.post('prep/export', {'name': 'project', 'folder': str(folder), 'newCase': True, 'format': 'fms', 'featureAngle': 30, 'replace': True})
    project = Path(out['case'])
    res['mesh']['surface'] = {k: v for k, v in out['checks'].items() if not isinstance(v, (list, dict))}
    entries = dict(spec['mesh'])
    if kind == 'cut':
        entries['cutCell'] = {'enabled': True}
    res['mesh']['settingsWarnings'] = gui.settings(project, entries)
    c = {'case': str(project)}
    found = gui.post('solve/parts', dict(c, action='find'))
    parts = []
    for name, (patch, what) in spec['parts'].items():           # the names are the ones a person types into the lines the GUI fills in
        mine = [q for q in found['parts'].values() if patch in q['patches']]
        if len(mine) != 1:
            raise B.StepError('ERROR', '%d parts found with the patch %s: %s' % (len(mine), patch, json.dumps(found['parts'])))
        parts.append({'name': name, 'kind': what, 'patches': mine[0]['patches']})
    if len(parts) != len(found['parts']):
        raise B.StepError('ERROR', '%d parts were found, %d expected' % (len(found['parts']), len(parts)))
    gui.post('solve/parts', dict(c, action='define', parts=parts))
    st = gui.post('solve/parts', dict(c, action='meshAll', threads=spec.get('threads', 4)))
    while st.get('meshing') or not all(p['hasMesh'] for p in st['parts']):
        time.sleep(1)
        st = gui.post('solve/parts', dict(c, action='status'))
        if not st.get('meshing') and not all(p['hasMesh'] for p in st['parts']):
            raise B.StepError('BADMESH', 'not every part was meshed: ' + '; '.join('%s: %s' % (p['part'], p['status'] or p['state']) for p in st['parts']))
    of = {p['part']: B.read_status(p['status']) for p in st['parts']}
    r = gui.post('solve/parts', dict(c, action='assemble'))
    bad = [n for n, q in of.items() if not str(q['verdict']).startswith('PASS')]
    res['mesh'].update(verdict='PASS' if r['meshOK'] and not bad else 'FAIL %s' % ', '.join(bad or ['joined']), cells=sum(q['cells'] for q in of.values()),
                       maxSkewness=max(q['maxSkewness'] or 0 for q in of.values()), maxNonOrthogonality=max(q.get('maxNonOrthogonality') or 0 for q in of.values()),
                       cellsOfParts={n: q['cells'] for n, q in of.items()}, status='; '.join('%s %s' % (p['part'], p['status']) for p in st['parts']), seconds=round(time.time() - t0, 1))
    case = Path(folder) / 'case'
    shutil.move(r['case'], case)
    return case


def twin(case, name):
    """One region of a joined case, looked at as a case of its own (links)."""
    case = Path(case)
    d = Path(tempfile.mkdtemp(prefix='region_'))
    mesh = case / 'constant' / name / 'polyMesh'
    (d / 'constant').mkdir()
    os.symlink(mesh if mesh.exists() else case / 'constant' / 'polyMesh', d / 'constant' / 'polyMesh')
    for t in case.iterdir():
        if t.is_dir() and t.name.replace('.', '', 1).isdigit():
            (d / t.name).mkdir()
            src = t / name if (t / name).is_dir() else t
            for f in src.iterdir():
                if f.is_file():
                    os.symlink(f, d / t.name / f.name)
    return d


_TWINS = {}


def region_case(ctx, name):
    key = str(ctx.case), name
    if key not in _TWINS:
        _TWINS[key] = twin(ctx.case, name)
    return _TWINS[key]


def region(ctx, name):
    """(centres, volumes, field) of a region at the last time; field('T') gives its cell values."""
    import bench as B
    d = region_case(ctx, name)
    x, v = B.cells(d)
    return x, v, lambda f: B.field(d, ctx.time, f)


def fit(columns, values, where):
    """Least squares through the cells, read off at `where` (the wall, where no cell centre lies)."""
    a = np.linalg.lstsq(np.stack(columns(None), 1), values, rcond=None)[0]
    return [float(np.dot(a, np.array(columns(w), float))) for w in where]
