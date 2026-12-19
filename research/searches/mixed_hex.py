"""Six P ring around hexagonal Q center."""
from collections import Counter
import z3 as z
import json
def maps(n):
    return [tuple((k+j*s)%n for j in range(n)) for k in range(n) for s in (1,-1)]
def side(w,i):
    x,y=w[i],w[(i+1)%len(w)]
    return x if (y-x)%len(w)==1 else y
S=z.Solver()
a=z.Reals(" ".join("a%d"%i for i in range(5)))
l=z.Reals(" ".join("l%d"%i for i in range(5)))
S.add(sum(a)==3)
for j in range(5):
    S.add(a[j]>0,a[j]<1,a[j]+a[(j+1)%5]!=1,l[j]>0,2*l[j]<sum(l))
stats=Counter()
out=[]
def visit(r):
    for w in maps(5):
        S.push()
        p=r[-1]
        S.add(a[p[1]]+a[w[4]]==1,l[side(p,1)]==l[side(w,3)])
        rows=r+[w]
        if len(rows)==6:
            S.add(a[w[1]]+a[4]==1,l[side(w,1)]==l[3],sum(a[t[0]] for t in rows)==4)
        v=S.check()
        assert v!=z.unknown
        if v==z.sat:
            stats[len(rows)]+=1
            if len(rows)<6: visit(rows)
            else:
                for C in maps(6):
                    S.push()
                    for i,p in enumerate(rows):
                        q=rows[(i+1)%6]
                        S.add(a[p[2]]+a[q[3]]+a[rows[C[(i+1)%6]][0]]==2)
                        t=rows[next(j for j in range(6) if side(C,j)==i)]
                        S.add(5*(l[side(p,0)]+l[side(q,4)])>13*l[side(t,2)])
                    v=S.check()
                    assert v!=z.unknown
                    if v==z.sat: out.append([C]+rows)
                    S.pop()
        S.pop()
visit([maps(5)[0]])
print(stats,len(out),out[:1])
with open("research/certificates/mixed-hex.json","w") as f: json.dump(out,f)
