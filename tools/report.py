"""Figures and pages from the saved results: cases/<case>/results/*.json -> figure.png, README.md, the main README, MEMORY.md."""
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

import bench as PH  # noqa: E402

ROOT = PH.ROOT
STYLE = {'cut': dict(color='#D55E00', ls='--', marker='s', mfc='none', label='cut cells'),
         'snapped': dict(color='#0072B2', ls='-', marker='o', mfc='none', label='snapped')}
SIGN = {'PASS': 'pass', 'PARTIAL': 'partial pass', 'MISS': '**miss**', 'BADMESH': '**bad mesh**', 'ERROR': '**failed**', 'INFO': 'info', None: '-'}


def label(mod, v):
    """The name of a variant on the pages (a case may give its own in NAMES; empty: the case itself)."""
    return getattr(mod, 'NAMES', {}).get(v, '' if v == 'main' else v)


def study(mod, v, r):
    """Is this a step of a mesh study (STUDY) outside its tolerance? It is told as "too coarse", the finer mesh is the result."""
    return v in getattr(mod, 'STUDY', []) and r['status'] == 'MISS'


def judged(r):
    """The compared numbers that have a tolerance."""
    return [x for x in r['comparison'] if x.get('error') is not None and x['pass'] is not None]


CHANGED = [        # what was changed after a first result was seen: case, change, first result
    ('abl_empty_fetch', "OpenFOAM's cap on the turbulent viscosity raised", 'missed'),
    ('annulus_convection', 'smaller pseudo time step', 'cut cells: stopped with an error'),
    ('bubble_column_holdup', 'the seconds that count: 1.5 to 4 s, not 4 to 8 s', 'snapped missed'),
    ('bubble_minnaert', 'finer cells', 'missed'),
    ('capillary_rise', 'start at rest; rest height from the turning points, not from the mean of the last quarter', 'set up wrongly; then missed, as now'),
    ('couette_annulus', 'smaller time step and a scheme of second order in time; error over all cells, not along eight lines', 'sliding mesh: torque 7 to 8 % too high'),
    ('cylinder_channel_re100', 'run of 7 s, not 3.6 s', 'lift 10 % too low'),
    ('cylinder_channel_re20', 'cut mesh made again after a tool of Tessera was mended', 'inside, lift narrowly'),
    ('dam_break_wall', 'air that can be compressed, a turbulence model, a longer run', 'missed'),
    ('droplet_pressure', 'start with cut cells filled by their share (newer Tessera)', 'missed, as now'),
    ('finned_cold_plate', 'thicker paste, so that its step of temperature can be read', 'step of the paste missed'),
    ('finned_heat_sink', 'pressure at the open sides; heat of the whole fin, not of its flat sides only', 'missed'),
    ('floating_sphere', 'a plane of the grid at the water line; 1.5 s, not 2 s', 'thrown away: wrong water level'),
    ('helium_plume', 'the whole slot, 70 mm wide, with its own reference, not a thin slice of a 20 mm slot; a mesh that follows the plume', 'missed, as now'),
    ('hydrofoil_waves', 'mean over one whole swing of the tank; 10 s, not 12 s', 'inside'),
    ('lame_cylinder', 'finer cells', 'cut cells missed'),
    ('liquid_lens', 'start with cut cells filled by their share (newer Tessera)', 'missed, as now'),
    ('mach_disk_jet', 'a wall beside the nozzle, still air let in at its total pressure', 'broke off'),
    ('methane_flame', 'open sides that let hot gas leave; longer runs, larger cells', 'thrown away: set up wrongly'),
    ('oscillating_cylinder', 'cut mesh made again after a tool of Tessera was mended', 'cut cells: broke off'),
    ('packed_bed_dp', 'beads held fixed', 'missed'),
    ('parshall_flume', 'finer cells at the water line of the inlet', 'missed at 1.0 m3/s, as now'),
    ('pipe_oldroyd', 'stress at the open ends', 'missed'),
    ('pipe_power_law', 'lower cap on the viscosity; marched in time, not steady', 'broke off'),
    ('pipe_scalar_age', 'diffusion of the age switched on', 'cut cells missed'),
    ('potential_cylinder', 'finer cells', 'missed'),
    ('prandtl_meyer', 'Mach number read across the even flow, not 20 mm above the wall', 'missed'),
    ('rising_bubble', 'softer setting for the surface, finer mesh there; the way the shape is measured', 'missed'),
    ('shocked_helium_bubble', 'gas ahead of the shock at rest; the rearmost point of the bubble followed, not the one on the axis', 'thrown away: set up wrongly; then one speed of six missed, as now'),
    ('sphere_bow_shock', 'Mach 3: finer cells, smaller time step', 'cut cells missed'),
    ('spring_cylinder', "relaxation of the body's motion as the GUI sets it now", 'inside'),
    ('t3a_plate', 'finer cells at the front edge of the plate; one tolerance made stricter', 'k-kL-omega on cut cells missed, as now'),
    ('taylor_green_2d', '3 passes per time step, not 1', 'cut cells missed'),
    ('viscous_heating', 'finer cells; less relaxation of the energy', 'missed'),
    ('wall_boiling', 'temperatures and pressure kept inside the table of the refrigerant', 'cut cells: broke off'),
    ('wave_channel', 'start level right with cut cells (fault of Tessera mended)', 'inside'),
    ('wedge_mach5', 'stop only when the shock stands still', 'three of four runs missed'),
    ('womersley_pipe', 'longer pipe', 'cut cells missed'),
]


def results(name):
    """{(variant, kind): result}, in the order of the case's variants. A run outside a tolerance counts as a partial pass where the
    case says so (PARTIAL: variants whose page explains the numbers that are off) and at least half of its numbers are inside."""
    mod = PH.load_case(name)
    out = {}
    for v in mod.VARIANTS + getattr(mod, 'EXTRA', []):
        for k in ('snapped', 'cut'):
            f = ROOT / 'cases' / name / 'results' / (PH.run_name(v, k) + '.json')
            if f.is_file():
                out[(v, k)] = r = json.loads(f.read_text())
                if r['status'] == 'ERROR':          # a run that broke off has nothing to compare
                    r['comparison'], r['curves'] = [], {}
                if r['status'] == 'MISS' and v in getattr(mod, 'PARTIAL', []) and 2 * sum(bool(x['pass']) for x in judged(r)) >= len(judged(r)) > 1:
                    r['status'] = 'PARTIAL'
    return out


def reference(ax, x, y, points=False, label='reference'):
    """The reference: a thin black line, or open black markers for measured or tabulated points."""
    if points:
        ax.plot(x, y, 'k', ls='none', marker='D', mfc='none', ms=5, label=label, zorder=5)
    else:
        ax.plot(x, y, 'k-', lw=1.2, label=label, zorder=1)


def curve(ax, r, name, kind, every=None, label=None, **kw):
    c = r['curves'].get(name)
    if not c:
        return
    s = dict(STYLE[kind], lw=1.6, ms=5, markevery=every or max(1, len(c['x']) // 14))
    s.update(kw)
    if label:
        s['label'] = label
    ax.plot(c['x'], c['y'], **s)


def figure(name):
    mod, res = PH.load_case(name), results(name)
    res = {k: r for k, r in res.items() if r['curves']}
    if not res or not hasattr(mod, 'figure'):
        return
    n = getattr(mod, 'PANELS', 1)
    fig, ax = plt.subplots(1, n, figsize=(7 if n == 1 else 7.4, 4.2 if n == 1 else 3.9), constrained_layout=True)
    mod.figure(ax, res)
    for a in (ax if n > 1 else [ax]):
        a.grid(color='#e4e3dc', lw=0.6)
        a.spines[['top', 'right']].set_visible(False)
    fig.savefig(ROOT / 'cases' / name / 'figure.png', dpi=130)
    plt.close(fig)


def num(x, digits=4):
    return '-' if x is None else '%.*g' % (digits, x)


def err(q):
    if q.get('error') is None:
        return '-'
    return '%+.2f %%' % (100 * q['error']) if q['errorAs'] == 'relative' else '%+.2g %s' % (q['error'], '' if q['unit'] in ('-', '') else q['unit'])


def tol(q):
    if q.get('tolerance') is None:
        return '-'
    return '%g %%' % (100 * q['tolerance']) if q['errorAs'] == 'relative' else '%g %s' % (q['tolerance'], '' if q['unit'] in ('-', '') else q['unit'])


def flagged(q):
    return err(q) + ('' if q['pass'] is not False else ' **miss**')


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '| ' + ' | '.join('---' for _ in head) + ' |'] + ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in rows] + ['']


def memory_text(m):
    if not m or m.get('verdict') in (None, 'too short'):
        return 'too short' if m else '-'
    return '%s (%+.2g MB per 100 steps)' % (m['verdict'], m['slopeMBper100Steps'])


def case_page(name):
    mod, res = PH.load_case(name), results(name)
    plan = PH.PLAN[getattr(mod, 'PLAN_ID', name)]
    here = ROOT / 'cases' / name
    films = [f.name for f in sorted(here.glob('movie_*.gif'))]
    film = ['In motion, ' + ('cut cells' if 'cut' in films[0] else 'snapped') + (': ' + mod.MOVIE if getattr(mod, 'MOVIE', '') else ''), '', '![movie](%s)' % films[0], ''] if films else []      # one is enough: both meshes show the same
    first = getattr(mod, 'MOVIE_FIRST', False)
    L = ['# ' + mod.TITLE, '', mod.ABOUT.strip(), '', '[All cases](../../README.md)', ''] + (film if first else []) + ['## Result', '']
    film = [] if first else film
    for v in [x for x in mod.VARIANTS + getattr(mod, 'EXTRA', []) if any(k[0] == x for k in res)]:
        s, c = res.get((v, 'snapped')), res.get((v, 'cut'))
        if v != 'main' or label(mod, v):
            L += [('**%s**: %s' % (label(mod, v), getattr(mod, 'VARIANT_TEXT', {}).get(v, ''))).replace('****: ', ''), '']
        names = []
        for r in (s, c):
            names += [q['name'] for q in (r or {}).get('comparison', []) if q['name'] not in names]
        rows = []
        for q in names:
            a = next((x for x in (s or {}).get('comparison', []) if x['name'] == q), None)
            b = next((x for x in (c or {}).get('comparison', []) if x['name'] == q), None)
            w = a or b
            ref = num(w['reference'], 5) if isinstance(w['reference'], (int, float)) else str(w['reference'] or '-')
            rows.append([q.replace('|', '/'), ref, w['unit'] or '-'] + sum([[num(x['value']), err(x) if v in getattr(mod, 'STUDY', []) else flagged(x)] if x else ['-', '-'] for x in (a, b)], []) + [tol(w)])
        if rows:
            L += table(['Quantity', 'Reference', 'Unit', 'Snapped', 'Error', 'Cut cells', 'Error', 'Tolerance'], rows)
        L += table(['Run', 'Status', 'Cells', 'Max. skewness', 'Steps', 'Smallest step', 'Time on', 'Memory', 'Mass balance'],
                   [[k, 'too coarse' if study(mod, v, r) else SIGN.get(r['status'], r['status']), r.get('cells') or '-', num(r['mesh'].get('maxSkewness'), 3), r['solve'].get('steps', '-'),
                     '-' if not r['solve'].get('smallestTimeStep') else num(r['solve']['smallestTimeStep'], 2) + ' s',
                     '-' if not r['solve'] else '%s core%s, %.0f s' % (r['solve']['cores'], 's' if r['solve']['cores'] > 1 else '', r['solve']['seconds']),
                     memory_text(r['memory']), num(r['conservation'].get('massError'), 2) if 'massError' in r['conservation'] else
                     (num(r['conservation']['liquidChange'], 2) + ' (liquid)' if 'liquidChange' in r['conservation'] else '-')]
                    for k, r in (('snapped', s), ('cut', c)) if r])
        for k, r in (('snapped', s), ('cut', c)):
            if r and (r.get('note') or r.get('meshRemark')):
                L += ['- %s: %s' % (k, '; '.join(x for x in (r.get('meshRemark'), r.get('note')) if x)), '']
            for text, value in ((r or {}).get('more') or {}).items():
                L += ['- %s, %s: %s' % (k, text, value), '']
    if (here / 'figure.png').is_file():
        L += ['![results against the reference](figure.png)', '', getattr(mod, 'FIGURE', ''), '']
    if getattr(mod, 'NOTES', '').strip():
        L += ['## What to know', '', mod.NOTES.strip(), '']
    first = next(iter(res.values()), None)
    shown = getattr(mod, 'PICTURE_OF', mod.VARIANTS[0])
    pics = [('mesh', 'snapped'), ('mesh', 'cut'), ('flow', 'snapped'), ('flow', 'cut')]
    have = [(w, k, '%s_%s.png' % (w, PH.run_name(shown, k))) for w, k in pics]
    have = [x for x in have if (here / x[2]).is_file()]
    if have or film:
        L += ['## Pictures', ''] + film
        for w, k, f in have:
            L += ['%s, %s' % ('Cells near the body' if w == 'mesh' else 'The flow', 'cut cells' if k == 'cut' else 'snapped'), '', '![%s %s](%s)' % (w, k, f), '']
    L += ['## Set-up', '']
    rows = [['Physics', plan['physics']], ['Solver module', ', '.join(sorted({r['setup'].get('module') or '' for r in res.values()} - {''})) or plan['module']],
            ['Mesh', getattr(mod, 'MESH_TEXT', plan['mesh'].get('note', ''))], ['Fluid and model', getattr(mod, 'FLUID', plan['setup'])], ['Boundaries', getattr(mod, 'BOUNDARIES', plan['boundaries'])],
            ['Start', plan['start']], ['Numerics', getattr(mod, 'NUMERICS', plan['schemes'])], ['End', plan['end']]]
    L += table(['', ''], [r for r in rows if r[1]])
    by_hand = sorted({h for r in res.values() for h in r['setup'].get('byHand', [])})
    if by_hand:
        L += ['Not possible in the GUI, done by hand: ' + '; '.join(by_hand), '']
    L += ['## Reference', '', plan['source'], '']
    if plan.get('toleranceReason'):
        L += ['Why this tolerance: ' + plan['toleranceReason'], '']
    if plan.get('dataFile'):
        L += ['Data: [%s](../../references/data/%s)' % (plan['dataFile'], plan['dataFile']), '']
    if first:
        L += ['Run with Tessera %s, mesher %s, OpenFOAM %s. Repeat: `tools/physics.py run %s`. Set-ups without the mesh: `setup/`.' % (
            first['tessera'], first['mesherBuild'], first['openfoam'], name), '']
    (here / 'README.md').write_text('\n'.join(L).rstrip() + '\n')


def status(r):
    """The verdict in words; a number that uses up nine tenths of its tolerance or more is said to pass narrowly."""
    q = [x for x in r['comparison'] if x.get('error') is not None and x['pass'] is not None and x['tolerance']]
    near = r['status'] == 'PASS' and any(abs(x['error']) >= 0.9 * x['tolerance'] for x in q)
    if r['status'] == 'PARTIAL':
        return '%s (%d of %d)' % (SIGN['PARTIAL'], sum(bool(x['pass']) for x in judged(r)), len(judged(r)))
    return SIGN[r['status']] + (', narrowly' if near else '')


def gallery():
    """One picture of the flow per case, three in a row."""
    cells = []
    for name in PH.available():
        pics = sorted((ROOT / 'cases' / name).glob('movie_*.gif'))[:1] + sorted((ROOT / 'cases' / name).glob('flow_%s*.png' % getattr(PH.load_case(name), 'PICTURE_OF', '')))
        if pics:
            cells.append('<td align="center"><a href="cases/%s/README.md"><img src="cases/%s/%s" width="260"><br>%s</a></td>' % (
                name, name, pics[0].name, PH.load_case(name).TITLE))
    return ['<table>'] + ['<tr>%s</tr>' % ''.join(cells[k:k + 3]) for k in range(0, len(cells), 3)] + ['</table>', '']


FILMS = [('rising_bubble', 'movie_soft_snapped.gif', 640, 'A light bubble rises in a heavier liquid: the entire tank, 1 m wide and 2 m high, 3 seconds. Left: the bubble (red) and the lines of the mesh; the fine cells (dark rim) travel with its surface. Right: the speed.'),
         ('helium_plume', 'movie_snapped.gif', 720, 'Helium rises from a slot in the floor and puffs by itself: 1.5 seconds, shown at a little under half speed; bright is pure helium. Left: a cut across the slot. Middle: the same with the mesh, whose fine cells follow the plume. Right: a cut along the slot. (This case misses its reference by 20 %, and its page says what is known about it.)')]


def moving():
    """The films at the top of the front page."""
    L = ['## In motion', '']
    for name, f, width, text in FILMS:
        if (ROOT / 'cases' / name / f).is_file():
            L += ['**[%s](cases/%s/README.md).** %s' % (PH.load_case(name).TITLE, name, text), '', '<a href="cases/%s/README.md"><img src="cases/%s/%s" width="%d"></a>' % (name, name, f, width), '']
    return L if len(L) > 2 else []


def worst(r):
    if r['status'] == 'ERROR':
        return 'broke off'
    q = [x for x in r['comparison'] if x.get('error') is not None and x['pass'] is not None]
    if not q:
        return '-'
    w = max(q, key=lambda x: abs(x['error']) / (x['tolerance'] or 1e-9))
    return '%s (%s)' % (err(w), w['name'])


def summary():
    rows, count = [], {}
    told = set()
    more, moreCount = [], {}                                # the EXTRA runs: not in the first count, but said and listed
    memory, missing = [], []
    for name, plan in PH.PLAN.items():
        if not (ROOT / 'cases' / name / 'case.py').is_file():
            missing.append(plan)
    for name in PH.available():
        mod, res = PH.load_case(name), results(name)
        plan = PH.PLAN[getattr(mod, 'PLAN_ID', name)]
        for v in getattr(mod, 'EXTRA', []):                 # not judged against the reference, but their memory counts
            memory += [(r['setup'].get('module') or '-', name, v, r) for r in (res.get((v, 'snapped')), res.get((v, 'cut'))) if r]
            for r in (res.get((v, 'snapped')), res.get((v, 'cut'))):
                if r:
                    key = 'INFO' if study(mod, v, r) else r['status']
                    moreCount[key] = moreCount.get(key, 0) + 1
                    if study(mod, v, r) and getattr(mod, 'STUDY_LINE', ''):     # the whole study on one line, with the result it led to
                        if name not in told:
                            told.add(name)
                            best = [res.get((mod.VARIANTS[0], k)) for k in ('snapped', 'cut')]
                            more.append(['[%s](cases/%s/README.md), mesh study' % (mod.TITLE, name), mod.STUDY_LINE, 'snapped / cut cells', ' / '.join(str(b.get('cells') or '-') for b in best),
                                         ' / '.join(worst(b) for b in best), 'pass' if all(b['status'] == 'PASS' for b in best) else ' / '.join(status(b) for b in best)])
                        continue
                    more.append(['[%s](cases/%s/README.md), %s' % (mod.TITLE, name, label(mod, v) or v), getattr(mod, 'VARIANT_TEXT', {}).get(v, '') or '-', {'cut': 'cut cells'}.get(r['kind'], r['kind']), r.get('cells') or '-', worst(r), 'too coarse' if study(mod, v, r) else status(r)])
        for v in mod.VARIANTS:
            s, c = res.get((v, 'snapped')), res.get((v, 'cut'))
            for r in (s, c):
                if r:
                    count[r['status']] = count.get(r['status'], 0) + 1
                    memory.append((r['setup'].get('module') or '-', name, v, r))
            if not s and not c:
                continue
            cell = lambda r, f: f(r) if r else '-'           # noqa: E731
            text = getattr(mod, 'VARIANT_TEXT', {}).get(v, '')
            rows.append([getattr(mod, 'PHYSICS', plan['physics']), '[%s](cases/%s/README.md)%s' % (mod.TITLE, name, ', ' + label(mod, v) if label(mod, v) else ''),
                         '%s / %s' % (cell(s, lambda r: r.get('cells') or '-'), cell(c, lambda r: r.get('cells') or '-')),
                         cell(s, worst), cell(c, worst),
                         '%s / %s' % (cell(s, lambda r: r['memory'].get('verdict', '-')), cell(c, lambda r: r['memory'].get('verdict', '-'))),
                         '%s / %s' % (cell(s, status), cell(c, status))])
    total = sum(count.values())
    words = {'PASS': 'passed', 'PARTIAL': 'passed in part', 'MISS': 'missed the tolerance', 'BADMESH': 'on a mesh that fails its check', 'ERROR': 'did not run through', 'INFO': 'for information'}
    L = ['# Physics validation of Tessera', '',
         'Small flow and heat problems with a known answer, each meshed twice with [Tessera](https://github.com/Ultravis66/tessera): once with '
         'snapped cells, once with cut cells (the whole helium plume in 3D with snapped cells only). Mesh, set-up and run go through the requests of Tessera\'s own GUI, and OpenFOAM Foundation 14 solves them. '
         'The tolerances in [cases.json](cases.json) were fixed before the first run; one was made stricter afterwards ([t3a_plate](cases/t3a_plate/README.md)). In %d of the cases the set-up, the mesh or the evaluation was changed after a first result; [the list](#changed-after-a-first-result) says what, and the page of each case says why. '
         'Every miss that is left stays in the table and the page of the case says why. "Partial pass" means that at least half of the compared numbers are within their tolerance and the page of the case explains the rest; the table says how many. "Narrowly" means that a number used up nine tenths of '
         'its tolerance or more.' % len(CHANGED), '',
         'The page of each case names the commit of Tessera it was run with: development versions on the way from 2.1.0 to 3.0.0.', '',
         '**%d runs of %d cases: %s.**' % (total, len({r[1].split(']')[0] for r in rows}), ', '.join('%d %s' % (count[k], w) for k, w in words.items() if count.get(k))), '',
         *(['**%d extra runs on top of that: %s.** Coarser meshes, other settings, and tries to find out why a run missed. They are not in the count above; [the list](#extra-runs) names them (a mesh study may share one line), and the numbers are on the page of the case.' % (
             sum(moreCount.values()), ', '.join('%d %s' % (moreCount[k], w) for k, w in words.items() if moreCount.get(k))), ''] if more else []),
         *moving(), '## Results', '',
         'The error shown is the one closest to (or furthest over) its tolerance; every compared number is on the page of the case. Two values: snapped / cut cells.', '']
    L += table(['Physics', 'Case', 'Cells', 'Error snapped', 'Error cut cells', 'Memory', 'Status'], rows)
    if more:
        L += ['## Extra runs', ''] + table(['Case and run', 'What is different', 'Mesh', 'Cells', 'Error', 'Status'], more)
    L += ['## Changed after a first result', '', 'What the first result was, and what was changed after it was seen. The tolerances stayed as they were, but for the one made stricter.', '']
    L += table(['Case', 'What was changed', 'First result'], [['[%s](cases/%s/README.md)' % (PH.load_case(n).TITLE, n), what, first] for n, what, first in CHANGED])
    L += ['## Pictures', ''] + gallery()
    L += ['## How to repeat', '', '```', 'export TESSERA=/path/to/tessera        # a checkout with its build (build-of14)',
          'export PHYSICS_RUNS=/path/for/the/runs  # about 1 GB while running, a few MB afterwards',
          'python3 tools/physics.py run couette_annulus            # one case, both meshes', 'python3 tools/physics.py run couette_annulus wall --kind cut',
          'python3 tools/physics.py all --jobs 4                   # every case', 'python3 tools/physics.py report                         # pages from the saved results', '```', '',
          'Needs OpenFOAM Foundation 14, Python 3 with numpy, scipy, matplotlib and vtk.', '',
          '## What is where', '', '- `cases/<case>/README.md`: the problem, both runs against the reference, figure, pictures, source',
          '- `cases/<case>/results/*.json`: everything measured in a run; `setup/*.zip`: the case without its mesh', '- `references/`: the programs and data the references come from',
          '- [MEMORY.md](MEMORY.md): does the solver\'s memory grow?', '']
    hands = {}
    for name in PH.available():
        for r in results(name).values():
            for h in r['setup'].get('byHand', []):
                hands.setdefault(h, []).append(name)
    if hands:
        L += ['## Done by hand', '', 'Everything else in these cases was done with requests of the GUI. These steps have no field or button yet:', '']
        L += ['- %s (%s)' % (h, ', '.join(sorted(set(n))) if len(set(n)) < 6 else '%d cases' % len(set(n))) for h, n in hands.items()] + ['']
    if missing:
        L += ['## Planned, not run', ''] + ['- %s (%s)%s' % (p['title'], p['physics'].split(':')[0].split(';')[0], ': ' + p['notRun'] if p.get('notRun') else '') for p in missing] + ['']
    L += ['## Licence', '', 'GPL-3.0, as Tessera: see [LICENSE](LICENSE). Measured and published numbers used as references belong to their sources, '
          'which the page of each case names.', '']
    (ROOT / 'README.md').write_text('\n'.join(L).rstrip() + '\n')
    memory_page(memory)


def memory_page(rows):
    L = ['# Memory check', '', 'During every run the resident memory of all solver processes is recorded together with the step number. The slope is a straight line '
         'through the second half of the run. LEAK? means: more than 1 MB per 100 steps, more than 5 % growth over that part, and still growing in its last quarter. '
         'Runs under 200 steps get no verdict. A run with LEAK? is repeated with more steps; both stay in the table.', '', '## Per solver module', '']
    groups = {}
    for module, name, v, r in rows:
        if r['memory'].get('slopeMBper100Steps') is not None:
            groups.setdefault(module, []).append((r['memory']['slopeMBper100Steps'], r['memory']['steps'], name, v, r['kind'], r['memory']['verdict']))
    L += table(['Module', 'Runs with a verdict', 'Longest run (steps)', 'Largest slope (MB per 100 steps)', 'in', 'Verdict'],
               [[m, len(g), max(x[1] for x in g), '%+.3g' % max(g)[0], '%s %s %s' % tuple(max(g)[2:5]), 'LEAK?' if any(x[5] != 'steady' for x in g) else 'steady'] for m, g in sorted(groups.items())])
    notes = [getattr(PH.load_case(n), 'MEMORY_NOTE', None) for n in PH.available()]
    L += [x for n in notes if n for x in (n, '')] + ['## Every run', '']
    L += table(['Module', 'Case', 'Mesh', 'Steps', 'Start MB', 'End MB', 'Slope (MB per 100 steps)', 'Verdict'],
               [[m, name + ('' if v == 'main' else ' ' + v), r['kind'], r['memory'].get('steps', '-'), num(r['memory'].get('startMB')), num(r['memory'].get('endMB')),
                 num(r['memory'].get('slopeMBper100Steps'), 2), r['memory'].get('verdict', '-')] for m, name, v, r in sorted(rows, key=lambda x: x[:3])])
    (ROOT / 'MEMORY.md').write_text('\n'.join(L).rstrip() + '\n')


def main(what, names):
    for n in names:
        if what == 'figures':
            figure(n)
        else:
            case_page(n)
    if what == 'report':
        summary()
