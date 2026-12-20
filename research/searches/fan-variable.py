"""Conditional cells and finite obstructions for variable pentagon roles."""
from itertools import product,combinations_with_replacement
from collections import defaultdict, Counter
import z3
from pentagon_six_lengths import check,search
import json
from pathlib import Path
from fan_vertex import board
from functools import lru_cache

def canon(w):
    return min(w[i:]+w[:i] for i in range(len(w)))

def solve(n,t1,t2,extra=None,third=None):
    q={3:6,4:4}[n]
    s=z3.Solver()
    a=[z3.Real(f'a{i}') for i in range(10)]
    e=[z3.Real(f'e{i}') for i in range(10)]
    for b in (0,5):
        s.add(sum(a[b:b+5])==3)
        for i in range(5):
            j,t,l,r,h=[b+(i+x)%5 for x in range(5)]
            s.add(z3.Implies(z3.And(e[h]==e[j],e[r]==e[t]),
                             (a[t]==a[h])==(a[l]==a[r])))
            s.add(a[j]>0,a[j]<1,a[j]+a[t]!=1)
            s.add(z3.Implies(e[j]==e[l],z3.And(a[j]+a[l]!=1,a[t]+a[r]!=1)))
            s.add(z3.Implies(z3.And(e[j]==e[h],e[t]==e[l],a[j]+a[l]==1),
                             z3.And(2*a[j]!=1,3*a[j]!=2,3*a[l]!=2)))
    if extra is not None:extra(s,a,e)
    roles=[]; edges=[]
    for b,t in ((0,t1),(5,t2)):
        choices=[(0,1)]+([] if t==0 else [(t,1)] if t<=2 else [(t-3,-1)])
        if third is not None and b==0:
            choices=[(k%5,1 if k<5 else -1) for k in (0,*third)]
        for f,d in choices:
            roles.append(tuple(b+(f+d*i)%5 for i in range(5)))
            edges.append(tuple(b+(f+d*i-(d<0))%5 for i in range(5)))
    pairs=defaultdict(list)
    stars=defaultdict(list)
    flow=defaultdict(list)
    R=range(len(roles))
    def add(v,u):
        t=tuple(sorted(u))
        stars[t].append(v)
    def link(d,i,j,v):
        flow[d,i,j].append(v)
    for d,k in enumerate((n,q)):
        for w in product(R,repeat=k):
            if w!=canon(w):continue
            v=z3.Bool('w'+str(d)+str(w))
            add(v,[roles[i][2*d] for i in w])
            for i,j in zip(w,w[1:]+w[:1]):
                link(d,i,j,v)
    for (i,j),(k,l) in combinations_with_replacement(product(R,repeat=2),2):
        v=z3.Bool('v'+str((i,j,k,l)))
        u=[]
        for x,y,z,t in ((i,j,k,l),(k,l,i,j)):
            add(v,[roles[x][4],roles[y][1],roles[z][3]])
            for f,g in ((edges[x][4],edges[y][0]),(edges[x][2],edges[t][1]),(edges[x][3],edges[z][3])):
                u.append(e[f]==e[g])
                pairs[tuple(sorted((f,g)))].append(v)
            link(2,x,y,v)
            link(3,x,t,v)
        s.add(z3.Implies(v,z3.And(u)))
    for t,vs in stars.items():s.add(z3.Implies(z3.Or(vs),sum(a[i] for i in t)==2))
    for d,i,j in product(range(2),R,R):
        s.add(z3.Or(flow[d,i,j])==z3.Or(flow[d+2,i,j]))
    weights=[z3.Or([x for j in R for x in flow[0,i,j]]) for i in R]
    s.add(*weights)
    uses={t:z3.Or(vs) for t,vs in stars.items()}
    links={t:z3.Or(vs) for t,vs in pairs.items()}
    cells=[]
    bad=[]
    while True:
        c=s.check()
        if c==z3.unsat:break
        assert c==z3.sat
        m=s.model()
        av=[m.eval(v,model_completion=True).as_fraction() for v in a]
        ev=[m.eval(v,model_completion=True).as_fraction() for v in e]
        w=[ev.index(t) for t in ev]
        support={t for t,x in uses.items() if m.eval(x,model_completion=True)}
        available={t for t in stars if sum(av[i] for i in t)==2}
        gl=search(w,support,4,500) or torus(n,roles,edges,av,w) or search(w,available,12,10000)
        if isinstance(gl,int):
            bad.append((gl,w,sorted(available)))
            cond=[x for t,x in uses.items() if t not in available]
            cond.extend(x for (i,j),x in links.items() if w[i]!=w[j])
            s.add(z3.Or(cond))

            continue
        if not gl:
            print(n,len(cells),w,[str(x) for x in av],sorted(support),flush=True)
            print([v for v in m if str(v)[0] in 'vw' and m[v]])
            break
        used=check(w,*gl)
        assert set(used)<=available
        cond=[sum(a[i] for i in u)!=2 for u in used]
        sides=[(abs(f)-1)*5+(i if f>0 else -i-1)%5 for f in gl[0] for i in range(5)]
        cond.extend(e[sides[i]]!=e[sides[j]] for i,j in enumerate(gl[1]) if i<j and sides[i]!=sides[j])
        cells.append(gl)

        s.add(z3.Or(cond))
    key=f"{n}{t1}{t2}" if third is None else f"{n}p{third[0]}{third[1]}"
    print(key,c,len(cells),len(bad),Counter(len(g[0]) for g in cells),flush=True)

    assert c==z3.unsat
    return cells,bad



def torus(n,roles,edges,av,w):
    R=range(len(roles))
    def mate(x,y,z,t):
        pairs=((edges[x][4],edges[y][0]),(edges[x][2],edges[t][1]),(edges[x][3],edges[z][3]))
        return all(w[i]==w[j] for i,j in pairs) and sum(av[i] for i in (roles[x][4],roles[y][1],roles[z][3]))==2
    joint={(x,y,z,t) for x,y,z,t in product(R,repeat=4) if mate(x,y,z,t) and mate(z,t,x,y)}
    def token(t,d):return (t[d],t[(d+1)%n])
    paths={(x,y) for x,y,z,t in joint}
    words=[t for t in product(R,repeat=n) if
           all(token(t,d) in paths for d in range(n)) and sum(av[roles[i][0]] for i in t)==2]
    allw=(1<<len(words))-1
    def bits(mask):
        while mask:
            lb=mask&-mask
            yield lb.bit_length()-1
            mask-=lb
    def opposite(d):return d if n==3 else (d+2)%n
    @lru_cache(None)
    def targets(d,tok):
        return sum(1<<j for j,t in enumerate(words) if tok+token(t,opposite(d)) in joint)
    @lru_cache(None)
    def mates(d,mask):
        out=0
        for i in bits(mask):out|=targets(d,token(words[i],d))
        return out
    def solve(L,wrap=True):
        adj=board(n,L,wrap)
        stars=[[] for _ in adj]
        for i in range(L*L):
            x,y=i%L,i//L
            if n==3:
                if not wrap and (x==0 or y==L-1):continue
                a=(x-1)%L+y*L
                b=x+((y+1)%L)*L
                c=(x-1)%L+((y+1)%L)*L
                star=[(i,0),(i+L*L,1),(a,2),(c+L*L,0),(c,1),(b+L*L,2)]
            elif not wrap and (x==L-1 or y==L-1):continue
            else:star=[(i,1),((x+1)%L+y*L,2),((x+1)%L+((y+1)%L)*L,3),(x+((y+1)%L)*L,0)]
            for j,d in star:stars[j].append(star)
        @lru_cache(None)
        def mask(d,opts):
            return frozenset(av[roles[words[r][d]][2]] for r in bits(opts))
        @lru_cache(None)
        def candidates(d,angles):
            return sum(1<<j for j,t in enumerate(words) if av[roles[t[d]][2]] in angles)
        @lru_cache(None)
        def filter_star(opt):
            def sums(rows):
                out={0}
                for row in rows:
                    out={x+y for x in out for y in row}
                return out
            possible=[]
            for i,row in enumerate(opt):
                rest=sums(opt[:i]+opt[i+1:])
                possible.append(frozenset(v for v in row if 2-v in rest))
            return possible
        def dfs(state,queue):
            while queue:
                i=queue.pop()
                if not state[i]:return
                for d,j in adj[i]:
                    new=state[j]&mates(d,state[i])
                    if not new:return
                    if new!=state[j]:
                        state[j]=new
                        queue.append(j)
                for star in stars[i]:
                    opts=tuple(mask(d,state[j]) for j,d in star)
                    for (j,d),valid in zip(star,filter_star(opts)):
                        new=state[j]&candidates(d,valid)
                        if not new:return
                        if new!=state[j]:
                            state[j]=new
                            queue.append(j)
            ix=[i for i,v in enumerate(state) if v.bit_count()>1]
            if not ix:return [words[v.bit_length()-1] for v in state]
            i=min(ix,key=lambda i:state[i].bit_count())
            for k in bits(state[i]):
                new=state.copy()
                new[i]=1<<k
                m=dfs(new,[i])
                if m:return m
        if not wrap:
            for r in R:
                st=[allw]*len(adj)
                st[(L//2)*(L+1)]=sum(1<<j for j,t in enumerate(words) if t[0]==r)
                if not dfs(st,list(range(len(adj)))):return
            return True
        out=dfs([allw]*len(adj),list(range(len(adj))))
        if not out:return
        signs=[1 if (r[1]-r[0])%5==1 else -1 for r in roles]
        ff=[signs[r]*(1+roles[r][0]//5) for t in out for r in t]
        match=[-1]*(5*len(ff))
        def index(i,d,b):
            r=out[i][d%n]
            return 5*(i*n+d%n)+(signs[r]*roles[r][b])%5
        def pair(a,b):
            assert match[a] in (-1,b) and match[b] in (-1,a)
            match[a],match[b]=b,a
        for i,row in enumerate(adj):
            for d,j in row:
                pair(index(i,d,4),index(i,d+1,0))
                pair(index(i,d,3),index(j,opposite(d),3))
                pair(index(i,d,2),index(j,opposite(d)+1,1))
        return ff,match
    for L in (1,2,3,4,5):
        gl=solve(L)
        if gl:return gl
        if L>1 and not solve(L,False):return L


if __name__=="__main__":
    results={}
    for n in (3,4):
        for i,j in [(t,0) for t in range(1,8)]+[(5,5)]:
            results[f"{n}{i}{j}"]=solve(n,i,j)
    path=Path(__file__).resolve().parents[1]/"certificates"/"fan-variable.json"
    path.write_text(json.dumps(results,separators=(",",":"))+"\n")
