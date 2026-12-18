"""Workflow: independent drift review of refined verses against Greek + literal English.
args: ids_file, refined_file, out_dir, model, wave, budget
Outputs per batch: [{id, ok: bool, issue: str, fixed: str}]"""
import json, os
R = '/home/eliran/dev/LXX-Rahlfs-1935/23_refined_English'
T = {json.loads(l)['id']: json.loads(l) for l in open(R + '/work/refine_tasks.jsonl')}
REF = json.load(open(args['refined_file']))
ids = json.load(open(args['ids_file']))
BUDGET = int(args.get('budget', 700)); out_dir = args['out_dir']; wave = int(args.get('wave', 30))
os.makedirs(out_dir, exist_ok=True)
batches = []; b = []; n = 0
for i in ids:
    w = len(T[i]['literal'].split())
    if b and n + w > BUDGET: batches.append(b); b = []; n = 0
    b.append(i); n += w
if b: batches.append(b)

SCHEMA = {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "ok": {"type": "boolean"},
    "issue": {"type": "string"}, "fixed": {"type": "string"}},
    "required": ["id", "ok"]}}

def prompt(batch):
    body = '\n'.join(
        f"[{i}] GREEK: {T[i]['greek']}\n[{i}] LITERAL: {T[i]['literal']}\n[{i}] REFINED: {REF[i]}\n"
        for i in batch
    )
    return f"""You are an independent accuracy reviewer for a smooth-reading Septuagint translation.
For each verse below compare REFINED against GREEK and LITERAL.

Set ok=true UNLESS there is a genuine meaning or accuracy error:
- dropped or added fact, number, measure, name, list item, negation, or speaker
- prohibition weakened (e.g. Greek command/prohibition "shall not" weakened to prediction "will not" instead of "must not"/"do not")
- wrong verb/noun sense that changes the event or act (e.g. "touch" changed to "taste")
- Hebrew/KJV idiom imported where the Greek says something different (e.g. "in his own eyes" for "before himself")
- quotation mark error or markdown/HTML leaked into text

Do NOT mark ok=false merely for natural English phrasing, word order, dropping redundant "and"/"look"/"it happened", or changing "for the age" to "forever".
When ok=false, explain briefly in `issue` and provide the corrected plain-text verse in `fixed` (keeping smooth modern English and exact quotation marks).

Verses:
{body}
Return one entry per verse id through the finish tool."""

QUOTA = {'hit': False}
async def run(ix):
    path = f'{out_dir}/batch_{ix:05d}.json'
    if os.path.exists(path): return 'skip'
    if QUOTA['hit']: return 'skip-quota'
    try:
        res = await agent(prompt(batches[ix]), SCHEMA, role=f'Drift {ix}', model=args.get('model') or 'flash')
    except Exception as e:
        if '429' in str(e) or 'RESOURCE_EXHAUSTED' in str(e): QUOTA['hit'] = True
        log(f'batch {ix} failed: {str(e)[:160]}'); return 'fail'
    json.dump(res, open(path, 'w'), ensure_ascii=False)
    return 'ok'

phase('drift review')
todo = [i for i in range(len(batches)) if not os.path.exists(f'{out_dir}/batch_{i:05d}.json')]
log(f'{len(batches)} batches, {len(todo)} to do')
status = []
for s in range(0, len(todo), wave):
    status += await parallel(todo[s:s + wave], run)
    log(f'done {min(s + wave, len(todo))}/{len(todo)}')
    if QUOTA['hit']: log('quota exhausted; stopping early'); break
print({k: status.count(k) for k in set(status)})
