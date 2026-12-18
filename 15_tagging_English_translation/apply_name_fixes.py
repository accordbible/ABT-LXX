#!/usr/bin/env python3
"""Apply ABT-LXX_name_issues.tsv to ABT-LXX.bible and ABT-LXX-a.bible.
Whole-word, case-sensitive replacement of text outside HTML tags in
Verses, VersesPlain, Bible and Notes (or, for 21_new_lxx_updates files, the
columns in TARGETS). Prints per-file change counts."""
import os, re, sqlite3, csv, collections, sys
rows=[r for r in csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ABT-LXX_name_issues.tsv'),encoding='utf8'),delimiter='\t')][1:]
mp={a:b for a,b in rows}
keys=sorted(mp,key=len,reverse=True)
pat=re.compile(r'(?<![\w-])('+'|'.join(map(re.escape,keys))+r')(?![\w-])')
tag=re.compile(r'(<[^>]*>)')
cnt=collections.Counter()
def fix(s):
    if not s: return s
    def sub(m):
        cnt[m.group(1)]+=1; return mp[m.group(1)]
    return ''.join(p if p.startswith('<') and p.endswith('>') else pat.sub(sub,p) for p in tag.split(s))
BIBLE=[('Verses','Scripture'),('VersesPlain','Scripture'),('Bible','Scripture'),('Notes','Note')]
TARGETS={
 'MorphologyLXX.lexicon':[('Lexicon','Definition')],   # English <ntgloss> only matches
 'morphologyLXX.sqlite':[('morphology',c) for c in ('Interlinear','Translation','Heading','HeadingEN')],
}
import os
for f in sys.argv[1:]:
    db=sqlite3.connect(f)
    for t,col in TARGETS.get(os.path.basename(f),BIBLE):
        for rid,s in db.execute(f'select rowid,{col} from {t}').fetchall():
            n=fix(s)
            if n!=s: db.execute(f'update {t} set {col}=? where rowid=?',(n,rid))
    db.commit(); db.close()
    print(f,sum(cnt.values()),'replacements'); 
    for k,v in cnt.most_common(): print(' ',k,'->',mp[k],v)
    cnt.clear()
