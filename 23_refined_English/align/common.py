"""Shared loaders for the alignment audit."""
import re, sqlite3, html, collections, os, pickle
D = '/home/eliran/dev/LXX-Rahlfs-1935/23_refined_English/build'
MORPH = f'{D}/morphologyLXX.sqlite'
EN_RE = re.compile(r'<en id="wl(\d+)">(.*?)</en>', re.S)
TOK = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
STOP = set("the a an and but or for nor so yet of to in on at by with from as is are was were be been being am it its his her their my your our us me him them you he she they we i this that these those who whom whose which not no shall will let may might can could would should do did does have has had if then than also".split())

def load_words():
    """-> list of dict rows ordered by WordID, and verse index"""
    db = sqlite3.connect(MORPH)
    rows = db.execute("select WordID,Book,Chapter,Verse,Word,Lexeme,MorphologyCode,Interlinear,Translation from morphology order by WordID").fetchall()
    return rows

def load_spans(path):
    """-> {(book,chapter,verse): [(wordid, text_unescaped), ...]} in English order"""
    db = sqlite3.connect(path)
    out = {}
    for b, c, v, s in db.execute("select Book,Chapter,Verse,Scripture from Verses"):
        out[(b, c, v)] = [(int(i), html.unescape(t)) for i, t in EN_RE.findall(s)]
    return out

def toks(s):
    return [t.lower() for t in TOK.findall(s or '')]

SEG = re.compile(r'<en id="wl(\d+)">(.*?)</en>', re.S)
def parse_verse(s):
    """Tagged verse string -> list of tokens [(token, ownerid or 0)], using the unescaped text."""
    out = []; pos = 0
    for m in SEG.finditer(s):
        for t in TOK.findall(html.unescape(s[pos:m.start()])): out.append((t, 0))
        for t in TOK.findall(html.unescape(m.group(2))): out.append((t, int(m.group(1))))
        pos = m.end()
    for t in TOK.findall(html.unescape(s[pos:])): out.append((t, 0))
    return out

def plain_and_tokens(s):
    """Strip tags -> unescaped plain text and token list [(start,end,tok,owner,segindex)] over that text."""
    plain = []; toks_ = []; pos = 0; cur = 0; seg = 0
    def add(text, owner):
        nonlocal cur, seg
        for m in TOK.finditer(text):
            toks_.append((cur + m.start(), cur + m.end(), m.group(), owner, seg))
        plain.append(text); cur += len(text); seg += 1
    for m in SEG.finditer(s):
        add(html.unescape(s[pos:m.start()]), 0)
        add(html.unescape(m.group(2)), int(m.group(1)))
        pos = m.end()
    add(html.unescape(s[pos:]), 0)
    return ''.join(plain), toks_

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;').replace("'", '&#x27;')

def rebuild(plain, tokens, owners):
    """Rebuild tagged string. Adjacent tokens with the same new owner share a tag when only
    whitespace separates them, or when they were in one original tag and neither changed."""
    out = []; last = 0; i = 0; n = len(tokens)
    def joined(a, b):
        if owners[a] != owners[b]: return False
        if plain[tokens[a][1]:tokens[b][0]].strip() == '': return True
        return (tokens[a][4] == tokens[b][4] and owners[a] == tokens[a][3] and owners[b] == tokens[b][3])
    while i < n:
        j = i
        while j + 1 < n and joined(j, j + 1): j += 1
        out.append(esc(plain[last:tokens[i][0]]))
        out.append(f'<en id="wl{owners[i]}">{esc(plain[tokens[i][0]:tokens[j][1]])}</en>')
        last = tokens[j][1]; i = j + 1
    out.append(esc(plain[last:]))
    return ''.join(out)
