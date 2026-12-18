"""Workflow: LLM review of alignment batches.
args: ids_file (json list of verse ids), batch (int), out_dir, model (optional), wave (int)
Each agent reviews one batch and returns [{id, changes:[[tok, greek], ...]}]; results saved to out_dir/batch_XXXX.json
"""
import json, os, sys, importlib.util
A = '/home/eliran/dev/LXX-Rahlfs-1935/23_refined_English/align'
spec = importlib.util.spec_from_file_location('make_prompt', A + '/make_prompt.py')
mp = importlib.util.module_from_spec(spec); spec.loader.exec_module(mp)

T = {}
for l in open(A + '/work/tasks.jsonl'):
    t = json.loads(l); T[t['id']] = t
ids = json.load(open(args['ids_file']))
S = json.load(open(A + '/work/state.json')) if os.path.exists(A + '/work/state.json') else {}
for i, o in S.items():
    if i in T: T[i]['cur'] = o
BUDGET = int(args.get('budget', 600)); out_dir = args['out_dir']; wave = int(args.get('wave', 20))
model = args.get('model') or 'inherit'
os.makedirs(out_dir, exist_ok=True)
batches = []; cur_b = []; cur_n = 0
for i in ids:
    n = len(T[i]['tokens'])
    if cur_b and cur_n + n > BUDGET: batches.append(cur_b); cur_b = []; cur_n = 0
    cur_b.append(i); cur_n += n
if cur_b: batches.append(cur_b)
SCHEMA = {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"},
    "changes": {"type": "array", "items": {"type": "array", "items": {"type": "integer"}, "minItems": 2, "maxItems": 2}}},
    "required": ["id", "changes"]}}

QUOTA = {'hit': False}
async def run(ix):
    if QUOTA['hit']: return 'skip-quota'
    path = f'{out_dir}/batch_{ix:05d}.json'
    if os.path.exists(path): return 'skip'
    b = batches[ix]
    try:
        res = await agent(mp.prompt([T[i] for i in b]), SCHEMA, role=f'Align {ix}', model=model)
    except Exception as e:
        if '429' in str(e) or 'RESOURCE_EXHAUSTED' in str(e): QUOTA['hit'] = True
        log(f'batch {ix} failed: {str(e)[:160]}'); return 'fail'
    json.dump(res, open(path, 'w'), ensure_ascii=False)
    return 'ok'

phase('align')
todo = [i for i in range(len(batches)) if not os.path.exists(f'{out_dir}/batch_{i:05d}.json')]
log(f'{len(batches)} batches, {len(todo)} to do')
status = []
for s in range(0, len(todo), wave):
    status += await parallel(todo[s:s + wave], run)
    log(f'done {min(s + wave, len(todo))}/{len(todo)}')
    if QUOTA['hit']:
        log('quota exhausted; stopping early (rerun later, finished batches are skipped)'); break
print({k: status.count(k) for k in set(status)})
