"""Pentagon A inflated by lambda>2, ring with at least one B."""
import z3 as z
from collections import Counter
import json
a=z.Reals(" ".join("a%d"%i for i in range(10)))
l=z.Reals(" ".join("l%d"%i for i in range(10)))
def maps(t):
    return [tuple(5*t+(k+j*s)%5 for j in range(5)) for k in range(5) for s in (1,-1)]
def side(w,i):
    x,y=w[i],w[(i+1)%5]
    return x if (y-x)%5==1 else y
S=z.Solver()
for t in range(2):
    w=maps(t)[0]
    S.add(sum(a[j] for j in w)==3)
    for i,j in enumerate(w):
        S.add(a[j]>0,a[j]<1,a[j]+a[w[i-1]]!=1,l[j]>0,2*l[j]<sum(l[k] for k in w))
children=maps(0)+maps(1)
def join(i,p,q,C):
    return [a[p[1]]+a[q[4]]==1,l[side(p,1)]==l[side(q,3)],
            a[p[2]]+a[q[3]]+a[C[(i+1)%5]]==2,
            l[side(p,0)]+l[side(q,4)]>2*l[i]]
out=[]
stats=Counter()
def branch(C,r):
    i=len(r)
    for w in children if i else [maps(1)[0]]:
        S.push()
        S.add(a[w[0]]==a[i],l[side(w,2)]==l[side(C,i)])
        if i: S.add(*join(i-1,r[-1],w,C))
        if i==4: S.add(*join(4,w,r[0],C))
        v=S.check()
        assert v!=z.unknown
        if v==z.sat:
            stats[i]+=1
            if i<4: branch(C,r+[w])
            else: out.append([C]+r+[w])
        S.pop()
for C in children:
    branch(C,[])
    print(C,stats,len(out),flush=True)
print(Counter(sum(w[0]>=5 for w in row) for row in out))
with open("research/certificates/wheel-pair.json","w") as f: json.dump(out,f)
