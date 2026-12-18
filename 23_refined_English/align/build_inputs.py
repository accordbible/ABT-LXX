"""Build per-verse alignment tasks and flag suspicious verses. Output: work/tasks.jsonl, work/flags.json"""
import sys, json, collections; sys.path.insert(0, '.')
from common import *
rows = load_words(); byid = {r[0]: r for r in rows}
src = {}
for r in rows: pass
db = sqlite3.connect(MORPH)
source = dict(db.execute("select WordID,Source from morphology"))
vw = collections.defaultdict(list)
for r in rows: vw[(source[r[0]], r[1], r[2], r[3])].append(r)
spans = {}; raw = {}
for f in ['ABT-LXX', 'ABT-LXX-a']:
    d = sqlite3.connect(f'{D}/{f}.bible')
    for b, c, v, s in d.execute("select Book,Chapter,Verse,Scripture from Verses"): raw[(f, b, c, v)] = s
# statistics (single-owner spans only)
ctok = collections.defaultdict(collections.Counter); cn = collections.Counter()
parsed = {}
for k, s in raw.items():
    p, t = plain_and_tokens(s); parsed[k] = (p, t)
    by = collections.defaultdict(list)
    for a, b, tok, o, seg in t: by[(o, seg)].append(tok.lower())
    cnt = collections.Counter(o for o, _ in by)
    for (o, seg), tk in by.items():
        if cnt[o] != 1: continue
        lx = byid[o][5]; cn[lx] += 1
        for x in set(tk): ctok[lx][x] += 1
def fit(lx, tk, loo):
    n = cn[lx] - loo
    if n <= 0: return None
    return max((ctok[lx][x] - loo) / n for x in set(tk))
flags = {}; tasks = []
swapped = set()
for line in open(f'{D}/interlinear_shift_fixes.tsv', encoding='utf8').read().split('\n')[1:]:
    if line: swapped.add(int(line.split('\t')[0]))
for k, (p, t) in parsed.items():
    f, b, c, v = k
    first = t[0][3]; m = byid[first]; vk = (source[first], m[1], m[2], m[3])
    greek = vw[vk]; gidx = {r[0]: i + 1 for i, r in enumerate(greek)}
    why = []
    by = collections.defaultdict(list)
    for a, e, tok, o, seg in t: by[(o, seg)].append(tok)
    cnt = collections.Counter(o for o, _ in by)
    for (o, seg), tk in by.items():
        lx = byid[o][5]
        if cnt[o] == 1 and cn[lx] >= 8 and fit(lx, [x.lower() for x in tk], 1) == 0: why.append('nofit')
        if len(tk) >= 7: why.append('long')
        if o in swapped: why.append('swapped')
    if why: flags['%s|%d:%d:%d' % k] = sorted(set(why))
    tasks.append({'id': '%s|%d:%d:%d' % k, 'greek': [[gidx[r[0]], r[0], r[4], r[5], r[6]] for r in greek],
                  'tokens': [x[2] for x in t], 'cur': [gidx[x[3]] for x in t]})
json.dump(flags, open('work/flags.json', 'w'))
with open('work/tasks.jsonl', 'w') as o:
    for x in tasks: o.write(json.dumps(x, ensure_ascii=False) + '\n')
print(len(tasks), len(flags), collections.Counter(w for v in flags.values() for w in v))
