"""Experimental real-linear incidence probe on five-, six-, seven-piece maps."""
from runpy import run_path
from pathlib import Path
import z3
from collections import defaultdict, Counter
import sys
remap=run_path(Path(__file__).with_name("switch-remap.py"))
def solve(fs):
    b,d,x=z3.Reals("b d x")
    parent_a=(240,90+d,120,180,120,270-d,120,90+d,120,270-d,120,90+d,240,90-d)
    parent_l=(b,1,x,2-x,1,b,b,1,1,b,b,1,1,b)
    s=z3.SolverFor('QF_LRA')
    s.set(timeout=7000)
    s.add(b>0,x>0,x<2,d>-90,d<90)
    pa={};pl={}
    for n in set(map(len,fs)):
        pa[n]=a=z3.Reals(' '.join(f'a{n}_{j}' for j in range(n)))
        pl[n]=l=z3.Reals(' '.join(f'l{n}_{j}' for j in range(n)))
        s.add(sum(a)==180*(n-2))
        for j in range(n):
            s.add(a[j]>0,a[j]<180,l[j]>0,l[j]<sum(l)-l[j])
            if n==5:
                s.add(a[j]+a[j-1]!=180)
                s.add(z3.Or(a[j]+a[j-2]!=180,z3.And(l[j]!=l[j-2],l[j-1]!=l[j-3])))
                s.add(z3.Or(a[j]+a[j-2]!=180,l[j]!=l[j-1],l[j-2]!=l[j-3],z3.And(a[j]!=90,a[j]!=120,a[j]!=60)))
            if n==6:
                s.add(z3.Or(a[j]+a[j-1]+a[j-2]!=360,l[j]!=l[j-3]))
                s.add(z3.Not(z3.And(*[z3.And(a[h]==120,l[h]==l[h-1]) for h in (j,j-2,j-4)])))
    regs=[];hits=set();at=defaultdict(list);ls={}
    for i,f in enumerate(fs):
        n=len(f)
        k=z3.Int('r'+str(i))
        a=z3.Reals(' '.join(f'z{i}_{j}' for j in range(n)))
        l=z3.Reals(' '.join(f'y{i}_{j}' for j in range(n)))
        def cond(t,h):
            return z3.And(*[a[j]==pa[n][(t+h*j)%n] for j in range(n)],*[l[j]==pl[n][(t+h*j-(h<0))%n] for j in range(n)])
        row=[cond(t,h) for t in range(n) for h in (1,-1)] if n in hits else [cond(0,1)]
        regs.append(row)
        s.add(z3.Or(*row))
        hits.add(n)
        for j,p in enumerate(f):
            v=f[(j+1)%n]
            at[p].append(a[j])
            if p<14 and v==(p+1)%14:
                s.add(l[j]==parent_l[p])
            elif (v,p) in ls:
                s.add(l[j]==ls[v,p])
            else:ls[p,v]=l[j]
    for p,w in at.items():
        s.add(sum(w)==(parent_a[p] if p<14 else 360))
    ans=s.check()
    while ans==z3.sat:
        m=s.model()
        print(fs,'SAT',list(map(m.eval,(b,d,x))),[[*map(m.eval,pa[n]),'/',*map(m.eval,pl[n])] for n in pa],[[j for j,z in enumerate(row) if z3.is_true(m.eval(z))]for row in regs],flush=True)
        s.add(z3.Not(z3.And(*[next(z for z in row if z3.is_true(m.eval(z))) for row in regs])))
        ans=s.check()
    return str(ans)

if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        c=Counter()
        for k in range(1,n):
            for q in range(6,n+4):
                for f in remap["maps"](k,n-k,q):
                    a=solve(f)
                    c[a]+=1
                    print(n,sum(c.values()),a,flush=True)
        print(n,c,flush=True)
