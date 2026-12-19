"""Spacing benchmark, two designated corners on each hexagon."""
from itertools import product
from collections import Counter
import importlib
r=importlib.import_module("opposite-cut-rows")
m=importlib.import_module("opposite-mark-mixed")
S=range(24)
def angular():
    fs=m.flats()
    eq={p:sum(1<<j for j,f in enumerate(fs) if f>>b&1) for b,p in enumerate(m.pairs)}
    return (1<<len(fs))-1,eq

def table(ab,full,eq):
    native=[]
    for q,t in enumerate(ab):
        it=iter(range(4*q,4*q+4))
        native.append(tuple(None if i in (0,t) else next(it) for i in range(6)))
    def label(i,d):
        a,b,c,e=i//12,i//6%2,i//2%3,i%2
        return 6*a+(c+3*e+(-d if b else d))%6
    def side(i,d):
        return label(i,d+(i//6%2))
    def mark(i,d):
        j=label(i,d)
        return native[j//6][j%6]
    def comp(a,b):
        if a==None and b==None: return 0
        if a==None or b==None: return full
        return eq[tuple(sorted((a,b)))]
    rel={}
    for d,i,j in product(range(3),S,S):
        a,b,c,e=mark(i,d),mark(i,d+1),mark(j,d),mark(j,d+1)
        g=comp(a,e)&comp(b,c)
        if g: rel[d,i,j]=g
    def key(d,i,j):
        return (d,i,j) if d<3 else (d-3,i^1,j^1)
    def supports(d,i,j):
        for k in S:
            if [mark(i,d+1),mark(j,d),mark(k,d+2)].count(None)!=1: continue
            a,b=key(d+1,i,k),key(d+2,j^1,k)
            if a in rel and b in rel: yield a,b
    tests={e:(tuple(supports(*e)),tuple(supports(e[0],e[2],e[1]))) for e in rel}
    return rel,tests,side

def prune(rel,tests,side,l):
    edges={e:(s if l[side(e[1],e[0])]==l[side(e[2],e[0])] else 0) for e,s in rel.items()}
    while True:
        changed=False
        for e,s in edges.items():
            if not s: continue
            for ps in tests[e]:
                valid=0
                for a,b in ps: valid|=edges[a]&edges[b]
                s&=valid
            if s!=edges[e]:
                changed=True
                edges[e]=s
        if not changed: break
    return {e:s for e,s in edges.items() if s}

def solve(edges,b,u,v,h=None):
    pending=[[] for _ in range(u*v)]
    for y,x in product(range(v),range(u)):
        for d,(dx,dy) in enumerate(((1,0),(0,1),(-1,1))):
            i=y*u+x
            if h is None and (x+dx<0 or x+dx>=u or y+dy>=v): continue
            j=((y+dy)%v)*u+(x+dx+(h or 0)*((y+dy)//v))%u
            pending[max(i,j)].append((i,j,d))
    w=[]
    def visit(i,s):
        if i==u*v: return s
        for k in ((0,12) if not i and h!=None else S):
            t=s
            w.append(k)
            for a,j,d in pending[i]:
                t &= edges.get((d,w[a],w[j]^1),0)
                if not t&b: break
            else:
                found=visit(i+1,t)
                if found: return found
            w.pop()
        return 0
    return visit(0,-1)

def patterns(ab):
    perms=[]
    for a,b in product(range(2),repeat=2):
        for swap in range(1+(ab[0]==ab[1])):
            for h in range(1+(ab[1]==3)):
                perms.append(tuple(6*(s^swap)+((ab[s]-1-i if (a,b)[s] else i)+3*s*h)%6
                                   for s in range(2) for i in range(6)))
    for l in product(range(2),repeat=12):
        if l[0] or l!=min(tuple(l[i]^l[g[0]] for i in g) for g in perms): continue
        yield l

def run(binary=False):
    full,eq=angular()
    for ab in [(1,1),(1,2),(1,3),(2,2),(2,3)]:
        rel,tests,side=table(ab,full,eq)
        totals=Counter()
        for l in (patterns(ab) if binary else [(0,)*12]):
            edges=prune(rel,tests,side,l)
            todo=0
            for s in edges.values(): todo|=s
            c=Counter({'live':todo.bit_count()})
            while todo:
                b=todo&-todo
                w=next(((area,z) for area in range(1,9) for u in range(1,area+1) if area%u==0
                    for h in range(u) if (z:=solve(edges,b,u,area//u,h))),None)
                if w: area,z=w
                else:
                    z=full
                    for s in edges.values():
                        if not s&b: z&=~s
                    if solve(edges,b,4,4):
                        area=importlib.import_module('marked-hexagon-further').refine(edges,b)
                        if area=='unknown':print('residue',ab,l,b.bit_length()-1,flush=True)
                        z=b

                    else: area='empty'
                c[area]+=(todo&z).bit_count()
                todo&=~z
            totals.update(c)
            totals['lengths']+=1
            if totals['lengths']%25==0: print(ab,totals,flush=True)
        print('end',ab,totals,flush=True)
        assert not totals['unknown'] and totals['live']==totals['empty']+sum(totals[i] for i in range(1,21))
if __name__=="__main__":
    import sys
    run('--binary' in sys.argv)
