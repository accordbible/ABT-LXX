"""Raw-string re-tagging of <en id="wlN">..</en> spans (works on Verses rows and on Bible chapter HTML)."""
import re
TOK = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
ENT = re.compile(r'&#?\w+;')
EN = re.compile(r'<en id="wl(\d+)">(.*?)</en>', re.S)

import html as _html
def unesc_map(text):
    """unescaped text + maps from unescaped index to raw start / raw end offsets"""
    u = []; rs = []; re_ = []; pos = 0
    for m in ENT.finditer(text):
        for k in range(pos, m.start()): u.append(text[k]); rs.append(k); re_.append(k + 1)
        d = _html.unescape(m.group())
        for ch in d: u.append(ch); rs.append(m.start()); re_.append(m.end())
        pos = m.end()
    for k in range(pos, len(text)): u.append(text[k]); rs.append(k); re_.append(k + 1)
    return ''.join(u), rs, re_

def analyse(s):
    """-> bare (en tags removed, other markup kept), tokens [(start,end,tok,owner,seg)] in bare."""
    bare = []; toks = []; cur = 0; pos = 0; seg = 0
    def put(text, owner, tagged):
        nonlocal cur, seg
        if tagged:
            u, rs, re_ = unesc_map(text)
            for m in TOK.finditer(u):
                a, e = rs[m.start()], re_[m.end() - 1]
                toks.append((cur + a, cur + e, text[a:e], owner, seg, cur, cur + len(text)))
            seg += 1
        bare.append(text); cur += len(text)
    for m in EN.finditer(s):
        put(s[pos:m.start()], 0, False)
        put(m.group(2), int(m.group(1)), True)
        pos = m.end()
    put(s[pos:], 0, False)
    return ''.join(bare), toks

def rebuild(bare, toks, owners):
    out = []; last = 0; i = 0; n = len(toks)
    def joined(a, b):
        if owners[a] != owners[b]: return False
        if bare[toks[a][1]:toks[b][0]].strip() == '': return True
        return toks[a][4] == toks[b][4] and owners[a] == toks[a][3] and owners[b] == toks[b][3]
    while i < n:
        j = i
        while j + 1 < n and joined(j, j + 1): j += 1
        a, e = toks[i][0], toks[j][1]
        # keep punctuation that sat inside the original tag at the edges, when untouched
        if owners[i] == toks[i][3] and (i == 0 or toks[i - 1][4] != toks[i][4]) and toks[i][5] >= last: a = toks[i][5]
        if owners[j] == toks[j][3] and (j == n - 1 or toks[j + 1][4] != toks[j][4]): e = toks[j][6]
        out.append(bare[last:a])
        out.append(f'<en id="wl{owners[i]}">{bare[a:e]}</en>')
        last = e; i = j + 1
    out.append(bare[last:])
    return ''.join(out)

def retag(s, owners):
    bare, toks = analyse(s)
    assert len(owners) == len(toks), (len(owners), len(toks))
    return rebuild(bare, toks, owners)
