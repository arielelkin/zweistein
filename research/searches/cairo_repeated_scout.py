import z3
def tryglue(obj,copies):
    F,A,N,P,M,labels=obj
    S=z3.Solver()
    states=[(i,r) for i in range(len(F)) for r in range(copies)]
    active={z:z3.Bool(str(z)) for z in states}
    S.add(z3.Or(list(active.values())))
    choices={}
    for i,r in states:
        if r:S.add(z3.Implies(active[i,r],active[i,r-1]))
        for x in F[i]:
            opts={}
            for y in sorted(M[x]):
                for s in range(copies):
                    name=str(sorted(((x,r),(y,s))))
                    opts[y,s]=z3.Bool(name)
            choices[x,r]=opts
            S.add(z3.PbEq([(z3.Not(active[i,r]),1)]+[(v,1) for v in opts.values()],1))
    for attempt in range(100):
        if S.check()!=z3.sat:return
        m=S.model()
        B={u:v for u in choices for v,b in choices[u].items() if m.eval(b)}
        ok=True
        for start in B:
            path=[];z=start;total=0
            while total<360:
                t=B[z]
                path.append(choices[z][t]);total+=A[z[0]]
                z=N[t[0]],t[1]
            if z!=start or total!=360:
                S.add(z3.Not(z3.And(path)));ok=False
        if ok:return B
