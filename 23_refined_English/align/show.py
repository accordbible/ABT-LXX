import sys,json,random; sys.path.insert(0,'.')
from state import *
T=load_tasks(); S=load_state()
def render(t,own):
    g={x[0]:x for x in t['greek']}; m={}
    for tok,o in zip(t['tokens'],own): m.setdefault(o,[]).append(tok)
    return ' | '.join(f"{g[k][2]}={' '.join(v)}" for k,v in sorted(m.items()))
def show(i):
    t=T[i]; print(i); print(' OLD:',render(t,t['cur'])); print(' NEW:',render(t,S.get(i,t['cur']))); print()
if __name__=='__main__':
    random.seed(int(sys.argv[1])); ids=random.sample(sorted(S),int(sys.argv[2]))
    for i in ids: show(i)
