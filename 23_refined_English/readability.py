import re
def syl(w):
    w=w.lower(); w=re.sub(r'[^a-z]','',w)
    if not w: return 0
    n=len(re.findall(r'[aeiouy]+',w))
    if w.endswith('e') and not w.endswith(('le','ee')) and n>1: n-=1
    return max(n,1)
def stats(text):
    sents=[s for s in re.split(r'(?<=[.!?])["\u201d\']*\s+',text) if re.search(r'[A-Za-z]',s)]
    words=re.findall(r"[A-Za-z]+(?:['’-][A-Za-z]+)*",text)
    if not words or not sents: return None
    s=sum(syl(w) for w in words); W=len(words); S=len(sents)
    fk=0.39*W/S+11.8*s/W-15.59; fre=206.835-1.015*W/S-84.6*s/W
    return {'words':W,'sentences':S,'wps':W/S,'fk_grade':fk,'reading_ease':fre}
