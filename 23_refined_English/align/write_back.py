"""Write the aligned state back to ABT-LXX(.a).bible (Verses + Bible) and morphologyLXX.sqlite (Translation, Interlinear).
usage: write_back.py [--dry]"""
import sys, re, json, sqlite3, html, collections
sys.path.insert(0, '.')
from state import *
from retag import analyse, rebuild, EN
D = '/home/eliran/dev/LXX-Rahlfs-1935/23_refined_English/build'
dry = '--dry' in sys.argv
T = load_tasks(); S = load_state()
by_file = collections.defaultdict(dict)
for i, own in S.items():
    f, k = i.split('|'); b, c, v = map(int, k.split(':'))
    wid = {g[0]: g[1] for g in T[i]['greek']}
    by_file[f][(b, c, v)] = [wid[g] for g in own]
newspans = {}                                  # wordid -> list of span texts, for every word of changed verses
changed_words = set()
for f, vs in by_file.items():
    db = sqlite3.connect(f'{D}/{f}.bible')
    vk_all = {}
    for (b, c, v), owners in vs.items():
        (s,) = db.execute("select Scripture from Verses where Book=? and Chapter=? and Verse=?", (b, c, v)).fetchone()
        bare, toks = analyse(s); assert len(toks) == len(owners), (f, b, c, v)
        new = rebuild(bare, toks, owners)
        for g in T[f'{f}|{b}:{c}:{v}']['greek']: changed_words.add(g[1])
        for wid, txt in EN.findall(new): newspans.setdefault(int(wid), []).append(html.unescape(txt))
        if not dry: db.execute("update Verses set Scripture=? where Book=? and Chapter=? and Verse=?", (new, b, c, v))
        vk_all[(b, c, v)] = owners
    # chapter HTML
    chapters = collections.defaultdict(list)
    for (b, c, v), o in vk_all.items(): chapters[(b, c)].append((v, o))
    for (b, c), items in chapters.items():
        (s,) = db.execute("select Scripture from Bible where Book=? and Chapter=?", (b, c)).fetchone()
        for v, owners in items:
            m = re.search(r'<verse>(?:(?!</verse>).)*?<vid id="v%d\.%d\.%d".*?</verse>' % (b, c, v), s, re.S)
            assert m, (f, b, c, v)
            blk = m.group(0); bare, toks = analyse(blk)
            assert len(toks) == len(owners), ('bible', f, b, c, v, len(toks), len(owners))
            s = s[:m.start()] + rebuild(bare, toks, owners) + s[m.end():]
        if not dry: db.execute("update Bible set Scripture=? where Book=? and Chapter=?", (s, b, c))
    if not dry: db.commit()
    print(f, 'verses rewritten', len(vs))
json.dump({'changed_words': sorted(changed_words), 'spans': {str(k): v for k, v in newspans.items()}}, open(f'{W}/newspans.json', 'w'))
print('words in changed verses', len(changed_words))
