"""Create refined ABT bible files from the literal ones.
usage: build_refined_bible.py REFINED_JSON OUT_DIR
Writes OUT_DIR/ABT-LXX.bible and OUT_DIR/ABT-LXX-a.bible (same names on purpose, so the alignment-audit scripts can run on them):
 - Verses / VersesPlain / Bible carry the refined English;
 - every refined token gets a seed owner from the literal alignment (difflib on tokens; unmatched tokens copy the owner to their left);
 - poetry line breaks and psalm-title breaks are re-derived from the refined punctuation (break after . ? ! ; outside double quotes).
Verses missing from REFINED_JSON keep their literal text."""
import sys, re, json, shutil, sqlite3, difflib, os
sys.path.insert(0, '/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/alignment_audit')
from retag import analyse, rebuild, EN
D = '/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates'
refined = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
def esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;').replace("'", '&#x27;')
def tag_refined(lit_tagged, ref_plain):
    """-> tagged refined string with seeded owners."""
    lb, lt = analyse(lit_tagged)
    lit_toks = [x[2].lower() for x in lt]; lit_own = [x[3] for x in lt]
    s0 = '<en id="wl0">' + esc(ref_plain) + '</en>'
    bare, rt = analyse(s0)
    rtok = [x[2].lower() for x in rt]
    owners = [None] * len(rt)
    sm = difflib.SequenceMatcher(None, lit_toks, rtok, autojunk=False)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): owners[b + k] = lit_own[a + k]
    last = None
    for k in range(len(owners)):
        if owners[k] is None: owners[k] = last
        else: last = owners[k]
    nxt = None
    for k in range(len(owners) - 1, -1, -1):
        if owners[k] is None: owners[k] = nxt
        else: nxt = owners[k]
    if not rt: return esc(ref_plain)
    owners = [lit_own[0] if o is None else o for o in owners]
    t2 = [(x[0], x[1], x[2], 0, i, x[0], x[1]) for i, x in enumerate(rt)]
    return rebuild(bare, t2, owners)
def sentence_breaks(tagged):
    """positions (index just after the punctuation+closing quotes) where a poetic line may break; outside double quotes"""
    pos = []; depth = 0; i = 0; n = len(tagged); intag = False
    while i < n:
        ch = tagged[i]
        if ch == '<': intag = True
        elif ch == '>': intag = False; i += 1; continue
        if not intag:
            if tagged.startswith('&quot;', i): depth ^= 1; i += 6; continue
            if ch == '&':
                semi = tagged.find(';', i)
                if semi != -1 and semi - i <= 8: i = semi + 1; continue
            if ch in '.?!;' and depth == 0:
                j = i + 1
                while tagged.startswith('&quot;', j) or tagged.startswith('&#x27;', j):
                    if tagged.startswith('&quot;', j): j += 6
                    else: j += 6
                # only a break if something follows
                rest = tagged[j:]
                if re.search(r'<en id', rest): pos.append(j)
                i = j; continue
        i += 1
    return pos
VERSE = re.compile(r'<verse>.*?</verse>', re.S)
PREFIX = re.compile(r'^(.*?<vid [^>]*>\d+</vid>\s*(?:<sup>.*?</sup>)*)', re.S)
for f in ('ABT-LXX', 'ABT-LXX-a'):
    dst = f'{out}/{f}.bible'; shutil.copy(f'{D}/{f}.bible', dst)
    db = sqlite3.connect(dst); changed = 0; newv = {}
    for b, c, v, lit in db.execute("select Book,Chapter,Verse,Scripture from Verses").fetchall():
        rid = f'{f}|{b}:{c}:{v}'; _, lt = analyse(lit)
        lplain = re.sub(r'<[^>]+>', '', lit)
        r = refined.get(rid)
        if r is None: newv[(b, c, v)] = (lit, None); continue
        tagged = tag_refined(lit, r); newv[(b, c, v)] = (tagged, r); changed += 1
        plain_esc = ' ' + r
        db.execute("update Verses set Scripture=? where Book=? and Chapter=? and Verse=?", (tagged, b, c, v))
        db.execute("update VersesPlain set Scripture=? where Book=? and Chapter=? and Verse=?", (plain_esc, b, c, v))
    # chapter HTML
    for b, c, s in db.execute("select Book,Chapter,Scripture from Bible").fetchall():
        def sub(m):
            blk = m.group(0); mv = re.search(r'<vid id="v(\d+)\.(\d+)\.(\d+)"', blk)
            if not mv: return blk
            key = tuple(map(int, mv.groups())); tagged, r = newv[key]
            if r is None: return blk
            pm = PREFIX.match(blk); prefix = pm.group(1); rest = blk[len(prefix):-len('</verse>')]
            poetic = '&emsp;' in rest or '&emsp;' in prefix
            double_first = rest.lstrip().startswith(('<br><br>',)) is False and bool(re.search(r'^[^<]*(?:<en id="wl\d+">[^<]*</en>[^<]*)+?\.?<br><br>&emsp;', rest))
            text = tagged
            if poetic:
                had_double = '<br><br>&emsp;' in rest
                bp = sentence_breaks(tagged); parts = []; last = 0
                for k, p in enumerate(bp):
                    parts.append(tagged[last:p].rstrip()); last = p
                parts.append(tagged[last:].strip())
                sep1 = '<br><br>&emsp;&emsp; ' if had_double else '<br>&emsp;&emsp; '
                text = parts[0]
                for k, p in enumerate(parts[1:]): text += (sep1 if (k == 0 and had_double) else '<br>&emsp;&emsp; ') + p
            return prefix + (' ' if not prefix.endswith(' ') and not text.startswith('&quot;') and False else '') + text + '</verse>'
        new = VERSE.sub(sub, s)
        db.execute("update Bible set Scripture=? where Book=? and Chapter=?", (new, b, c))
    db.commit(); db.close(); print(f, 'verses refined', changed)
