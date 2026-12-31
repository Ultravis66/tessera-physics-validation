#!/usr/bin/env python3
"""A case of this collection that was changed, meshed again or run again in the GUI: its numbers against the published ones.

    tools/check_run.py <case folder or the folder of a run> [...]

A run made with "tools/physics.py run <case> --keep" leaves a folder <PHYSICS_RUNS>/<case>/<run>/ with the case in it and
result.json. The check reads whatever that case holds now, or a copy of it made beside it ("Create new case" in the GUI). It
prints both numbers, the first run's and the present one's, and writes nothing into the collection."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault('TESSERA', str(Path(__file__).resolve().parents[2] / 'tessera'))       # (some cases ask what the version can do)
import bench as B  # noqa: E402


def number(row, key='value'):
    v = row.get(key)
    return '-' if v is None else '%.5g' % v if isinstance(v, (int, float)) else str(v)


def off(row):
    e = row.get('error')
    if e is None:
        return '-'
    return '%+.2f %%' % (100 * e) if not row['errorAs'].startswith('absolute') else '%+.4g' % e


def check(where):
    where = Path(where).resolve()
    folder = where if (where / 'result.json').is_file() else where.parent
    if not (folder / 'result.json').is_file():
        return ['%s: no result.json here or in the folder above; is it a run made with --keep?' % where], False
    first = json.loads((folder / 'result.json').read_text())
    name, variant, kind = first['case'], first['variant'], first['kind']
    case = where if where != folder else folder / 'case'
    mod = B.load_case(name)
    plan = B.PLAN[getattr(mod, 'PLAN_ID', name)]
    plan = dict(plan, quantities=plan.get('quantitiesOf', {}).get(variant, plan['quantities']))
    spec = mod.spec(variant, kind)
    out = ['%s, %s, %s' % (mod.TITLE, variant, {'cut': 'cut cells'}.get(kind, kind)), '  ' + str(case)]
    status = (case / 'STATUS').read_text().strip() if (case / 'STATUS').is_file() else 'no mesh'
    out.append('  mesh: %s  (first run: %s cells)' % (status, first.get('cells')))
    if not (case / 'constant/polyMesh').is_dir():
        return out + ['  not meshed yet: Mesher page, "Run mesher"'], False
    if (case / '.solver/resultsOfOldMesh').exists():
        return out + ['  not run since it was meshed again: press "Run solver", "Start fresh" on the Simulation page'], False
    run = (case / '.solver/STATUS').read_text().strip() if (case / '.solver/STATUS').is_file() else '-'
    out.append('  run: ' + run)
    ctx = B.Ctx(case, spec, variant, kind)
    second = case.parent / 'second'
    ctx.second = B.Ctx(second, spec, variant, kind) if spec.get('second') and (second / 'system').is_dir() else None
    if ctx.second:
        out.append('  this one compares two runs: "second" beside it has to be meshed and run again too')
    try:
        rows = B.compare(plan, {k: None if v is None else float(v) for k, v in mod.post(ctx)['values'].items()}, spec.get('skip', ()), spec.get('only'))
    except Exception as e:                      # noqa: BLE001  (a run that broke off may have nothing to compare)
        return out + ['  nothing to compare yet: %s: %s' % (type(e).__name__, e)], False
    before = {r['name']: r for r in first.get('comparison', [])}
    out.append('  %-26s %12s %12s %10s %12s %10s %9s' % ('', 'published', 'first run', '', 'now', '', 'limit'))
    for r in rows:
        b = before.get(r['name'], {})
        limit = '-' if r['tolerance'] is None else '%g %%' % (100 * r['tolerance']) if not r['errorAs'].startswith('absolute') else '%g' % r['tolerance']
        out.append('  %-26s %12s %12s %10s %12s %10s %9s  %s' % (r['name'], number(r, 'reference'), number(b), off(b) if b else '-', number(r), off(r), limit,
                                                                {True: 'pass', False: 'MISS', None: ''}[r['pass']]))
    good = all(r['pass'] is not False for r in rows)
    bad = not status.startswith('PASS')
    out.append('  -> ' + ('all within the limits' if good else 'misses a limit') + (', but the mesh did not pass its checks' if bad else ''))
    return out, good and not bad


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        sys.exit(__doc__)
    ok = True
    for w in sys.argv[1:]:
        lines, good = check(w)
        print('\n'.join(lines) + '\n')
        ok &= good
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
