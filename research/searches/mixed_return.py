"""Angles only. Six children, Q parent and one Q child."""
from itertools import permutations
from collections import Counter
import z3 as z
def maps():
    return [tuple((k+j*s)%5 for j in range(5)) for k in range(5) for s in (1,-1)]
a=z.Reals(" ".join("a%d"%i for i in range(9)))
S=z.Solver()
S.add(sum(a[:5])==3)
for j in range(9):
    S.add(a[j]>0,a[j]<1)
    if j<5: S.add(a[j]+a[(j+1)%5]!=1)
stats=Counter()
out=[]
def visit(rows):
    i=len(rows)+1
    for w in maps():
        S.push()
        if i==1:
            S.add(a[5]+a[w[4]]==1,a[6]+a[w[3]]+a[1]==2)
        else:
            p=rows[-1]
            S.add(a[p[1]]+a[w[4]]==1,a[p[2]]+a[w[3]]+a[i]==2)
        if i==4:
            S.add(a[w[1]]+a[8]==1,a[w[2]]+a[7]+a[0]==2)
            S.add(z.Or(*[z.And(*[a[v[0]]==a[t] for v,t in zip(rows+[w],perm)]) for perm in permutations(range(5,9))]))
        v=S.check()
        assert v!=z.unknown
        if v==z.sat:
            stats[i]+=1
            if i<4: visit(rows+[w])
            else: out.append(rows+[w])
        S.pop()
visit([])
print(stats,len(out),out[:1])
