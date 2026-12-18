"""Chord interpolation on the full turn polytope."""
from unit_census_terminal import ROOT,decode,code
from unit_census_places import cut,vertices
from unit_projection_metric import S,trig
from functools import lru_cache
from collections import Counter
import json,sys

@lru_cache(32768)
def frame(v,lo,hi):
    y=v[-1]
    h=[0]
    for i in range(lo+1,hi):
        h.append(h[-1]+3*y-v[i])
    n=len(h); total=sum(h)
    w=tuple((a*n-total)*S//(2*y*n) for a in h)
    t=[trig(a) for a in w]
    x,b=map(sum,zip(*t))
    return x,b,w

def excludes(U,lo,hi):
    T=[frame(v,lo,hi) for v,_ in U]
    x,y,f=zip(*T)
    side=[a for a in (x,y) if min(a)>1000 or max(a)<-1000]
    if not side: return False
    mid=tuple((min(z)+max(z))//2 for z in zip(*f))
    errs=[sum((abs(a-b)+1)**2 for a,b in zip(u,mid))*11//(20*S)+1001 for u in f]
    return any(all(abs(a)>b for a,b in zip(w,errs)) for w in side)

def prove(rows,d,depth,s):
    V=vertices((1,)*12,rows,d)
    assert V
    W=cut(V,d,[sum(v[:5])-3*v[-1] for v,m in V])
    def step(U,j):
        s['nodes']+=1
        if not U or any(not any(v[i] for v,m in U) for i in range(12)):
            s['flat']+=1
            return True
        if excludes(U,0,5): s['P']+=1; return True
        if excludes(U,5,12): s['Q']+=1; return True
        if j==depth: return False
        widths=[]
        for i in range(12):
            w=[v[i]*S//v[-1] for v,m in U]
            widths.append((max(w)-min(w),i,(max(w)+min(w))//2))
        h,i,x=max(widths)
        if h<3: return False
        vals=[S*v[i]-x*v[-1] for v,m in U]
        assert min(vals)<0<max(vals)
        bit=1<<(j+12)
        return step(cut(U,d-1,vals,bit),j+1) and step(cut(U,d-1,[-z for z in vals],bit),j+1)
    return step(W,0)

def terminal(k,d):
    return json.loads((ROOT/f'unit-terminal-{k}-{d}.json').read_text())[1]

def run(k,d,depth):
    s=Counter(); remaining=[]
    for t in terminal(k,d):
        if prove(decode(t),d,depth,s):
            s['exclude']+=1
        else:
            remaining.append(t)
    print(k,d,len(remaining),s,flush=True)
    return [s,remaining]

if __name__=='__main__':
    data={f'{k}-{d}':run(k,d,20) for k in range(5,13) for d in (3,4)}
    path=ROOT/'unit-census-shape.json'
    if '--write' in sys.argv: path.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
    assert data==json.loads(path.read_text())
