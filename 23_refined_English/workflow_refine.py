"""Workflow: refine all verses (or a subset). args: out_dir, model, wave, ids_file (optional), budget (literal words per batch),
mode: 'refine' (default) or 'repair' (args.repair_file: json {id: [problems]} -> rewrite those verses given current refined text)"""
import json, os
R = '/home/eliran/dev/LXX-Rahlfs-1935/23_refined_English'
style = open(R + '/style_guide.md', encoding='utf8').read()
glossary = open('/home/eliran/dev/LXX-Rahlfs-1935/14_English_translation/translators_notes/glossary.md', encoding='utf8').read()[:6000]
T = []
for l in open(R + '/work/refine_tasks.jsonl'): T.append(json.loads(l))
idx = {t['id']: i for i, t in enumerate(T)}
ids = json.load(open(args['ids_file'])) if args.get('ids_file') else [t['id'] for t in T]
BUDGET = int(args.get('budget', 700)); out_dir = args['out_dir']; wave = int(args.get('wave', 25))
os.makedirs(out_dir, exist_ok=True)
mode = args.get('mode', 'refine')
cur = {}
if args.get('current_file') and os.path.exists(args['current_file']):
    cur = json.load(open(args['current_file']))          # id -> current refined text (repair mode)
probs = json.load(open(args['repair_file'])) if args.get('repair_file') else {}

batches = []; b = []; n = 0
for i in ids:
    t = T[idx[i]]; w = len(t['literal'].split())
    if b:
        p = T[idx[b[-1]]]
        same = (p['id'].split('|')[0] == t['id'].split('|')[0] and p['book'] == t['book'] and p['chapter'] == t['chapter'])
        if not same or n + w > BUDGET: batches.append(b); b = []; n = 0
    b.append(i); n += w
if b: batches.append(b)

SCHEMA = {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "refined": {"type": "string"},
    "flag": {"type": "string", "enum": ["same", "light", "heavy"]}, "note": {"type": "string"}},
    "required": ["id", "refined", "flag"]}}

def ctx(i, d):
    j = idx[i] + d
    if 0 <= j < len(T) and T[j]['book'] == T[idx[i]]['book'] and T[j]['chapter'] == T[idx[i]]['chapter'] and T[j]['id'].split('|')[0] == i.split('|')[0]:
        return T[j]
    return None

def prompt(batch):
    first = T[idx[batch[0]]]
    before = [c for c in (ctx(batch[0], -2), ctx(batch[0], -1)) if c]
    after = [c for c in (ctx(batch[-1], 1),) if c]
    cs = ''.join(f"  (context, do not output) {c['chapter']}:{c['verse']} LITERAL: {c['literal']}\n" for c in before)
    body = ''
    for i in batch:
        t = T[idx[i]]
        body += f"[{i}] {t['chapter']}:{t['verse']}\n GREEK: {t['greek']}\n LITERAL: {t['literal']}\n"
        if mode == 'repair':
            body += f" CURRENT REFINED (has problems): {cur.get(i, '')}\n PROBLEMS: {'; '.join(probs.get(i, []))}\n"
    ce = ''.join(f"  (context, do not output) {c['chapter']}:{c['verse']} LITERAL: {c['literal']}\n" for c in after)
    task = ("Write the refined English for each verse." if mode == 'refine' else
            "Each verse below has a CURRENT REFINED text with listed PROBLEMS. Rewrite it so the problems are fixed, keeping the style guide.")
    return f"""You are producing the REFINED (smooth reading) English of a Septuagint translation. Book: {first['book_name']}, chapter {first['chapter']}.

Follow this style guide exactly:
=====
{style}
=====
Project glossary of the literal text (keep these term choices unless the style guide overrides):
=====
{glossary}
=====
{task} Work through the passage as a whole so pronouns, speakers and flow stay consistent from verse to verse, but keep each verse's content in its own verse id and never drop, add or move a fact, number, name, list item, negation or speaker. Names must be spelled exactly as in the literal text. Quotation marks: double quotes for speech, single quotes inside, as in the literal text (speech continuing into the next verse stays open without a closing quote). No markdown. Return refined as plain text; flag same/light/heavy; note only when smoothing hides a Greek feature (short, no quotation marks).

Preceding context:
{cs or '  (none)'}
Verses to output:
{body}
Following context:
{ce or '  (none)'}
Return every verse id above exactly once through the finish tool."""

QUOTA = {'hit': False}
async def run(ix):
    path = f'{out_dir}/batch_{ix:05d}.json'
    if os.path.exists(path): return 'skip'
    if QUOTA['hit']: return 'skip-quota'
    try:
        res = await agent(prompt(batches[ix]), SCHEMA, role=f'Refine {ix}', model=args.get('model') or 'inherit')
    except Exception as e:
        if '429' in str(e) or 'RESOURCE_EXHAUSTED' in str(e): QUOTA['hit'] = True
        log(f'batch {ix} failed: {str(e)[:160]}'); return 'fail'
    json.dump(res, open(path, 'w'), ensure_ascii=False)
    return 'ok'

phase('refine')
todo = [i for i in range(len(batches)) if not os.path.exists(f'{out_dir}/batch_{i:05d}.json')]
log(f'{len(batches)} batches, {len(todo)} to do')
status = []
for s in range(0, len(todo), wave):
    status += await parallel(todo[s:s + wave], run)
    log(f'done {min(s + wave, len(todo))}/{len(todo)}')
    if QUOTA['hit']: log('quota exhausted; stopping early'); break
print({k: status.count(k) for k in set(status)})
