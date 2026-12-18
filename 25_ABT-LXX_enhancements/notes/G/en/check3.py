import json, sys
sys.path.insert(0, '/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G/en')
from collections import Counter
auth = json.load(open('/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G/auth/3.json', encoding='utf-8'))
packet = {t['wid']: t for t in auth['terms']}
ns = {}
for fn in ('notes3_a.py', 'notes3_b.py', 'notes3_c.py', 'notes3_d.py'):
    scope = {}
    exec(compile(open('/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G/en/' + fn, encoding='utf-8').read(), fn, 'exec'), scope)
    for k, v in scope['NOTES'].items():
        ns.setdefault(k, []).append((fn, v))
dups = {k: v for k, v in ns.items() if len(v) > 1}
print('DUPLICATE KEYS:')
for k in sorted(dups):
    print(' ', k, [f for f, _ in dups[k]])
missing = [w for w in packet if w not in ns]
invalid = [k for k in ns if k not in packet]
print('INVALID KEYS (not in packet):', invalid)
print('MISSING packet wids:', len(missing))
for w in missing:
    t = packet[w]
    print('  %d %s %d:%d' % (w, t['lemma'], t['c'], t['v']))
