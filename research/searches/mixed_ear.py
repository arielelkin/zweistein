"""Angles only. Seven children, Q parent and one boundary Q child."""
from itertools import permutations
from collections import Counter
import z3 as z
def maps():
    return [tuple((k+j*s)%5 for j in range(5)) for k in range(5) for s in (1,-1)]
def trial(pos):
    faces=["01brg","fgruz","bcvur","c2dwv","e4fzx","d3exw"]
    center="uvwxz"
    boundary="bcdefg"
    S=z.Solver()
    a=z.Reals(" ".join("a%d"%i for i in range(10)))
    S.add(sum(a[:5])==3)
    for j in range(10):
        S.add(a[j]>0,a[j]<1)
        if j<5: S.add(a[j]+a[(j+1)%5]!=1)
    Q="".join(k for k in faces.pop(pos) if not k.isdigit())
    stars={k:[a[i]] for i,k in enumerate(center)}
    for j,k in enumerate(Q): stars.setdefault(k,[]).append(a[5+j])
    stats=Counter()
    out=[]
    def visit(fs,rows,stars,outer):
        face=max(fs,key=lambda f:sum(1 for k in f if len(stars.get(k,[]))==(1 if k in boundary else 2)))
        rest=[f for f in fs if f!=face]
        for w in maps():
            S.push()
            ns=stars.copy()
            no=outer.copy()
            for k,t in zip(face,w):
                if k.isdigit(): no.append(t)
                else:
                    ns[k]=stars.get(k,[])+[a[t]]
                    size=2 if k in boundary else 3
                    if len(ns[k])==size: S.add(sum(ns[k])==size-1)
            if not rest:
                assert len(no)==len(Q)
                S.add(z.Or(*[z.And(*[a[v]==a[t] for v,t in zip(no,perm)]) for perm in permutations(range(5,5+len(Q)))]))
            v=S.check()
            assert v!=z.unknown
            if v==z.sat:
                stats[len(rows)+1]+=1
                if rest: visit(rest,rows+[(face,w)],ns,no)
                else: out.append(rows+[(face,w)])
            S.pop()
    visit(faces,[],stars,[])
    print(pos,stats,len(out),out[:1],flush=True)
for pos in (0,1,3,5): trial(pos)
