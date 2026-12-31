#!/usr/bin/env python3
"""Physics validation of Tessera and OpenFOAM: geometry -> mesh -> set-up -> run -> compare, all through the GUI's own requests.

    tools/physics.py run <case> [variant ...] [--kind cut|snapped] [--jobs N] [--keep]
    tools/physics.py all [--wave 1] [--jobs N]        every case that has a module
    tools/physics.py figures [case ...]               the figures again from the saved results
    tools/physics.py report                           the pages again from the saved results
    tools/physics.py serve                            the GUI server alone (for a look at a kept case)

TESSERA        a Tessera checkout (default: the folder "tessera" beside this repository)
MESHER_BUILD   the mesher build (default: <TESSERA>/build-of14)
MESHER_COMMIT  the commit of that build, for the record (default: asked from git; needed where the build is a copy without its history)
PHYSICS_RUNS   where the runs go (default: runs/ in this repository)
PHYSICS_LOCK   a file that heavy runs (more than 4 cores) lock, so that two copies of this program do not run them at the same time (default: none)

A case is cases/<case>/case.py:
    TITLE, ABOUT, NOTES (text)
    VARIANTS                  names of the set-ups (one: ['main'])
    spec(variant, kind)       -> what to do, a dict:
        ops        steps of the pre-processor
        mesh       meshDict entries (without the cut-cell switch: the runner sets it from the kind)
        types      patch types {patch: type}
        form       '3D' | 'flat' | 'round'; for the last two the slab's side plane becomes a mesh one cell thick
        flatten    {plane, thickness | angle, axis, axisPoint}
        setup      [(path, value), ...] in the order a person would set them; besides the inputs of the form:
                   ('+particles.injectors', kind) a row more in a list, ('add', item) "Additional models and settings, Add...",
                   ('press', 'film.make') a button of a section
        monitors   [{kind, name, field, ...}, ...]
        second     {'fromResult': True|False, 'setup': [...]}: afterwards another run on the same mesh with other settings, in a copy of the case
        requests   [(route, body), ...]: further requests of the GUI after the settings (a start by a formula, a list's rows)
        hand       [(file, function(text) -> text, why), ...]: written in the GUI's file editor, a gap of the GUI
        cores, limitMinutes, threads, view
        run        function(gui, folder, spec): a case that needs more than one mesh does its own meshing
        files      {name: text}: case files written in the GUI's file editor, for a stand-alone solver without a form
        programs   [(name, values), ...]: "Run a program..." in place of the Simulation tab; the last one is the solver
    post(ctx)                 -> {'values': {quantity: number}, 'curves': {name: {'x': [...], 'y': [...]}}},
                              and 'more': {text: number} for what is told without a verdict
    figure(ax, results)       draws the figure of the case from the saved results

The tolerances are those of cases.json, set before the first run."""
import argparse
import fcntl
import importlib.util
import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TESSERA = Path(os.environ.get('TESSERA', str(ROOT.parent / 'tessera'))).resolve()
BUILD = Path(os.environ.get('MESHER_BUILD') or TESSERA / 'build-of14').resolve()
os.environ['MESHER_BUILD'] = str(BUILD)
os.environ.setdefault('MESHER_OF_MODELS', str(BUILD.parent / 'work' / 'of_models'))
# several small parallel runs at once: Open MPI would tie the ranks of every run to the same first cores
os.environ['OMPI_MCA_hwloc_base_binding_policy'] = 'none'
os.environ.setdefault('OMP_PROC_BIND', 'false')
RUNS = Path(os.environ.get('PHYSICS_RUNS', str(ROOT / 'runs')))
PORT = int(os.environ.get('PHYSICS_PORT', '8821'))
HEAVY_LOCK = Path(os.environ['PHYSICS_LOCK']) if os.environ.get('PHYSICS_LOCK') else None
SKEW_LIMIT = 3.8
CORES = int(os.environ.get("PHYSICS_CORES", 14))         # all runs of this program together
MOST = int(os.environ.get('PHYSICS_MOST', CORES))       # one run never takes more than this
for sub in ('solver', 'post', 'schema', 'validation', 'summary'):
    sys.path.insert(0, str(TESSERA / 'tools' / sub))
sys.path.insert(0, str(TESSERA / 'tools' / 'solver'))
import setup  # noqa: E402,F401  (now, while Tessera's package "physics" is found before our command of that name)
sys.path.insert(0, str(ROOT / 'references'))
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

BASHRC = (BUILD / 'openfoam_bashrc').read_text().strip()
os.environ.setdefault('MESHER_OPENFOAM_VERSION', re.search(r'(\d+)', BASHRC).group(1))
PLAN = {c['id']: c for c in json.loads((ROOT / 'cases.json').read_text())['cases']}
KINDS = ('cut', 'snapped')


class StepError(Exception):
    """A step of a run that did not work; its status goes into result.json."""

    def __init__(self, status, text):
        super().__init__(text)
        self.status = status


# --------------------------------------------------------------------- the GUI --
class Gui:
    """The GUI server and its requests, as the browser sends them."""

    def __init__(self):
        self.base = 'http://127.0.0.1:%d' % PORT
        self.proc = None
        RUNS.mkdir(parents=True, exist_ok=True)
        with open(RUNS / '.server.lock', 'w') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if not self.alive():
                log = open(RUNS / 'gui.log', 'a')
                self.proc = subprocess.Popen(['bash', str(TESSERA / 'gui' / 'run_gui.sh'), '--port', str(PORT), '--work-root', str(RUNS)],
                                             stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
                end = time.time() + 60
                while not self.alive():
                    if time.time() > end or self.proc.poll() is not None:
                        raise StepError('ERROR', 'the GUI server did not start (see %s)' % (RUNS / 'gui.log'))
                    time.sleep(0.5)
        info = self.get('info')
        if Path(info['workRoot']).resolve() != RUNS.resolve() or Path(info['build']).resolve() != BUILD:
            raise StepError('ERROR', 'another GUI server is on port %d (work folder %s)' % (PORT, info['workRoot']))

    def alive(self):
        try:
            urllib.request.urlopen(self.base + '/api/info', timeout=5).read()
            return True
        except (OSError, urllib.error.URLError):
            return False

    def _send(self, req, timeout):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            text = e.read().decode(errors='replace')
            try:
                text = json.loads(text)['error']
            except (ValueError, KeyError):
                pass
            raise StepError('ERROR', 'the GUI refused %s: %s' % (req.full_url.split('/api/')[-1].split('?')[0], text))

    def get(self, route, timeout=300, **q):
        return self._send(urllib.request.Request('%s/api/%s?%s' % (self.base, route, urllib.parse.urlencode(q))), timeout)

    def post(self, route, body=None, timeout=600):
        return self._send(urllib.request.Request('%s/api/%s' % (self.base, route), json.dumps(body or {}).encode(),
                                                 {'Content-Type': 'application/json'}), timeout)

    def close(self):
        if self.proc:
            self.proc.terminate()

    # -- the steps a person takes, one by one
    def geometry(self, ops, folder, name, angle=30):
        """Pre-processor: the shape step by step, then "New case" from it."""
        with open(RUNS / '.prep.lock', 'w') as lock:            # the tab holds one surface at a time
            fcntl.flock(lock, fcntl.LOCK_EX)
            while self.get('prep/state').get('loaded'):
                self.post('prep/undo')
            for op, args in ops:
                self.post('prep/op', {'op': op, 'args': args})
            folder.mkdir(parents=True, exist_ok=True)
            out = self.post('prep/export', {'name': name, 'folder': str(folder), 'newCase': True, 'format': 'fms',
                                            'featureAngle': angle, 'replace': True})
            while self.get('prep/state').get('canUndo'):
                self.post('prep/undo')
        return Path(out['case']), {k: v for k, v in out['checks'].items() if not isinstance(v, (list, dict))}

    def settings(self, case, entries, drop=('boundaryCellSize',)):
        """Settings tab: the entries of the meshDict."""
        edits = dict({k: None for k in drop if k not in entries}, **{k: v for k, v in flat(entries)})
        p = self.post('tool/propose_change', {'case': str(case), 'edits': edits, 'reason': 'validation'})
        self.post('savesettings', {'proposal': p['proposal']})
        v = self.post('tool/validate', {'case': str(case)})
        return [f['message'] for f in (v if isinstance(v, list) else v.get('findings', [])) if f.get('level') in ('error', 'warning')]

    def mesh(self, case, threads=4, minutes=15):
        self.post('tool/run_mesh', {'case': str(case), 'threads': threads, 'timeoutMin': minutes, 'stallMin': 5, 'overwrite': True})
        while True:
            time.sleep(1)
            if (case / 'STATUS').exists() and not self.get('status', case=str(case))['running']:
                return (case / 'STATUS').read_text().strip()


    def mesh_step(self, case, new, step, values, threads=4, minutes=15):
        """Mesh tab, "Change the mesh": a step that makes a new case beside the old one."""
        self.post('mesh/step', {'case': str(case), 'step': step, 'values': values, 'name': new.name, 'folder': str(new.parent), 'threads': threads})
        end = time.time() + 60 * minutes
        while time.time() < end:
            time.sleep(1)
            if (new / 'STATUS').exists() and not self.get('status', case=str(new))['running']:
                return (new / 'STATUS').read_text().strip()
        raise StepError('BADMESH', '%s took more than %g minutes' % (step, minutes))


def flat(d, path=''):
    """Nested settings as the GUI's edits, 'a/b/c': value."""
    for k, v in d.items():
        p = path + '/' + k if path else k
        if isinstance(v, dict) and v:
            yield from flat(v, p)
        else:
            yield p, v


def merge(a, b):
    out = json.loads(json.dumps(a))
    for k, v in b.items():
        out[k] = merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def foam(case, cmd, log, minutes=10):
    with open(Path(case) / log, 'w') as f:
        return subprocess.run(['bash', '-c', '. "%s" >/dev/null 2>&1; %s' % (BASHRC, cmd)], cwd=str(case), stdout=f,
                              stderr=subprocess.STDOUT, timeout=minutes * 60).returncode


# -------------------------------------------------------------------- the mesh --
def read_status(text):
    g = lambda p: (re.findall(p, text) or [None])[0]        # noqa: E731
    num = lambda s: float(s) if s else None                 # noqa: E731
    return {'verdict': text.split()[0] if text else 'NONE', 'cells': int(g(r'cells=(\d+)') or 0) or None,
            'maxSkewness': num(g(r'maxSkew=([\d.eE+-]+)')), 'maxNonOrthogonality': num(g(r'maxNonOrtho=([\d.eE+-]+)'))}


def check(case):
    """checkMesh of a mesh the mesher did not write itself (one cell thick), with a STATUS line as the mesher's."""
    foam(case, 'checkMesh -constant', 'log.checkMesh')
    t = (case / 'log.checkMesh').read_text(errors='replace')
    g = lambda p, d='0': (re.findall(p, t) or [d])[0]       # noqa: E731
    skew = g(r'[Mm]ax skewness = ([\d.eE+-]+)')
    ok = 'Mesh OK.' in t and float(skew) <= SKEW_LIMIT
    s = '%s cells=%s maxSkew=%s maxNonOrtho=%s' % ('PASS' if ok else 'FAIL', g(r'\n\s*cells:\s+(\d+)'), skew, g(r'non-orthogonality Max: ([\d.eE+-]+)'))
    (case / 'STATUS').write_text(s + '\n')
    return s


def make_mesh(gui, folder, spec, kind, res):
    """Geometry and mesh of one run in <folder>/case; for one cell thick the slab goes to <folder>/slab first."""
    t0 = time.time()
    form = spec.get('form', '3D')
    slab, res['mesh']['surface'] = gui.geometry(spec['ops'], folder, spec.get('name', 'case') if form == '3D' else 'slab', spec.get('featureAngle', 30))
    entries = dict(spec['mesh'])
    if kind == 'cut':
        entries = merge(entries, {'cutCell': {'enabled': True}})
    entries = merge(entries, {'renameBoundary': {'newPatchNames': {k: {'type': v} for k, v in spec.get('types', {}).items()}}})
    res['mesh']['settingsWarnings'] = gui.settings(slab, entries)
    status = gui.mesh(slab, spec.get('threads', 4), spec.get('meshMinutes', 15))
    res['mesh'].update(read_status(status), status=status)
    if not (slab / 'constant/polyMesh/owner').exists():
        raise StepError('BADMESH', 'no mesh: ' + status)
    case = slab
    if form != '3D':
        res['mesh']['slab'] = read_status(status)
        case = folder / spec.get('into', 'case')
        shutil.rmtree(case, ignore_errors=True)
        f = dict(spec.get('flatten') or {})
        values = {q['path']: q['value'] for q in gui.get('mesh/form', case=str(slab), step='flatten')['fields']}     # what the form shows, then what this case gives
        values.update(kind=form, plane=f.get('plane', 'back'), **{k: v for k, v in f.items() if k in ('thickness', 'angle', 'axis', 'axisPoint')})
        status = gui.mesh_step(slab, case, 'flatten', values, spec.get('threads', 4))
        if not (case / 'constant/polyMesh/owner').exists():
            raise StepError('BADMESH', 'one cell thick: ' + status)
        res['mesh']['flatten'] = json.loads((case / 'system/meshSteps.json').read_text())
        res['mesh'].update(read_status(status), status=status)
        shutil.rmtree(slab / 'constant/polyMesh', ignore_errors=True)
    res['mesh']['seconds'] = round(time.time() - t0, 1)
    return case


# ------------------------------------------------------------- set-up and run --
def solver_set(gui, case, spec, res):
    c = {'case': str(case)}
    # 'keep' leaves out what a mesh does not have (a patch that vanished when the slab became one cell thick)
    names = {p['name']: p['type'] for p in SETUP().read_patches(case)}
    model = SETUP().load(case)
    given = [p[:-5].split('.')[1] for p, _ in spec['setup'] if p.startswith('boundaries.') and p.endswith('.role')]
    walls = [('boundaries.%s.role' % n, 'wall') for n, t in names.items() if t == 'wall' and n not in given and (model['boundaries'].get(n) or {}).get('role') != 'wall']
    for path, value in [('run.cores', spec.get('cores', 1))] + walls + list(spec['setup']):
        if path[0] == '+':
            module, name = path[1:].split('.')
            gui.post('solve/rows', dict(c, module=module, list=name, action='add', kind=value))
            continue
        if path[0] == '-':                              # (a row the page begins with, or one added before)
            module, name = path[1:].split('.')
            gui.post('solve/rows', dict(c, module=module, list=name, action='remove', row=value))
            continue
        if path == 'add':
            gui.post('solve/extra', dict(c, action='add', item=value))
            continue
        if path == 'press':
            module, name = value.split('.')
            gui.post('solve/physics', dict(c, module=module, action=name))
            continue
        q = path.split('.')
        if q[0] == 'boundaries' and (q[1] not in names or names[q[1]] in ('empty', 'wedge')):
            continue
        gui.post('solve/set', dict(c, path=path, value=value))
    for m in spec.get('monitors', []):
        before = set(SETUP().load(case)['monitors'].get('items') or {})
        gui.post('solve/monitor', dict(c, action='add', kind=m['kind']))
        mid = (set(SETUP().load(case)['monitors']['items']) - before).pop()
        for k, v in m.items():
            if k != 'kind':
                gui.post('solve/set', dict(c, path='monitors.items.%s.%s' % (mid, k), value=v))
    for q in spec.get('requests', []):                       # lists and additions of the form: the start by a formula, species, recorded views, ...
        if q[0] == 'NEWEST':                                 # (module, list, values): the values of the row added last
            rows = json.loads((case / 'system/solverSetup.json').read_text())['px'][q[1]][q[2]]
            row = max((k for k, v in rows.items() if v), key=lambda k: int(re.sub(r'\D', '', k) or 0))
            for k, v in q[3].items():
                gui.post('solve/set', dict(c, path='px.%s.%s.%s.%s' % (q[1], q[2], row, k), value=v))
            continue
        route, body = q
        gui.post(route, dict(c, **body))
    gui.post('solve/write', c)
    for name, edit, why in spec.get('hand', []):
        old = gui.get('solve/file', case=str(case), name=name)
        gui.post('solve/savefile', dict(c, name=name, text=edit(old.get('disk') or old.get('generated') or '')))
        res['setup']['byHand'].append('%s: %s' % (name, why))
    review = gui.get('solve/review', case=str(case), startup=1)
    st = gui.get('solve/state', case=str(case))
    res['setup']['warnings'] = [p['message'] for p in st.get('problems', [])]
    res['setup']['module'] = SETUP().Ctx(case, SETUP().load(case)).solver
    res['setup']['meshWarning'] = (review.get('meshWarning') or {}).get('text') if isinstance(review.get('meshWarning'), dict) else review.get('meshWarning')


def files_set(gui, case, spec, res):
    """A stand-alone solver has no form: its files are typed into the GUI's file editor."""
    for name, text in spec['files'].items():
        gui.post('solve/savefile', {'case': str(case), 'name': name, 'text': text, 'new': not (case / name).exists()})
    res['setup']['byHand'].append('the case files of %s, written in the file editor (stand-alone solvers have no form)' % spec['programs'][-1][0])
    res['setup']['module'] = spec['programs'][-1][0]


def run_programs(gui, case, spec, res):
    """Mesh tab, "Run a program...": one after the other, the last one is the solver."""
    limit, out = 60.0 * spec.get('limitMinutes', 10), {}
    logs = case.parent / 'logs'
    logs.mkdir(exist_ok=True)
    for name, values in spec['programs']:
        rows, steps, t0, why = [], StepCount(case / 'log.program'), time.time(), None
        gui.post('mesh/program_run', {'case': str(case), 'name': name, 'values': values, 'keep': False})
        while True:
            st = gui.get('mesh/program_state', case=str(case))
            if not st['running']:
                break
            mb, n = solver_memory(case)
            if n:
                rows.append((round(time.time() - t0, 1), steps(), round(mb, 1)))
            if (mb > 20000 or time.time() - t0 > limit) and not why:
                why = 'stopped at the time limit of %g minutes' % (limit / 60) if mb <= 20000 else 'stopped at 20 GB of memory'
                gui.post('mesh/program_stop', {'case': str(case)})
            time.sleep(0.2 if time.time() - t0 < 10 else 2)
        last = st['last'] or {}
        shutil.copy2(case / 'log.program', logs / ('log.' + name))
        out = {'cores': 1, 'steps': steps() or 1, 'seconds': last.get('seconds'), 'smallestTimeStep': None, 'converged': False,
               'end': why or ('FAILED: ' + str(last['error']) if last.get('error') else 'FINISHED')}
        res['solve'] = out
        if last.get('error') and not why:
            raise StepError('ERROR', '%s: %s' % (name, last['error']))
    (logs / 'memory.csv').write_text('seconds,step,MB\n' + ''.join('%s,%s,%s\n' % r for r in rows))
    res['memory'] = leak_verdict(rows)


def SETUP():
    import setup
    return setup


SOLVERS = ('foamRun', 'foamMultiRun', 'potentialFoam', 'mhdFoam', 'electrostaticFoam', 'dsmcFoam')


def solver_memory(case):
    """MB of the solver processes that work in the case folder, and how many there are."""
    total, n, want = 0, 0, str(case)
    for p in os.listdir('/proc'):
        if not p.isdigit():
            continue
        try:
            if os.readlink('/proc/%s/cwd' % p) != want or os.path.basename(os.readlink('/proc/%s/exe' % p)) not in SOLVERS:
                continue
            with open('/proc/%s/status' % p) as f:
                m = re.search(r'VmRSS:\s+(\d+)', f.read())
            if m:
                total, n = total + int(m.group(1)), n + 1
        except OSError:
            continue
    return total / 1024.0, n


class StepCount:
    """How many time steps the log shows, read on from where it was."""

    def __init__(self, log):
        self.log, self.at, self.n = log, 0, 0

    def __call__(self):
        try:
            with open(self.log, 'rb') as f:
                f.seek(self.at)
                data = f.read()
        except OSError:
            return self.n
        cut = data.rfind(b'\n') + 1
        self.at += cut
        self.n += len(re.findall(rb'(?m)^[ \t]*Time = ', data[:cut]))
        return self.n


def leak_verdict(rows):
    """The straight line through the memory over the second half of the run (RUNNER.md). rows: seconds, step, MB."""
    out = {'startMB': None, 'endMB': None, 'peakMB': None, 'slopeMBper100Steps': None, 'verdict': 'too short'}
    a = np.array([r for r in rows if r[2] > 0], float)
    if len(a) < 4:
        return out
    while len(a) > 4 and a[-1, 2] < 0.5 * np.median(a[:, 2]):           # read while the solver was closing: some of its processes were gone already
        a = a[:-1]
    steps = a[-1, 1]
    kept = a[a[:, 1] >= max(50, 0.2 * steps)]
    out.update(peakMB=round(a[:, 2].max(), 1), endMB=round(a[-1, 2], 1), steps=int(steps))
    if steps < 200 or len(kept) < 6:
        return out
    out['startMB'] = round(kept[0, 2], 1)
    half = kept[kept[:, 1] >= 0.5 * (kept[0, 1] + steps)]
    if len(half) < 4 or half[-1, 1] <= half[0, 1]:
        return out
    slope = np.polyfit(half[:, 1], half[:, 2], 1)[0] * 100
    last = half[half[:, 1] >= half[0, 1] + 0.5 * (half[-1, 1] - half[0, 1])]
    growth = (half[-1, 2] - half[0, 2]) / max(half[0, 2], 1e-9)
    grows = len(last) > 2 and last[-1, 2] > last[0, 2] + 0.5
    out['slopeMBper100Steps'] = round(float(slope), 3)
    out['growthPercent'] = round(100 * growth, 2)
    out['verdict'] = 'LEAK?' if slope > 1 and growth > 0.05 and grows else 'steady'
    return out


def second_run(gui, case, spec, res):
    """Another flow on the same mesh after the first run: a copy of the case beside it ("Copy this case"), other settings, a fresh start, from the first
    one's result if so asked. (Not by "Continue": there the saved fields keep their boundary conditions, as the GUI says when one presses it.)"""
    q = spec['second']
    gui.post('solve/copy', {'case': str(case), 'name': 'second', 'startFrom': bool(q.get('fromResult'))})
    other = case.parent / 'second'
    for path, value in q['setup']:
        gui.post('solve/set', {'case': str(other), 'path': path, 'value': value})
    gui.post('solve/write', {'case': str(other)})
    one = res['solve'], res['memory']
    try:
        solve(gui, other, {k: v for k, v in spec.items() if k not in ('then', 'second')}, res, 'memory_second.csv')
    finally:
        if res['solve'] is not one[0]:
            a, b = one[0], res['solve']
            res['solve'] = dict(b, steps=a['steps'] + b['steps'], seconds=round(a['seconds'] + b['seconds'], 1), smallestTimeStep=min([x for x in (a['smallestTimeStep'], b['smallestTimeStep']) if x] or [0]) or None,
                                first=a, second=b)
            res['memoryOfBoth'] = [one[1], res['memory']]
            res['memory'] = max(res['memoryOfBoth'], key=lambda m: (m.get('verdict') == 'LEAK?', m.get('slopeMBper100Steps') or 0))


def solve(gui, case, spec, res, memory='memory.csv'):
    import run as RUN
    if any(path.startswith('boundaries.') for phase in spec.get('then', []) for path, _ in phase):
        raise StepError('ERROR', 'a change of a boundary needs a fresh start: use "second", not "then"')
    cores, limit = spec.get('cores', 1), 60.0 * spec.get('limitMinutes', 10)
    lock = None
    if cores > 4 and HEAVY_LOCK:
        lock = open(HEAVY_LOCK, 'a')
        fcntl.flock(lock, fcntl.LOCK_EX)
    logs = case.parent / 'logs'
    logs.mkdir(exist_ok=True)
    rows, steps, why, rows0 = [], StepCount(case / RUN.LOG), None, 0
    try:
        t0 = time.time()
        gui.post('solve/run', {'case': str(case), 'fresh': True})
        asked = 0
        then = list(spec.get('then', []))
        while RUN.running(case) or (then and not why and (case / '.solver/STATUS').read_text().startswith(('CONVERGED', 'FINISHED'))):
            if not RUN.running(case):                   # the next step: settings changed, then "Continue"
                for path, value in then.pop(0):
                    gui.post('solve/set', {'case': str(case), 'path': path, 'value': value})
                gui.post('solve/run', {'case': str(case)})
                rows.clear()                            # another model: its memory is judged alone
                rows0 = steps()
                continue
            mb, n = solver_memory(case)
            if n:
                rows.append((round(time.time() - t0, 1), steps() - rows0, round(mb, 1)))
            if mb > 20000:
                why = 'stopped at 20 GB of memory'
            elif time.time() - t0 > limit:
                why = 'stopped at the time limit of %g minutes' % (limit / 60)
            if why:
                if not asked:
                    gui.post('solve/stop', {'case': str(case), 'how': 'save'})
                    asked = time.time()
                elif time.time() - asked > 90:
                    gui.post('solve/stop', {'case': str(case), 'how': 'abort'})
                    time.sleep(3)
            time.sleep(0.5 if time.time() - t0 < 60 else 2)
        seconds = time.time() - t0
    finally:
        if lock:
            lock.close()
    (logs / memory).write_text('seconds,step,MB\n' + ''.join('%s,%s,%s\n' % r for r in rows))
    text = (case / '.solver/STATUS').read_text().strip()
    p = RUN.progress(case, max_points=100000)
    dt = [x for x in p['deltaT'] if x]
    res['solve'] = {'cores': cores, 'steps': p['steps'], 'seconds': round(seconds, 1), 'smallestTimeStep': min(dt) if dt else None,
                    'converged': text.startswith('CONVERGED'), 'end': why or text,
                    'lastResiduals': {k: v[-1] for k, v in p['residuals'].items() if v}}
    res['memory'] = leak_verdict(rows)
    if text.startswith('FAILED'):
        raise StepError('ERROR', text)


class Ctx:
    """What post() can ask: the fields and planes of the Tessera runner, and the recorded histories."""

    def __new__(cls, case, spec, variant, kind):
        import runner
        import fields
        import run as RUN
        model = SETUP().load(case)
        times = fields.all_times(case)[0]
        ctx = runner.Ctx(case, model, times[-1] if times else '0')
        ctx.spec, ctx.variant, ctx.kind, ctx.times = spec, variant, kind, times
        ctx.dat = lambda func, file=None: dat(case, func, file)
        ctx.at_time = lambda t: runner.Ctx(case, model, t)
        ctx.monitor_id = lambda name: next(k for k, v in model['monitors']['items'].items() if v['name'] == name)
        ctx.mon = lambda name, file=None: dat(case, 'mon_' + ctx.monitor_id(name), file)
        ctx.progress = lambda: RUN.progress(case, max_points=1000000)
        ctx.cells = lambda: cells(case)
        ctx.field = lambda t, name: field(case, t, name)
        ctx.wall_gradient = lambda name, patch, value: wall_gradient(case, ctx.time, name, patch, value)
        ctx.particles = lambda t: particles(case, t)
        ctx.wall_heat = lambda: wall_heat(case)
        ctx.data_file = lambda name: csv(ROOT / 'references/data' / name)
        return ctx


def dat(case, func, file=None):
    """The history of a function object as an array (all restarts, later ones win)."""
    base = Path(case) / 'postProcessing'
    folder = base / func if (base / func).is_dir() else next(iter(sorted(base.glob('*/' + func))), None)
    if folder is None:
        raise StepError('ERROR', 'nothing recorded by ' + func)
    rows = {}
    for d in sorted((x for x in folder.iterdir() if x.is_dir()), key=lambda x: float(x.name)):
        f = d / file if file else next(iter(sorted(d.iterdir())))
        for line in f.read_text().split('\n'):
            if line and not line.startswith('#'):
                v = [float(x) for x in re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?', line)]
                rows[v[0]] = v
    n = min(len(v) for v in rows.values())
    return np.array([rows[t][:n] for t in sorted(rows)])


_CELLS = {}


def centroids(m):
    """The centres of the cells as OpenFOAM works them out, from pyramids over the faces. (cCentre of the mesh reader is only
    the mean of the face centres: in a cut cell that lies up to a fifth of the cell beside it. The reader must be asked for
    area_centres, else its face centres are the mean of the corners and the cell centres are up to a tenth of a cell off.)"""
    fc, fa, own, nei = np.asarray(m.fCentre, float), np.asarray(m.fArea, float), np.asarray(m.own), np.asarray(m.nei)
    n, ni = m.nCells, len(nei)
    count = np.bincount(own, minlength=n) + np.bincount(nei, minlength=n)
    mid = np.stack([(np.bincount(own, fc[:, k], n) + np.bincount(nei, fc[:ni, k], n)) / count for k in range(3)], 1)
    vol, out = np.zeros(n), np.zeros((n, 3))
    for c, f, s in ((own, slice(None), 1.0), (nei, slice(0, ni), -1.0)):
        p = s * (fa[f] * (fc[f] - mid[c])).sum(1)                    # three times the volume of the pyramid
        vol += np.bincount(c, p, n)
        q = p[:, None] * (0.75 * fc[f] + 0.25 * mid[c])
        out += np.stack([np.bincount(c, q[:, k], n) for k in range(3)], 1)
    return out / np.where(vol > 0, vol, 1.0)[:, None]


def cells(case):
    """(centres, volumes) of the cells of the mesh as it was made."""
    key = str(case)
    if key not in _CELLS:
        from layer_report import Mesh
        m = Mesh(key, area_centres=True)
        v = np.asarray(m.cVol if hasattr(m, 'cVol') else m.cVolume, float)
        _CELLS[key] = centroids(m), v
    return _CELLS[key]


def field(case, t, name):
    """The cell values of a saved field (binary or ascii), as OpenFOAM numbers the cells."""
    raw = (Path(case) / str(t) / name).read_bytes()
    n = len(cells(case)[1])
    at = raw.index(b'internalField') + 13
    m = re.match(rb'\s*(uniform|nonuniform)\s+(?:List<(scalar|vector|symmTensor)>\s*(\d+)\s*)?', raw[at:at + 200])
    if m.group(1) == b'uniform':
        v = [float(x) for x in re.findall(rb'[-+\d.eE]+', raw[at + m.end():raw.index(b';', at)])]
        return np.tile(v, (n, 1)) if len(v) > 1 else np.full(n, v[0])
    k = {b'vector': 3, b'symmTensor': 6}.get(m.group(2), 1)            # (xx xy xz yy yz zz)
    count, start = int(m.group(3)), at + m.end()
    if raw[start:start + 1] == b'{':
        return np.full(count, float(raw[start + 1:raw.index(b'}', start)]))
    start = raw.index(b'(', start) + 1
    if b'binary' in raw[:raw.index(b'}')]:
        v = np.frombuffer(raw, '<f8', count * k, start)
    else:
        v = np.array(re.sub(rb'[()]', b' ', raw[start:raw.index(b'boundaryField')].rsplit(b')', 1)[0]).split(), float)[:count * k]
    return v.reshape(-1, k) if k > 1 else v


def particles(case, t):
    """The particles at a saved time: P (places), U, d, ... as the Results tab reads them; None where none are saved."""
    import parcels
    return parcels.points(case, t, 'cloud', BASHRC) if (Path(case) / str(t) / 'lagrangian/cloud/positions').is_file() else None


def wall_gradient(case, t, name, patch, value):
    """The gradient of a field towards a patch where it has a fixed value: (face centres, face areas, (value - cell value) over
    the distance), as the solver takes it for the flux."""
    from layer_report import Mesh
    m = Mesh(str(case), area_centres=True)
    q = next(x for x in m.patches if x['name'] == patch)
    f = np.arange(q['start'], q['start'] + q['n'])
    own, area = np.asarray(m.own)[f], np.asarray(m.fMag, float)[f]
    n = np.asarray(m.fArea, float)[f] / area[:, None]
    d = ((np.asarray(m.fCentre, float)[f] - cells(case)[0][own]) * n).sum(1)
    return np.asarray(m.fCentre, float)[f], area, (value - field(case, t, name)[own]) / d


def wall_heat(case):
    """The heat through the walls as the GUI records it: {wall: array of (time, heat flow in W, heat flux in W/m2)}, positive into the fluid."""
    rows = {}
    base = Path(case) / 'postProcessing' / 'wallHeatFlux'
    if not base.is_dir():
        raise StepError('ERROR', 'no heat through the walls recorded')
    for d in sorted((x for x in base.iterdir() if x.is_dir()), key=lambda x: float(x.name)):
        for line in (d / 'wallHeatFlux.dat').read_text().split('\n'):
            p = line.split()
            if len(p) >= 6 and not line.startswith('#'):
                rows.setdefault(p[1], {})[float(p[0])] = (float(p[0]), float(p[4]), float(p[5]))
    return {w: np.array([r[t] for t in sorted(r)]) for w, r in rows.items()}


def csv(path):
    lines = [x for x in Path(path).read_text().split('\n') if x and not x.startswith('#')]
    head = [h.strip() for h in lines[0].split(',')]
    body = [[float(x) if x.strip() not in ('', 'nan') else math.nan for x in row.split(',')] for row in lines[1:]]
    return {h: np.array([r[i] for r in body]) for i, h in enumerate(head)}


def conservation(case):
    """Net mass over the open patches, as a share of what comes in: at the end of a steady run, over the second half of the time
    of one in time steps (a jet or a wake pulses, and what is stored in between is no error); liquid volume change."""
    out = {}
    schemes = Path(case) / 'system/fvSchemes'
    steady = not schemes.is_file() or 'steadyState' in schemes.read_text(errors='replace')
    base = Path(case) / 'postProcessing'
    ends = []
    for f in sorted(base.glob('flow_*')) + sorted(base.glob('*/flow_*')):
        a = dat(case, f.name)
        if steady:
            ends.append(float(np.mean(a[-min(len(a), 20):, 1])))
        else:
            w = a[a[:, 0] >= 0.5 * (a[0, 0] + a[-1, 0])]
            ends.append(float(np.trapz(w[:, 1], w[:, 0]) / (w[-1, 0] - w[0, 0])) if len(w) > 1 else float(a[-1, 1]))
    into = -sum(x for x in ends if x < 0)
    # (with one opening, or where nothing has come out yet, there is nothing to hold it against: it always gave -1)
    if into > 0 and max(ends) > 0:
        out['massError'] = float('%.3g' % (sum(ends) / into))
    if (base / 'fluidVolume').is_dir():
        a = dat(case, 'fluidVolume')
        if a[0, 1] > 0:
            out['liquidChange'] = float('%.3g' % (a[-1, 1] / a[0, 1] - 1))
    return out


def compare(plan, values, skip=(), only=None):
    """Against the references and tolerances of cases.json."""
    rows = []
    for q in plan['quantities']:
        if q['name'] in skip or (only and q['name'] not in only):
            continue
        v, ref, tol = values.get(q['name']), q['reference'], q.get('tolerance')
        row = {'name': q['name'], 'value': v, 'reference': ref, 'unit': q.get('unit', ''), 'tolerance': tol, 'errorAs': q.get('errorAs', 'relative')}
        if v is None or not isinstance(ref, (int, float)) or not math.isfinite(v):
            row.update(error=None, **({'pass': None} if v is not None and not isinstance(ref, (int, float)) else {'pass': False}))
        else:
            row['error'] = v - ref if row['errorAs'].startswith('absolute') else (v - ref) / abs(ref)
            row['pass'] = None if row['errorAs'].startswith('no ') or tol is None else bool(abs(row['error']) <= tol)
        rows.append(row)
    return rows


def space():
    s = shutil.disk_usage(RUNS)
    c = shutil.disk_usage('/mnt/c') if Path('/mnt/c').is_dir() else s
    if min(s.free, c.free) < 100e9:
        raise StepError('ERROR', 'less than 100 GB free: stopped')


def size(folder):
    return sum(f.stat().st_size for f in Path(folder).rglob('*') if f.is_file() and not f.is_symlink())


def clean(folder):
    """Meshes and fields go, the set-up, logs and histories stay."""
    import fields
    for case in [x for x in Path(folder).iterdir() if x.is_dir() and (x / 'constant').is_dir()]:
        for d in list(case.rglob('polyMesh')) + list(case.glob('processor*')) + list(case.glob('constant/meshes')) + list(case.glob('constant/fvMesh')):
            shutil.rmtree(d, ignore_errors=True)
        for d in case.iterdir():
            if d.is_dir() and re.fullmatch(r'\d+(\.\d+)?([eE][+-]?\d+)?', d.name) and float(d.name) != 0:
                shutil.rmtree(d, ignore_errors=True)
        for f in list(case.glob('0/*')) + list(case.glob('constant/triSurface/*')):
            if f.is_file() and f.stat().st_size > 2e6:
                f.unlink()
    fields._DATA.clear()


def commit_of(folder):
    r = subprocess.run(['git', '-C', str(folder), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True)
    changed = subprocess.run(['git', '-C', str(folder), 'status', '--porcelain', '-uno'], capture_output=True, text=True).stdout
    names = sorted(Path(x[3:]).name for x in changed.splitlines())
    return r.stdout.strip() + (' with changes in ' + ', '.join(names) if names else '')


def load_case(name):
    f = ROOT / 'cases' / name / 'case.py'
    s = importlib.util.spec_from_file_location('case_' + name, f)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def run_name(variant, kind):
    return kind if variant == 'main' else '%s_%s' % (variant, kind)


def judge(mod, plan, case, folder, spec, res, failed=None):
    """Values, curves and pictures of a finished run, and the verdict, into res."""
    bad = (res['mesh'].get('maxSkewness') or 0) > SKEW_LIMIT or not str(res['mesh'].get('verdict', '')).startswith('PASS')
    ctx = Ctx(case, spec, res['variant'], res['kind'])
    ctx.second = Ctx(folder / 'second', spec, res['variant'], res['kind']) if spec.get('second') and (folder / 'second/system').is_dir() else None
    try:
        got = mod.post(ctx)
    except Exception as e:                      # noqa: BLE001  (a run that broke off may have nothing to compare)
        if failed:
            raise failed
        raise StepError('ERROR', 'evaluation: %s: %s' % (type(e).__name__, e)) from e
    res['values'] = {k: (float(v) if v is not None else None) for k, v in got['values'].items()}
    res['more'] = {k: float('%.5g' % v) if np.isscalar(v) and not isinstance(v, str) else v for k, v in got.get('more', {}).items()}      # said, not judged
    res['curves'] = {k: {a: [float('%.6g' % x) for x in np.asarray(b, float)] for a, b in c.items()} for k, c in got.get('curves', {}).items()}
    plan = dict(plan, quantities=plan.get('quantitiesOf', {}).get(res['variant'], plan['quantities']))      # another reference for each variant
    res['comparison'] = compare(plan, res['values'], spec.get('skip', ()), spec.get('only'))
    try:
        import pictures
        res['pictures'] = pictures.make(ctx, folder, spec)
        if spec.get('movie'):
            res['pictures']['movie'] = pictures.movie(case, folder, spec['movie'], dict(os.environ))
    except Exception as e:                      # noqa: BLE001  (a run counts also without a picture)
        res['pictureError'] = '%s: %s' % (type(e).__name__, e)
        traceback.print_exc()
    if failed:
        raise failed
    judged = [r['pass'] for r in res['comparison'] if r['pass'] is not None]
    res['status'] = 'INFO' if spec.get('info') or not judged else 'PASS' if all(judged) else 'MISS'
    if bad:
        res['meshRemark'] = 'the mesh fails its check: ' + str(res['mesh'].get('status'))
        res['result'] = res['status']
        res['status'] = 'BADMESH'


def again(name, variant, kind):
    """Evaluate a run that was kept (--keep) once more, after a change of the case's post() or pictures."""
    folder = RUNS / name / run_name(variant, kind)
    res = json.loads((folder / 'result.json').read_text())
    if not res.get('solve', {}).get('steps') or not any((folder / 'case' / t / 'U').exists() or (folder / 'case' / t).is_dir() for t in fields_times(folder / 'case')):
        return None
    mod, plan = load_case(name), PLAN[getattr(load_case(name), 'PLAN_ID', name)]
    if (folder / 'case/postProcessing').is_dir():
        res['conservation'] = conservation(folder / 'case')
    res['status'], res['note'] = 'ERROR', ''
    try:
        judge(mod, plan, folder / 'case', folder, mod.spec(variant, kind), res)
    except StepError as e:
        res['status'], res['note'] = e.status, str(e)
    if res['solve'].get('end', '').startswith('stopped at'):
        res['note'] = res['solve']['end']
    (folder / 'result.json').write_text(json.dumps(res, indent=1))
    keep_results(name, variant, kind, folder, res)
    return res


def fields_times(case):
    import fields
    return [t for t in fields.all_times(case)[0] if float(t) > 0]


def one_run(gui, name, variant, kind, keep=False):
    """One mesh and one run; always a result.json, also after a failure."""
    mod, plan = load_case(name), PLAN[getattr(load_case(name), 'PLAN_ID', name)]
    folder = RUNS / name / run_name(variant, kind)
    shutil.rmtree(folder, ignore_errors=True)
    (folder / 'logs').mkdir(parents=True)
    res = {'case': name, 'variant': variant, 'kind': kind, 'date': time.strftime('%Y-%m-%d %H:%M'), 'tessera': commit_of(TESSERA),
           'mesherBuild': os.environ.get('MESHER_COMMIT') or commit_of(BUILD.parent), 'openfoam': os.environ['MESHER_OPENFOAM_VERSION'], 'status': 'ERROR', 'note': '',
           'mesh': {}, 'setup': {'byHand': [], 'warnings': []}, 'solve': {}, 'memory': {}, 'conservation': {}, 'comparison': [], 'curves': {}}
    t0 = time.time()
    try:
        space()
        spec = mod.spec(variant, kind)
        spec.update(cores=min(spec.get('cores', 1), MOST), threads=min(spec.get('threads', 4), MOST))
        res['form'] = spec.get('form', '3D')
        res['description'] = spec.get('description', '')
        case = spec['run'](gui, folder, spec, kind, res) if spec.get('run') else make_mesh(gui, folder, spec, kind, res)
        res['cells'] = res['mesh'].get('cells')
        (files_set if spec.get('files') else solver_set)(gui, case, spec, res)
        failed = None
        try:
            (run_programs if spec.get('programs') else solve)(gui, case, spec, res)
            if spec.get('second'):
                second_run(gui, case, spec, res)
        except StepError as e:
            failed = e
        res['peakDiskGB'] = round(size(folder) / 1e9, 3)
        res['conservation'] = conservation(case) if (case / 'postProcessing').is_dir() else {}
        judge(mod, plan, case, folder, spec, res, failed)
        if res['solve'].get('end', '').startswith('stopped at'):
            res['note'] = res['solve']['end']
    except StepError as e:
        res['status'], res['note'] = e.status, str(e)
    except Exception as e:                          # noqa: BLE001
        res['note'] = '%s: %s' % (type(e).__name__, e)
        traceback.print_exc()
    res['minutes'] = round((time.time() - t0) / 60, 2)
    (folder / 'result.json').write_text(json.dumps(res, indent=1))
    keep_results(name, variant, kind, folder, res)
    if not keep:
        clean(folder)
    return res


def keep_results(name, variant, kind, folder, res):
    """Into the repository: the result, the pictures, the set-up without the mesh."""
    import zipfile
    out = ROOT / 'cases' / name
    tag = run_name(variant, kind)
    (out / 'results').mkdir(parents=True, exist_ok=True)
    (out / 'results' / (tag + '.json')).write_text((json.dumps(res, indent=1) + '\n').replace(str(RUNS) + '/', '').replace(str(RUNS.resolve()) + '/', '').replace(str(TESSERA) + '/', ''))
    for what, f in (res.get('pictures') or {}).items():
        shutil.copy2(f, out / ('%s_%s%s' % (what, tag, Path(f).suffix)))
    case = folder / 'case'
    if not (case / 'system').is_dir():
        return
    (out / 'setup').mkdir(exist_ok=True)
    with zipfile.ZipFile(out / 'setup' / (tag + '.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(folder.rglob('*')):
            rel = f.relative_to(folder)
            parts = rel.parts
            if not f.is_file() or 'polyMesh' in parts or f.stat().st_size > 3e6 or f.name.endswith('.bak') or '.solver' in parts:
                continue
            if len(parts) > 2 and parts[1] in ('0', 'constant', 'system') and parts[0] in ('case', 'second', 'slab') and 'meshes' not in parts:
                z.write(f, str(rel))


def line(r):
    c = '; '.join('%s %.5g (%s)' % (q['name'], q['value'], 'ref' if q.get('error') is None else
                                    ('%+.2f %%' % (100 * q['error']) if q['errorAs'] == 'relative' else '%+.3g' % q['error']))
                  for q in r['comparison'] if q['value'] is not None)
    return '%-10s %s/%s cells %s skew %s | %s | mem %s %s | steps %s, %s s | %s' % (
        r['status'], r['case'], run_name(r['variant'], r['kind']), r.get('cells'), r['mesh'].get('maxSkewness'), c,
        r['memory'].get('verdict'), r['memory'].get('slopeMBper100Steps'), r['solve'].get('steps'), r['solve'].get('seconds'), r['note'][:300])


class Slots:
    """CORES tokens shared by all runners on this machine (locked files): two runners together stay within the limit too."""

    def __init__(self, n):
        self.n, self.held = n, []

    def __enter__(self):
        d = RUNS / '.cores'
        d.mkdir(parents=True, exist_ok=True)
        while True:
            with open(d / 'gate', 'w') as gate:                 # one at a time, all or nothing
                fcntl.flock(gate, fcntl.LOCK_EX)
                for i in range(CORES):
                    f = open(d / str(i), 'w')
                    try:
                        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                        self.held.append(f)
                    except OSError:
                        f.close()
                    if len(self.held) == self.n:
                        return self
                self.release()
            time.sleep(2)

    def release(self):
        for f in self.held:
            f.close()
        self.held = []

    def __exit__(self, *_):
        self.release()


def run_all(todo, jobs, keep):
    """todo: [(case, variant, kind)]; together never more than CORES cores."""
    gui = Gui()
    free, cv, bad = [CORES], threading.Condition(), []

    def work(t):
        s = load_case(t[0]).spec(t[1], t[2])
        w = min(CORES, MOST, max(s.get('cores', 1), s.get('threads', 4)))
        with cv:
            cv.wait_for(lambda: free[0] >= w)
            free[0] -= w
        try:
            with Slots(w):
                r = one_run(gui, *t, keep=keep)
            print(line(r), flush=True)
        except Exception:                           # noqa: BLE001
            traceback.print_exc()
            bad.append(t)
        finally:
            with cv:
                free[0] += w
                cv.notify_all()

    from concurrent.futures import ThreadPoolExecutor
    try:
        with ThreadPoolExecutor(jobs) as ex:
            list(ex.map(work, todo))
    finally:
        gui.close()


def available():
    return sorted(p.parent.name for p in (ROOT / 'cases').glob('*/case.py'))


def main():
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('what', choices=('run', 'again', 'clean', 'all', 'figures', 'report', 'serve'))
    ap.add_argument('names', nargs='*')
    ap.add_argument('--kind', choices=KINDS)
    ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--wave', type=int)
    ap.add_argument('--keep', action='store_true')
    a = ap.parse_args()
    if a.what == 'serve':
        g = Gui()
        print(g.base)
        if g.proc:
            g.proc.wait()
        return
    if a.what in ('figures', 'report'):
        import report
        report.main(a.what, a.names or available())
        return
    if a.what in ('run', 'again', 'clean'):
        picked = []                                     # [case, [variants]]; a case may be followed by some of its variants
        for n in a.names:
            if n in available():
                picked.append([n, []])
            elif picked and n in load_case(picked[-1][0]).VARIANTS + getattr(load_case(picked[-1][0]), 'EXTRA', []):
                picked[-1][1].append(n)
            else:
                ap.error('%s is neither a case nor a variant of the case before it (cases: %s)' % (n, ', '.join(available())))
        todo = [(n, v, k) for n, vs in picked for v in (vs or load_case(n).VARIANTS) for k in ([a.kind] if a.kind else KINDS)]
    else:
        names = [n for n in available() if a.wave is None or PLAN.get(getattr(load_case(n), 'PLAN_ID', n), {}).get('wave') == a.wave]
        todo = [(n, v, k) for n in names for v in load_case(n).VARIANTS for k in ([a.kind] if a.kind else KINDS)]
    if a.what == 'clean':
        for t in todo:
            if (RUNS / t[0] / run_name(t[1], t[2])).is_dir():
                clean(RUNS / t[0] / run_name(t[1], t[2]))
        return
    if a.what == 'again':
        for t in todo:
            r = again(*t)
            print(line(r) if r else 'no kept fields for ' + ' '.join(t), flush=True)
    else:
        run_all(todo, a.jobs, a.keep)
    import report
    report.main('figures', sorted({t[0] for t in todo}))
    report.main('report', available())


if __name__ == '__main__':
    main()
