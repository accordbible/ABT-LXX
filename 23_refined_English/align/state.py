"""Alignment state: base tasks (work/tasks.jsonl) + accepted changes (work/state.json: id -> owners list of greek numbers)."""
import json, os, glob
W = '/home/eliran/dev/LXX-Rahlfs-1935/23_refined_English/align/work'
def load_tasks():
    T = {}
    for l in open(f'{W}/tasks.jsonl'):
        t = json.loads(l); T[t['id']] = t
    return T
def load_state():
    p = f'{W}/state.json'
    return json.load(open(p)) if os.path.exists(p) else {}
def save_state(S):
    json.dump(S, open(f'{W}/state.json.tmp', 'w')); os.replace(f'{W}/state.json.tmp', f'{W}/state.json')
def current(T, S, i):
    return S.get(i, T[i]['cur'])
def apply_results(T, S, results, stats, source=''):
    """results: list of {id, changes}; validates and updates S in place; returns number of verses changed."""
    n = 0
    for r in results:
        i = r.get('id')
        if i not in T: stats['unknown_id'] = stats.get('unknown_id', 0) + 1; continue
        t = T[i]; cur = list(current(T, S, i)); N = len(t['greek']); K = len(t['tokens'])
        new = list(cur); ok = True; seen = set()
        for tk, g in r['changes']:
            if not (1 <= tk <= K and 1 <= g <= N): ok = False; break
            seen.add(tk); new[tk - 1] = g
        if not ok: stats['invalid'] = stats.get('invalid', 0) + 1; continue
        if new != cur:
            S[i] = new; n += 1
            with open(f'{W}/changes_log.jsonl', 'a') as o:
                o.write(json.dumps({'id': i, 'src': source, 'old': cur, 'new': new}) + '\n')
    return n
