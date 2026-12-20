"""Corner assignments in a finite patch of the two-pentagon Ammann pattern."""
from collections import defaultdict, Counter
from itertools import product
import json
from pathlib import Path
import runpy
import sys

import z3

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/'certificates'/'ammann-register.json'


def source():
    old=runpy.run_path(str(ROOT/'searches'/'ammann-forcing-patchcheck.py'))
    rec=old['rec']
    identify=old['identify']
    VNAMES=old['VNAMES']
    j=json.loads((ROOT/'certificates'/'ammann-forcing-angles.json').read_text())['J0']
    s,t=map(old['QQ'],(j['s'],j['t']))
    nd=3
    tris = rec.sun()
    for _ in range(nd):
        tris = rec.subdivide(tris)
    rh = rec.rhombs(tris)
    ecount = {}
    for r in rh:
        c = r[1]
        for i in range(4):
            e = frozenset([c[i], c[(i + 1) % 4]])
            ecount[e] = ecount.get(e, 0) + 1
    bnd = [tuple(e) for e, m in ecount.items() if m == 1]
    segs = []
    for r in rh:
        segs += rec.place(r, 'B', 'B', s, t)[3]
    faces, adj = rec.faces_of(segs, bnd)
    sc = rec.iphi ** nd
    ref = {k: [z * sc for z in v] for k, v in rec.reference_tiles(s, t).items()}
    cells=[];ix={}
    for f in faces:
        if any(adj[a][b] == 'bnd' for a, b in f):
            continue
        poly = [a for a, b in f]
        if rec.area_sign(poly) <= 0:
            continue
        idn = identify(poly, ref)
        assert idn is not None, 'unidentified face'
        name, ori, lab = idn
        assert ori=="d"
        cells.append([name,[ix.setdefault(poly[lab.index(j)],len(ix)) for j in VNAMES[name]]])
    return cells


def compare(cells,second):
    # Numbering of faces and vertices can depend on traversal order.
    import networkx as nx
    def graph(rows):
        g=nx.Graph()
        for j,(kind,face) in enumerate(rows):
            g.add_node(('f',j),kind=kind)
            for i,v in enumerate(face):
                g.add_node(v,kind='corner')
                g.add_edge(('f',j),v,index=i)
        return g
    assert nx.is_isomorphic(graph(cells),graph(second),
                            node_match=lambda x,y:x==y,edge_match=lambda x,y:x==y)


def test(cells,offsets):
    angles={5:z3.Reals('p0 p1 p2 p3 p4'),6:z3.Reals('q0 q1 q2 q3 q4 q5')}
    lengths={5:z3.Reals('a0 a1 a2 a3 a4'),6:z3.Reals('b0 b1 b2 b3 b4 b5')}
    s=z3.Solver()
    for n,v in angles.items():
        s.add(sum(v)==(n-2)*180)
        for t in v:s.add(t>0,t<180)
    p=angles[5]
    a=lengths[5]
    for i in range(5):s.add(p[i]+p[i-1]!=180)
    for i in range(5):
        s.add(z3.Implies(a[i]==a[(i+2)%5],z3.And(
            p[i]+p[(i+2)%5]!=180,p[(i+1)%5]+p[(i+3)%5]!=180)))
    stars=defaultdict(list)
    sides={}
    seen=set()
    for j,(q,f) in enumerate(cells):
        n=len(f)
        origin=offsets.get(q)
        modes=list(product(range(n) if origin is None else [0],(1,-1)))
        if n not in seen:
            modes=modes[:1]
            seen.add(n)
        choose={m:z3.Bool('flip%d_%d_%d'%(j,*m)) for m in modes}
        s.add(z3.PbEq([(b,1) for b in choose.values()],1))
        for k,i in enumerate(f):
            v=(k-(offsets.get("P1",0) if q=="P2" and origin is None else origin or 0))%n
            ang=z3.Real('angle%d_%d'%(j,k))
            key=tuple(sorted((i,f[(k+1)%n])))
            if key not in sides:sides[key]=z3.Real('side%d'%len(sides))
            for (t,d),b in choose.items():
                s.add(z3.Implies(b,z3.And(ang==angles[n][(t+d*v)%n],
                          sides[key]==lengths[n][(t+d*v-(d<0))%n])))
            stars[i].append((ang,f[k-1],f[(k+1)%n]))
    full=[r for r in stars.values() if sorted(t[1] for t in r)==sorted(t[2] for t in r)]
    for r in full:s.add(sum(t[0] for t in r)==360)
    print(len(cells),dict(offsets),Counter(map(len,full)),flush=True)
    assert s.check()==z3.unsat


if __name__=='__main__':
    cells=json.loads(CERT.read_text())
    assert Counter(q for q,f in cells)=={'P1':30,'P2':30,'H6':20}
    if len(sys.argv)>1:
        for i in map(int,sys.argv[1:]):
            assert 0<=i<5
            test(cells,{'P1':i})
        print("selected cases passed")
        sys.exit(0)
    compare(cells,source())
    test([cells[i] for i in (1,8,9,10,13,14,15,16,22,24)],{'P1':1,'P2':3})
    for i,j in product(range(5),repeat=2):
        test(cells,{'P1':i,'P2':j})
    for i in range(5):test(cells,{'P1':i})
    print('all exclusions passed')
