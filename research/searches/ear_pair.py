"""Seven-child ear gate for two genuine pentagons."""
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
# A parent, two-corner ear with first exposed B or arbitrary A.
faces=["01brg","fgruz","bcvur","c2dwv","e4fzx","d3exw","uvwxz"]
boundary="01bc2d3e4fg"
def edge(w,i):
    return l[side(w,i)]
stats=Counter()
out=[]
def visit(rows):
    i=len(rows)
    face=faces[i]
    for w in ([maps(1)[0]]+maps(0) if not rows else (children if any(r[0]>=5 for r in rows) else maps(0)+[maps(1)[0]])):
        rs=rows+[w]
        stars={}
        edges={}
        cons=[]
        for f,r in zip(faces,rs):
            for j,k in enumerate(f):
                stars.setdefault(k,[]).append(a[r[j]])
                pair=k+f[(j+1)%5]
                edges[pair]=edge(r,j)
                if pair[::-1] in edges: cons.append(edges[pair]==edges[pair[::-1]])
        for k,ang in stars.items():
            if k not in "".join(faces[i+1:]):
                cons.append(sum(ang)==(a[int(k)] if k.isdigit() else 1 if k in boundary else 2))
        for j,s in enumerate(["01","1bc2","2d3","3e4","4fg0"]):
            units=[edges.get(x+y) for x,y in zip(s,s[1:])]
            if all(x is not None for x in units):
                cons.append(5*sum(units)>13*l[j])
        S.push()
        S.add(*cons)
        v=S.check()
        assert v!=z.unknown
        if v==z.sat:
            stats[i]+=1
            if len(rs)<len(faces): visit(rs)
            else: out.append(rs)
        S.pop()
        if not i: print(w,stats,len(out),flush=True)
visit([])
print(Counter(sum(w[0]>=5 for w in row) for row in out))
with open("research/certificates/ear-pair.json","w") as f: json.dump(out,f)
