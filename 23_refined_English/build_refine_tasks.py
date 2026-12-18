"""Build work/refine_tasks.jsonl: every verse with literal English + Greek text. ids as in the audit: FILE|book:chapter:verse"""
import sqlite3, json, os, re, collections
R = '/home/eliran/dev/LXX-Rahlfs-1935'; D = R + '/21_new_lxx_updates'
names = {}
for f in os.listdir(R + '/14_English_translation/book-by-book_notes'):
    m = re.match(r'(\d+)-(.*)\.md', f)
    if m: names.setdefault(int(m.group(1)), m.group(2).replace('-', ' ').title())
m = sqlite3.connect(D + '/morphologyLXX.sqlite')
greek = collections.defaultdict(list)
for src, b, c, v, w in m.execute("select Source,Book,Chapter,Verse,Word from morphology order by WordID"): greek[(src, b, c, v)].append(w)
out = []
for f, src in (('ABT-LXX', 'main'), ('ABT-LXX-a', 'alternate')):
    db = sqlite3.connect(f'{D}/{f}.bible')
    for b, c, v, s in db.execute("select Book,Chapter,Verse,Scripture from VersesPlain order by Book,Chapter,Verse"):
        out.append({'id': f'{f}|{b}:{c}:{v}', 'book': b, 'book_name': names.get(b, str(b)) + (' (alternate text)' if src == 'alternate' else ''),
                    'chapter': c, 'verse': v, 'literal': s.strip(), 'greek': ' '.join(greek[(src, b, c, v)])})
with open('work/refine_tasks.jsonl', 'w') as o:
    for t in out: o.write(json.dumps(t, ensure_ascii=False) + '\n')
print(len(out), sum(len(t['literal'].split()) for t in out))
