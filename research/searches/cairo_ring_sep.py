from cairo_ring_adjacent import *
import z3
def solve(obj):
    F,A,N,P,M,labels=obj
    rings=refine(obj)
    S=z3.Solver()
    use=[z3.Bool('r%d'%i) for i in range(len(rings))]
    S.add(z3.Or(use))
    groups=defaultdict(list)
    for i,(f,r) in enumerate(rings):
        b=dict(zip(f,r))
        for x,y in b.items():
            t=b[P[x]];u=N[b[N[x]]]
            if A[x]+A[t]+A[N[y]]==270:t=None
            if A[N[x]]+A[y]+A[u]==270:u=None
            groups[x,y,t,u].append(i)
    B={}
    for (x,y,t,u),I in groups.items():
        for i in I:
            for j in groups[y,x,u,t]:
                B[i,x,j,y]=z3.Bool(str(sorted(((i,x),(j,y)))))
            S.add(z3.PbEq([(z3.Not(use[i]),1)]+[(B[i,x,j,y],1) for j in groups[y,x,u,t]],1))
    print('variables',len(B))
    for cap in (4,8,12,16,24,32):
        S.push();S.add(z3.PbLe([(v,1) for v in use],cap))
        for attempt in range(100):
            res=S.check()
            if res!=z3.sat:break
            m=S.model()
            links={(i,x):(j,y) for (i,x,j,y),v in B.items() if m.eval(v)}
            ok=True
            for z in links:
                path=[];total=0
                i,x=z
                while total<360:
                    total+=A[x]
                    j,y=links[i,x]
                    path.append(B[i,x,j,y]);i,x=j,N[y]
                if total!=360 or (i,x)!=z:
                    S.add(z3.Not(z3.And(path)));ok=False
            if ok:return rings,[(i,x,j,y) for (i,x),(j,y) in links.items()]
        S.pop()
        print('cap',cap,res,attempt,flush=True)
if __name__=='__main__':
    for file in sorted(Path('research/certificates').glob('partial-contact-cairo-first-corona-separated*.json')):
        obj=run(json.loads(file.read_text()))
        ans=solve(obj)
        if ans:print('FOUND',len(ans[1]))
