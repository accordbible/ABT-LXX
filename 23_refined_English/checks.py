"""Automatic checks on refined text. usage: checks.py REFINED_JSON [OUT_PROBLEMS_JSON]
REFINED_JSON: {id: refined text}. Prints counts and writes {id: [problems]}."""
import json, re, sys, collections
T = {}
for l in open('work/refine_tasks.jsonl'):
    t = json.loads(l); T[t['id']] = t
R = json.load(open(sys.argv[1]))
TOK = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
NUMW = set("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred hundreds thousand thousands ten-thousand myriad first second third fourth fifth sixth seventh eighth ninth tenth twelfth half twice thrice both".split())
NUMW |= {w for w in "seventh eleventh twelfth thirteenth fourteenth fifteenth twentieth thirtieth fortieth fiftieth hundredth thousandth".split()}
NEG = {'not', 'no', 'never', 'nor', 'neither', 'none', 'nothing', 'nobody', 'nowhere', "don't", "doesn't", "didn't", "won't", "can't", "cannot", "isn't", "wasn't", "aren't", "weren't", "wouldn't", "couldn't", "shouldn't", "haven't", "hasn't", "hadn't", "mustn't", 'without'}
SENT_START = re.compile(r'(?:^|[.!?"\u201c]\s+|[:;]\s+")')
def caps(s):
    toks = []; 
    for m in TOK.finditer(s):
        w = m.group()
        if not w[0].isupper() or w in ('I', 'A', 'And', 'But', 'The'): continue
        before = s[:m.start()].rstrip()
        if before == '' or before[-1] in '.!?"“:;' or before.endswith(('.\u201d','."',"?\"")): continue   # sentence start: ignore
        toks.append(w.strip("'’").rstrip("'s").replace('’s', '').replace("'s", ''))
    return toks
def words(s): return [w.lower() for w in TOK.findall(s)]
probs = {}; stats = collections.Counter()
for i, t in T.items():
    L = t['literal']; r = R.get(i)
    p = []
    if r is None or not r.strip(): probs[i] = ['missing']; stats['missing'] += 1; continue
    if re.search(r'[\n\t*#_`]|<|>', r): p.append('markup or control characters')
    wl, wr = len(words(L)), len(words(r))
    if wl >= 4 and (wr < 0.5 * wl or wr > 1.6 * wl): p.append(f'length ratio {wr}/{wl}')
    # names
    lw = {w.lower() for w in words(r)}
    missing = [n for n in caps(L) if n.lower() not in lw and n.lower() not in {x.lower() for x in caps(r)} and n.lower().rstrip('s') not in lw]
    if missing: p.append('names missing: ' + ', '.join(sorted(set(missing))[:6]))
    # numbers
    nl = collections.Counter(w for w in words(L) if w in NUMW or w.isdigit()); nr = collections.Counter(w for w in words(r) if w in NUMW or w.isdigit())
    gone = [w for w in nl if nl[w] > nr[w] and w not in ('both', 'half', 'twice', 'thrice', 'one') and not (w == 'two' and nr.get('both')) and not (w == 'twice' and nr.get('two'))]
    if gone: p.append('numbers dropped: ' + ', '.join(gone))
    extra = [w for w in nr if nr[w] > nl[w] and w not in ('one', 'first', 'second', 'both', 'half') and not nl]
    # negations
    ngl = sum(1 for w in words(L) if w in NEG and w != 'without'); ngr = sum(1 for w in words(r) if w in NEG and w != 'without')
    if ngl and not ngr: p.append('negation lost')
    if ngr and not ngl: p.append('negation added')
    if re.search(r'\bshall not\b', L) and re.search(r'\bwill not\b', r) and not re.search(r'\b(must not|do not|never|shall not|cannot)\b', r): p.append('prohibition weakened (will not)')
    if re.search(r'\b(Behold|LORD|Yahweh|Verily|Thee|Thou|Thy)\b', r): p.append('archaic or Hebrew-form word')
    if re.search(r'\bin (your|his|her|their|my|our) own eyes\b', r) and not re.search(r'\bin (your|his|her|their|my|our) own eyes\b', L): p.append('idiom added: in own eyes (check Greek)')
    if p: probs[i] = p
    stats['checked'] += 1
# quotes per chapter parity
byc = collections.defaultdict(lambda: [0, 0])
for i, t in T.items():
    k = (i.split('|')[0], t['book'], t['chapter'])
    byc[k][0] += T[i]['literal'].count('"'); byc[k][1] += (R.get(i) or '').count('"')
badq = [k for k, (a, b) in byc.items() if a % 2 != b % 2]
for k in badq:
    stats['chapter_quote_parity'] += 1
print(dict(stats), 'verses with problems:', len(probs), '| chapters with quote parity mismatch:', len(badq))
print(collections.Counter(x.split(':')[0].split(' ')[0] for v in probs.values() for x in v).most_common(12))
json.dump({'verse_problems': probs, 'quote_chapters': [list(k) for k in badq]}, open(sys.argv[2] if len(sys.argv) > 2 else 'work/problems.json', 'w'), ensure_ascii=False)
