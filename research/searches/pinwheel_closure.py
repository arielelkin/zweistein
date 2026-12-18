"""Enumerate convex fusions of actual rational pinwheel substitution patches."""
from collections import Counter, defaultdict, deque
from fractions import Fraction as F
import json
from pathlib import Path
import runpy
import sys
import platform
from math import lcm
from itertools import combinations

SOURCE = runpy.run_path(str(Path(__file__).with_name('pinwheel-barycentric-crossboundary-2026-10-19.py')))

def turn(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def hull(points):
    def chain(pts):
        out=[]
        for p in pts:
            while len(out)>1 and turn(out[-2],out[-1],p)<=0:
                out.pop()
            out.append(p)
        return out[:-1]
    pts=sorted(set(points))
    return tuple(chain(pts)+chain(pts[::-1]))

def edges(p):
    return zip(p,p[1:]+p[:1])

def area2(p):
    return sum(a[0]*b[1]-a[1]*b[0] for a,b in edges(p))

def pieces(depth,cut,spin=False):
    children=SOURCE['children'][:]
    if spin:
        # Use the other diagonal in the middle rectangle to get both hands.
        children[1]=tuple(SOURCE['normalize'](p) for p in ((2,0),(4,0),(2,1)))
        children[4]=tuple(SOURCE['normalize'](p) for p in ((4,1),(4,0),(2,1)))
    assert sum(SOURCE['area'](SOURCE['ordered'](t))>0 for t in children)==(2 if spin else 0)
    def subdivide(t):
        o,u,v=SOURCE['ordered'](t)
        def f(p):
            return tuple(a+(b-a)*p[0]/2+(c-a)*p[1] for a,b,c in zip(o,u,v))
        return [tuple(f(p) for p in c) for c in children]
    ts=[SOURCE['base']]
    for _ in range(depth):
        ts=[child for t in ts for child in subdivide(t)]
    def cut_at(t):
        o,u,v=SOURCE['ordered'](t)
        if cut=='native':
            return [t]
        def interp(a,b,p=1,q=2):
            return tuple(x+(y-x)*F(p,q) for x,y in zip(a,b))
        if cut=='long':
            m=interp(o,u)
            return [(o,m,v),(m,u,v)]
        if cut=='median':
            m=interp(u,v)
            return [(o,u,m),(m,v,o)]
        if cut=='altitude':
            m=interp(v,u,1,5)
            return [(o,u,m),(m,v,o)]
        if cut.startswith('fan'):
            i,j,k=map(int,cut[3:])
            c=tuple((a*i+b*j+d*k)/(i+j+k) for a,b,d in zip(o,u,v))
            return [(a,b,c) for a,b in edges(t)]
        if cut=='allmed':
            c=tuple((a+b+d)/3 for a,b,d in zip(o,u,v))
            return [q for a,b in edges(t) for q in [(a,interp(a,b),c),(b,interp(a,b),c)]]
        raise ValueError(cut)
    atoms = [a for t in ts for a in cut_at(t)]
    unit=lcm(*(x.denominator for a in atoms for p in a for x in p))
    grid=[hull(tuple(tuple(int(x*unit) for x in p) for p in a)) for a in atoms]
    assert all(len(p)==3 and area2(p)>0 for p in grid)
    assert sum(map(area2,grid))==2*unit**2
    return grid,unit

def adjacency(atoms,unit):
    from math import gcd
    lines=defaultdict(set)
    def line(a,b):
        x,y=b[0]-a[0], b[1]-a[1]
        g=gcd(x,y)
        if (x,y)<(0,0):
            g=-g
        return x//g,y//g,(a[0]*y-a[1]*x)//g
    for p in atoms:
        for a,b in edges(p):
            lines[line(a,b)].update((a,b))
    lookup={}
    boundary=set()
    for i,p in enumerate(atoms):
        for a,b in edges(p):
            pts=sorted((q for q in lines[line(a,b)] if min(a,b)<=q<=max(a,b)),reverse=b<a)
            for x,y in zip(pts,pts[1:]):
                assert (x,y) not in lookup
                lookup[x,y]=i
    adj=[[] for _ in atoms]
    for (x,y),i in lookup.items():
        j=lookup.get((y,x))
        if j is None:
            assert any(turn(a,b,x)==turn(a,b,y)==0 for a,b in edges(((0,0),(2*unit,0),(0,unit))))
            boundary.add(i)
        else:
            adj[i].append((j,x,y))
    layers={i:0 for i in boundary}
    q=deque(sorted(boundary))
    while q:
        i=q.popleft()
        for j,_,_ in adj[i]:
            if j not in layers:
                layers[j]=layers[i]+1
                q.append(j)
    assert len(layers)==len(atoms)
    return adj,[layers[i] for i in range(len(atoms))]

def clusters(atoms,adj,limit):
    seen=set()
    q=deque(frozenset([i]) for i in range(len(atoms)))
    while q:
        s=q.popleft()
        if s in seen:
            continue
        seen.add(s)
        boundary=[(j,a,b) for i in sorted(s) for j,a,b in adj[i] if j not in s]
        vertices=set(p for i in s for p in atoms[i])
        force={j for j,a,b in boundary if any(turn(a,b,p)<0 for p in vertices)}
        if not force:
            h=hull(vertices)
            assert area2(h)==sum(area2(atoms[i]) for i in s)
            yield tuple(sorted(s)),h
            if len(s)<limit:
                q.extend(s|{j} for j in sorted({j for j,_,_ in boundary}))
        elif len(force)+len(s)<=limit:
            q.append(s|force)

def run(depth,cut,limit,spin=False):
    from research.discovery.preflight import distances,omission_matches
    atoms,unit=pieces(depth,cut,spin)
    adj,layers=adjacency(atoms,unit)
    shapes={}
    events=Counter()
    for s,h in clusters(atoms,adj,limit):
        events[len(s),len(h)]+=1
        if len(h)<5:
            continue
        sig=distances(h)
        if sig not in shapes:
            shapes[sig]={'polygon':h,'omission':omission_matches([h]),'occurrences':[]}
        shapes[sig]['occurrences'].append(s)
    print(cut,len(atoms),max(layers),sum(events.values()),len(shapes),Counter((len(r['polygon']),bool(r['omission'])) for r in shapes.values()),flush=True)
    covered=Counter(i for r in shapes.values() if not r['omission'] for s in r['occurrences'] for i in s)
    print('deepest obstruction',max((d,i) for i,d in enumerate(layers) if not covered[i]) if len(covered)<len(atoms) else None)
    return dict(depth=depth,cut=cut,limit=limit,unit=unit,atoms=atoms,layers=layers,
                counts=[[k,n,c] for (k,n),c in sorted(events.items())],shapes=list(shapes.values()))

if __name__=='__main__':
    data=run(int(sys.argv[1]),sys.argv[2],int(sys.argv[3]),'--spin' in sys.argv)
    Path(sys.argv[4]).write_text(json.dumps(data)+'\n')
