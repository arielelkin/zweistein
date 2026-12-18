"""A2 continuous feasibility attempt."""
import z3 as z
import itertools as it
from a2_seam_exchange import *
def tryit(depth, extra=True):
    pp,cells,stars=scaffold(depth)
    s=z.SolverFor('QF_LRA')
    X=z.Reals('p a b c r q d e f g t')
    p,q=X[:5],X[5:]
    P,Q=p[1:-1],q[1:-1]
    pool=P+Q
    for i,w in enumerate((p,q)):
        s.add(sum(w)==36+12*i,w[0]<=w[-1],w[0]>=8)
        for x in w:s.add(5<=x,x<=11)
    def fill(t,arr=pool):return z.Or([t==a for a in arr])
    def motifs(a,b,c,d):
        return z.Or([z.And(fill(24-a[0]-v[0],c),fill(24-a[-1]-v[-1],d)) for v in (b,b[::-1])])
    s.add(motifs(p,p,Q,Q),motifs(q,q,P,P),z.Or(motifs(p,q,P,Q),motifs(p,q,Q,P)))
    # signed arc slots paired at shared arcs
    arc={}
    js=defaultdict(list)
    for i,(indices,nbrs) in cells.items():
        d=len(nbrs)
        opts=SPEC[d]
        choices=[z.Bool(f'f{i}_{k}') for k in range(len(opts))]
        s.add(z.Or(choices))
        loc=[]
        for k,j in enumerate(nbrs):
            u,v,t=z.Reals(f'u{i}_{k} v{i}_{k} t{i}_{k}')
            if (j,i) in arc:
                x,y=arc[j,i]
                s.add(u==-y,v==-x)
            arc[i,j]=u,v
            js[corners(pp[i])[indices[k]]].append(t)
            loc.append((u,v,t))
        for k in range(d):
            def values(a):
                A=a[0][0]
                gaps=[(t if len(t)==2 else (t[0],)) for t in a[1:]]
                if len(gaps)==1:gaps=[gaps[0],()] if i< nbrs[k] else [(),gaps[0]]
                elif not gaps:gaps=[(),()]
                return gaps+[A]
            for r,var in enumerate(loc[k]):
                cmp=defaultdict(list)
                for opt,(_,_,arcs) in zip(choices,opts):
                    cmp[values(arcs[k])[r]].append(opt)
                for key,bitset in cmp.items():
                    val=X[key] if r==2 else (0 if not key else -X[key[0]] if len(key)==1 else 24-X[key[0]]-X[key[1]])
                    s.add(z.Implies(z.Or(bitset),var==val))
                    if r<2 and len(key)==2:
                        s.add(z.Implies(z.Or(bitset),fill(val)))
    for point,sub in js.items():
        for k in range(len(stars[point])-len(sub)):
            u=z.FreshReal()
            s.add(fill(u))
            sub.append(u)
        s.add(sum(sub)==24)
    print(depth,len(cells),len(s.assertions()))
    s.set(timeout=180000)
    out=s.check()
    print(out,s.statistics())
    if out==z.sat:print([s.model()[x] for x in X])
if __name__=='__main__':tryit(8)
