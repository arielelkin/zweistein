"""Check all 4140^2 tables at once, representing Z choices by bits."""
from itertools import product
from collections import Counter

def partitions(w=()):
    if len(w)==8:
        yield w
        return
    for i in range(max(w,default=-1)+2):
        yield from partitions(w+(i,))

P=list(partitions())
S=range(8)
ALL=(1<<len(P))-1
equal={(a,b):sum(1<<j for j,z in enumerate(P) if z[a^1]==z[b]) for a,b in product(S,repeat=2)}

def check(x):
    tri={(a,b,c):equal[a,c] for a,b,c in product(S,repeat=3)
        if a//4==b//4 and x[a^1]==x[b] and x[b^3]==x[c^2]}
    while True:
        tables=[{} for _ in range(3)]
        for t,s in tri.items():
            for i,tab in enumerate(tables):
                k=tuple(v^1 for j,v in enumerate(t) if i!=j)
                tab[k]=tab.get(k,0)|s
        new={}
        for (a,b,c),s in tri.items():
            v=s&tables[0].get((c,b),0)&tables[1].get((c,a),0)&tables[2].get((b,a),0)
            if v: new[a,b,c]=v
        if new==tri: break
        tri=new
    left=0
    for s in tri.values(): left|=s
    out=Counter({0:len(P)-left.bit_count()})
    for area in range(1,9):
        before=left.bit_count()
        for u in range(1,area+1):
            if area%u: continue
            n=area//u
            for b in range(u):
                if not left: break
                pending=[[] for _ in range(area)]
                # −D0,D1, and D2
                for y,i in product(range(n),range(u)):
                    for d,(dx,dy) in enumerate(((1,0),(0,1),(1,1))):
                        a=y*u+i
                        j=(y+dy)%n*u+(i+dx+b*((y+dy)//n))%u
                        pending[max(a,j)].append((a,j,d))
                w=[]
                def visit(i,s):
                    nonlocal left
                    if i==area:
                        left &= ~s
                        return
                    for k in S:
                        t=s&left
                        if not t: return
                        w.append(k)
                        for a,j,d in pending[i]:
                            l,h=w[a],w[j]
                            if d==2: t &= equal[l,h]
                            elif d==1:
                                if x[l^3]!=x[h^2]: t=0
                            elif l//4!=h//4 or x[l^1]!=x[h]: t=0
                            if not t: break
                        if t: visit(i+1,t)
                        w.pop()
                visit(0,left)
        out[area]+=before-left.bit_count()
        if not left: return out
    raise AssertionError(x)

stats=Counter()
for x in P: stats.update(check(x))
print(stats)
