"""Cross-grid refinement with strict triple and quadruple junctions."""
import itertools as it
from collections import Counter
def words(h,n,lo):
    cap=2*h-lo
    for a in range((2*h+2)//3,h):
        for b in range(a,min(h,cap-a+1)):
            for out in it.product(range(lo,h),repeat=n-3):
                x=h*(n-2)-a-b-sum(out)
                if x<lo or x>=h:continue
                w=(a,)+out+(x,b)
                if a==b and w>w[::-1]:continue
                if any(h-y in w for y in w):continue
                yield w
def scan(h,stats,source=True):
    lo=h//3+1
    pp=list(words(h,5,lo))
    qq=list(words(h,6,lo))
    print(h,len(pp),len(qq))
    for p in pp:
        P=p[1:-1]
        bad=set(h-y for y in p)
        def pair(a,b,T,U):
            return a in T and b in U
        for q in qq:
            stats['pairs']+=1
            if not bad.isdisjoint(q):continue
            Q=q[1:-1]
            def hom(w,t):
                return 2*h-w[0]-w[-1] in t or (2*h-2*w[0] in t and 2*h-2*w[-1] in t)
            if not (hom(p,Q) and hom(q,P)):continue
            if not any(pair(2*h-p[0]-v[0],2*h-p[-1]-v[-1],t,u) for v in (q,q[::-1]) for t,u in ((P,Q),(Q,P))):continue
            stats['motifs']+=1
            S=set(P+Q)
            full={2*h-sum(z) for d in (2,3) for z in it.combinations_with_replacement(S,d)}
            gaps={2*h-x-y for x in (p[0],p[-1],q[0],q[-1]) for y in (p[0],p[-1],q[0],q[-1])}
            if source and not S<=full|gaps:continue
            stats['ang']+=1
            yield p,q
