# Helper for verbatim Greek quoting: replaces {{b,c,v,plain}} with DB text.
# plain = diacritic-free lowercase Greek words (with spaces) to locate the token run.
# Returns the exact accented words joined with spaces (display convention: no punctuation).
import sqlite3, unicodedata, re, sys, difflib

DB = '/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphologyLXX.sqlite'
_conn = sqlite3.connect(DB)

def _norm(tok):
    s = "".join(ch for ch in unicodedata.normalize("NFD", tok)
                if not unicodedata.combining(ch))
    s = s.replace('ς', 'σ').lower()
    return [c for c in s if c.isalpha() or c.isdigit()]

_cache = {}
def toks(b, c, v):
    key = (b, c, v)
    if key not in _cache:
        _cache[key] = _conn.execute(
            "SELECT Word FROM morphology WHERE Source='main' AND Book=? AND Chapter=? AND Verse=? ORDER BY WordID",
            (b, c, v)).fetchall()
    return [r[0] for r in _cache[key]]

def resolve(b, c, v, plain):
    toksv = toks(b, c, v)
    ph = [_norm(w) for w in plain.split()]
    n = len(ph)
    for i in range(len(toksv) - n + 1):
        ok = True
        for j in range(n):
            if _norm(toksv[i + j]) != ph[j]:
                ok = False; break
        if ok:
            return ' '.join(toksv[i:i + n])
    # fuzzy fallback: best sliding window
    vn = ["".join(_norm(t)) for t in toksv]
    pn = " ".join("".join(p) for p in ph)
    best, bi = 0.0, None
    for i in range(len(vn) - n + 1):
        r = difflib.SequenceMatcher(None, pn, " ".join(vn[i:i+n])).ratio()
        if r > best:
            best, bi = r, i
    if best >= 0.87:
        print(f"AUTO-FIX ({best:.2f}) {b}:{c}:{v}: '{plain}' -> {' '.join(toksv[bi:bi+n])}")
        return ' '.join(toksv[bi:bi+n])
    raise ValueError(f'NOT FOUND in {b}:{c}:{v}: "{plain}"\n verse-normalized: {" ".join(vn)}')

def expand(text):
    def repl(m):
        args = [a.strip() for a in m.group(1).split('|')]
        b = int(args[0]); c = int(args[1]); v = int(args[2])
        return resolve(b, c, v, args[3])
    return re.sub(r'\{\{([^}]+)\}\}', repl, text)
