"""Merge LLM pass results into work/state.json.  usage: apply_pass.py RESULTS_DIR [label]"""
import sys, json, glob, collections
sys.path.insert(0, '.')
from state import *
d = sys.argv[1]; label = sys.argv[2] if len(sys.argv) > 2 else d
T = load_tasks(); S = load_state(); stats = {}
seen = set(); n = 0; files = sorted(glob.glob(d + '/batch_*.json'))
for f in files:
    res = json.load(open(f))
    for r in res: seen.add(r['id'])
    n += apply_results(T, S, res, stats, label)
save_state(S)
tokchg = sum(sum(1 for a, b in zip(T[i]['cur'], S[i]) if a != b) for i in S)
print(f'{len(files)} batches, {len(seen)} verses reviewed, {n} verses changed this pass, {len(S)} changed in total, tokens changed vs original {tokchg}, stats {stats}')
