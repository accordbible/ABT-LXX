"""Workflow: refine pilot passages. args: tasks_file, out_file, model"""
import json, os
R = '/home/eliran/dev/LXX-Rahlfs-1935/23_refined_English'
style = open(R + '/style_guide.md', encoding='utf8').read()
try:
    glossary = open('/home/eliran/dev/LXX-Rahlfs-1935/14_English_translation/translators_notes/glossary.md', encoding='utf8').read()[:6000]
except Exception:
    glossary = ''
tasks = json.load(open(args['tasks_file']))
passages = {}
for t in tasks: passages.setdefault(t['passage'], []).append(t)
SCHEMA = {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "refined": {"type": "string"},
    "flag": {"type": "string", "enum": ["same", "light", "heavy"]},
    "note": {"type": "string"}}, "required": ["id", "refined", "flag"]}}

def prompt(name, ts):
    body = '\n'.join(f"[{t['id']}] GREEK: {t['greek']}\n[{t['id']}] LITERAL: {t['literal']}\n" for t in ts)
    return f"""You are producing the REFINED (smooth reading) English of a Septuagint translation. Passage: {name}.

Follow this style guide exactly:
=====
{style}
=====
Project glossary (literal text; keep these term choices unless the style guide overrides):
=====
{glossary}
=====
For each verse below you get the Greek and the existing LITERAL English. Write the refined English for that verse: natural, clear, contemporary English that keeps everything the Greek says. Work through the passage as a whole so pronouns, speakers and flow are consistent from verse to verse, but keep each verse's content in its own verse id. Quotation marks: double quotes for speech, single quotes inside, as in the literal text (a speech that continues into the next verse stays open without a closing quote). Do not use markdown. Return `refined` as plain text for each verse; `flag` same/light/heavy; `note` only if smoothing hides a Greek feature worth a note (short, no quotation marks).

Verses:
{body}
Return every verse id exactly once through the finish tool."""

async def run(name):
    ts = passages[name]
    res = await agent(prompt(name, ts), SCHEMA, role=f'Refine {name}', model=args.get('model') or 'inherit')
    return name, res

phase('refine pilot')
out = await parallel(list(passages), run)
json.dump({n: r for n, r in out}, open(args['out_file'], 'w'), ensure_ascii=False, indent=1)
print({n: len(r) for n, r in out})
