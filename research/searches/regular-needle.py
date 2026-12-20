"""Regular pentagon with arbitrary equilateral pentagon. Exact angular coverage."""
from itertools import combinations, combinations_with_replacement, product
import sympy as sp
import z3


def elementary():
    # Order implications independent of magnitudes.
    def sign(x):return int(x>0)-int(x<0)
    for a in product(range(5),repeat=5):
        if a[0]!=min(a) or a[1]>a[4]:continue
        if all(sign(a[i]-a[(i+2)%5])==sign(a[(i+3)%5]-a[(i+4)%5]) for i in range(5)):
            assert a[0]<=a[3]<=a[2]<=a[1]<=a[4]
    # The three-vector and two-vector squared lengths must agree.
    x=sp.Symbol("x")
    def c(d):
        assert d%6==0
        return x**((d//6)%60)+x**((-d//6)%60)
    for A in [48,78]:
        diff=1-c(A)-c(204-A)+c(204)+c(84)
        assert sp.rem(diff,sp.cyclotomic_poly(60,x),x)!=0


def geometry(s,a,v,sharp,common):
    s.add(sum(a)==540,sum(v)==0,z3.Or([x!=0 for x in v]))
    s.add(a[0]<=a[3],a[3]<=a[2],a[2]<=a[1],a[1]<=a[4])
    for i,x in enumerate(a):
        s.add(x>28,x<180)
        s.add(x+2*a[i-1]>180,x+2*a[(i+1)%5]>180)
        s.add((x>60)==(a[(i+2)%5]+a[(i+3)%5]>180))
    for i,j in combinations(range(5),2):s.add(a[i]+a[j]!=180)
    s.add(a[0]<60 if sharp else a[0]>60)
    for x in a[1:]:s.add(x>60)
    if sharp:s.add(a[1]>120,a[4]>120)
    for i in range(5):
        d=a[i]-a[(i+2)%5]
        f=a[(i+3)%5]-a[(i+4)%5]
        if sharp and i==4:d,f=f,d
        s.add(z3.Or(z3.And(d==0,f==0),z3.And(d>0,f>d),z3.And(d<0,f<d)))
        for hand in (1,-1):
            A,B,C,D,E=[a[(i+hand*j)%5] for j in range(5)]
            s.add(z3.Or(E!=144,B+C!=252))
            s.add(z3.Or(B!=144,A+D!=144,C+E!=252))
            s.add(z3.Or(D!=84,A+B!=204,z3.And(A!=48,A!=78)))
    if common:
        # Exclude the explicitly realized four-face cell.
        s.add(z3.Or(a[0]!=36,a[1]+a[2]!=252,a[3]+a[4]!=252))


def stars(sharp,total):
    lower=[28,120,60,60,120,108] if sharp else [60,60,60,60,60,108]
    for k in range(3 if total==360 else 2,1+(total-1)//min(lower)):
        for t in combinations_with_replacement(range(6),k):
            if sum(lower[i] for i in t)>=total:continue
            yield t


def endpoints(s,full):
    used={t:z3.Bool("used%d"%j) for j,t in enumerate(full)}
    for t,b in used.items():s.add(b==(full[t]>0))
    meet={(i,j):z3.Bool("ray%d_%d"%(i,j)) for i in range(6) for j in range(i,6)}
    for (i,j),val in meet.items():
        s.add(val==z3.Or([used[t] for t in full if i in t and j in t
                          and (i!=j or t.count(i)>1)]))

    def jump(i,d):return (i+d)%5 if i!=5 else 5
    def can(i,j,d):
        return z3.Or([meet[tuple(sorted((jump(i,d),jump(j,e))))] for e in (-1,1)])

    for t,b in used.items():
        for i in set(t):
            r=list(t)
            r.remove(i)
            options=[z3.And(can(i,j,1),can(i,k,-1)) for j in set(r) for k in set(r)
                     if j!=k or r.count(j)>1]
            s.add(z3.Implies(b,z3.Or(options)))


def check(sharp,common):
    s=z3.Solver()
    a=z3.Reals('p0 p1 p2 p3 p4')
    v=z3.Reals('d0 d1 d2 d3 d4')
    geometry(s,a,v,sharp,common)
    a+=[z3.RealVal(108)]
    v+=[z3.RealVal(0)]
    R=z3.Real('rp')
    s.add(R>0)
    def variables(total):
        terms={}
        for t in stars(sharp,total):
            w=z3.Real('w%d_%d'%(total,len(terms)))
            terms[t]=w
            s.add(w>=0,z3.Implies(w>0,z3.And(sum(a[i] for i in t)==total,
                                              sum(v[i] for i in t)==0)))
        return terms
    full=variables(360)
    half={} if common else variables(180)
    for i in range(6):
        s.add(sum(t.count(i)*w for part in [full,half] for t,w in part.items()
                  if i in t)==(1 if i<5 else 5*R))
    if common:endpoints(s,full)
    else:
        s.add(sum((1 if 5 in t else 2)*w for t,w in half.items())>=
              2*sum(w for t,w in full.items() if 5 in t))
    status=s.check()
    print('sharp',sharp,'common',common,len(full),len(half),status,flush=True)
    assert status==z3.unsat


if __name__=='__main__':
    elementary()
    for sharp,common in product((False,True),repeat=2):check(sharp,common)
