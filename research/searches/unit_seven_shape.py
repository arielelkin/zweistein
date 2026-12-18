"""Explore shape closure on survivors of the seven-row extreme-support test."""
from unit_seven import *
from unit_star_rank import G, change
from collections import defaultdict


def classes():
    data=json.loads(TARGET.read_text())['9']['passed']
    table=defaultdict(list)
    for t in data:
        raw=tuple(tuple(int(i,16) for i in s) for s in t)
        allowed=closure(span(raw))
        key=min(change(allowed,g) for g in G)
        table[key].append(t)
    return table


from sage.all import Polyhedron
from obtuse_four_oriented import NEXT, Vertices, union, peel


def bound_pi():
    def atan_bounds(x):
        a=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(10))
        return a,a+x**21/21
    a,b=atan_bounds(QQ(1)/5)
    c,d=atan_bounds(QQ(1)/239)
    hi=16*b-4*c
    lo=16*a-4*d
    assert 3<lo<hi<4
    return lo,hi


def trig(x):
    # Taylor to order 24 at 0, with common coordinate error.
    c=sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(13))
    s=sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(12))
    return c,s,abs(x)**25/factorial(25)


def check_shape(ts):
    lo,hi=bound_pi()
    approx=QQ(355)/113
    err_pi=max(abs(lo-approx),abs(hi-approx))
    # y_i is exterior turn / 90 degrees, in (0,1)
    eqns=[[-2]+[t.count(i) for i in range(12)] for t in ts]+[[-4]+[1]*5+[0]*7]
    P=Polyhedron(eqns=eqns,ieqs=[[0]+list(row) for row in matrix.identity(QQ,12)]+[[1]+list(-row) for row in matrix.identity(QQ,12)])
    assert P.dim()==4
    stats=Counter()
    def proves_empty(V):
        stats['nodes']+=1
        for seq in [range(5),range(5,12)]:
            # subtract average phase, enclose linear approximation on all vertices
            def coords(v):
                h=[sum(v[j] for j in seq if j<=i) for i in seq]
                m=sum(h)/len(seq)
                return [a-m for a in h]
            phases=[coords(v) for v in V]
            mid=[(max(s)+min(s))*approx/4 for s in zip(*phases)]
            cs,sn,errors=zip(*(trig(x) for x in mid))
            c0,s0=sum(cs),sum(sn)
            forms=[]
            for h in phases:
                delta=[x*approx/2-m for x,m in zip(h,mid)]
                err=sum(x*x for x in delta)/2
                err+=sum(e*(1+abs(x)) for x,e in zip(delta,errors))
                err+=sum(map(abs,h))*err_pi/2
                c=c0-sum(x*a for x,a in zip(delta,sn))
                s=s0+sum(x*a for x,a in zip(delta,cs))
                forms.append((c,s,err))
            if any(all(t[i]*sign>t[2] for t in forms) for sign in (-1,1) for i in (0,1)):
                stats['P' if len(seq)==5 else 'Q']+=1
                return True
        return False

    def split(B,depth):
        V=[v.vector() for v in B.vertices()]
        if proves_empty(V):
            return True
        if depth>=60:
            print('not excluded',V[0])
            return False
        width,i,m=max((max(t)-min(t),j,(max(t)+min(t))/2) for j,t in enumerate(zip(*V)))
        children=[[],[]]
        for v in V:
            if v[i]<=m: children[0].append(v)
            if v[i]>=m: children[1].append(v)
        for a,b in B.bounded_edges():
            a,b=a.vector(),b.vector()
            if (a[i]-m)*(b[i]-m)<0:
                u=a+(b-a)*((m-a[i])/(b[i]-a[i]))
                for child in children:
                    child.append(u)
        for child in children:
            if not split(Polyhedron(vertices=child),depth+1):
                return False
        return True
    ok=split(P,0)
    print(ok,stats,flush=True)
    return ok



def verify_cases():
    data=json.loads(TARGET.read_text())
    assert all(not data[k]['passed'] for k in ('3','6'))
    records=[(len(w.split('.')[0]),quotient(w)) for w in data['quotients']]
    V=Vertices('0'*12)
    total=Counter()
    for i,(ts,reps) in enumerate(classes().items()):
        bad_shape=False
        for rep in reps:
            raw=tuple(tuple(int(i,16) for i in t) for t in rep)
            legal=closure(span(raw))
            sizes=[n for n,stars in records if stars<=set(legal)]
            if sizes and min(sizes)<=8:
                total[min(sizes)]+=1
                continue
            if sizes:
                if not bad_shape:
                    print('shape',i,len(reps),ts,flush=True)
                    assert check_shape(ts)
                    bad_shape=True
                total['closure']+=1
                continue
            m=V.prune(union(V.eq[t] for t in legal))
            rings=list(peel(V.crowns(m)))[-1]
            present={tuple(sorted(x%12 for x in (a,b,NEXT[d])))
                     for r in rings if len(r)==5 for a,b,d,e in r}
            assert any(t[0]<5 and t not in present for t in raw)
            total['crowns']+=1
    print(total)
    assert sum(total.values())==954


if __name__=='__main__':
    verify_cases()
