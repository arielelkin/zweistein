from pentagon_high_stars import *
from itertools import product
from collections import Counter

def opposite(e,n):
    (i,h),(j,g)=e
    v=(((j-g)%4,g),((i+h)%4,h))
    return min(v,rev(v))

def rings(w,n):
    def canonical(t):
        return min(r[i:]+r[:i] for r in (t,rev(t)) for i in range(len(r)))
    def search(row,first,last):
        if len(row)==n:
            if last==first:yield canonical(row)
            return
        for i in range(4):
            for d in [1,-1]:
                a,b=(w[i-1],w[i]) if d==1 else (w[i],w[i-1])
                if row and last!=a:continue
                yield from search(row+((i,d),),first if row else a,b)
    return {t for t in search((),-1,-1) if amount(t).count(0) in (0,2)}

def probe(w):
    s=z3.Solver()
    a=z3.Reals('p0 p1 p2 p3 p4')
    for i,y in enumerate(a):s.add(0<y,y<1,y+a[i-1]!=1)
    s.add(sum(a)==3)
    vtx=[a[0]+a[4]-1,a[1],a[2],a[3]]
    for i in range(5):
        cycle=list(w)+[9]
        j,k,l,r,h=[(i+x)%5 for x in range(5)]
        if cycle[j]==cycle[h] and cycle[k]!=cycle[r]:
            s.add(z3.Or(a[k]!=a[h],a[l]!=a[r]))
        if cycle[j]==cycle[l]:
            s.add(a[j]+a[l]!=1,a[k]+a[r]!=1)
    t3=rings(w,3)
    t4=rings(w,4)
    V={t:z3.Real('v%d'%n) for n,t in enumerate(sorted(t3|t4))}
    rays=defaultdict(list)
    for t,v in V.items():
        s.add(v>=0,z3.Implies(v>0,sum(vtx[i] for i,d in t)==2))
        for e in arcs(t):rays[e].append(v)
    print(w,len(t3),len(t4),len(rays),sorted(set(map(amount,t3))))
    hi=z3.Real('hi')
    s.add(hi>0,sum(V.values())+hi==1)
    hv=z3.Reals('h0 h1 h2 h3')
    high=defaultdict(list)
    for i,y in enumerate(hv):
        s.add(y>=0,y+sum(amount(t).count(i)*v for t,v in V.items())==1)
    s.add(hv[0]>0,sum(hv)>=5*hi)
    for i,j,d,g in product(range(4),range(4),(1,-1),(1,-1)):
        if w[i if d==1 else i-1]==w[j-1 if g==1 else j]:
            e=((i,d),(j,g));rays[min(e,rev(e))]
    for j,e in enumerate(sorted(rays)):
        v=z3.Real('r%d'%j)
        s.add(v>=0)
        rays[e].append(v)
        for (i,d),m in zip(e,(1,-1)):high[i,d*m].append(v)
    for e in rays:
        s.add(sum(rays[e])==sum(rays[opposite(e,4)]))
    for (i,d),l in high.items():s.add(sum(l)==hv[i])
    for n in range(6):
        result=s.check()
        if result!=z3.sat:
            print(w,n,result);return
        m=s.model()
        supp=[t for t,q in V.items() if m[q].as_fraction()]
        print(' '.join(str(m[y]) for y in a),'high',[str(m[y]) for y in hv],[(''.join(map(str,amount(t))),str(m[V[t]])) for t in supp])
        s.add(z3.Or([sum(vtx[i] for i,d in t)!=2 for t in supp]))
if __name__=='__main__':
    import sys
    for w in sys.argv[1:]:probe(tuple(map(int,w)))
