"""Find convex unions of quarter-rhombs on a Penrose sun, allowing swallowed vertices."""
from collections import defaultdict, Counter
from functools import cache, cmp_to_key
from penrose_chord_cloud import rhombs, real, det, sub, sgn, sq, cmp, key
import sys

def edges(poly):
    return zip(poly,poly[1:]+poly[:1])

def board():
    atoms=[]
    left={}
    for p in rhombs:
        z=sum(p)/4
        for a,b in edges(p):
            cell=tuple(map(real,(a,b,z)))
            for e in edges(cell):
                assert e not in left
                left[e]=len(atoms)
            atoms.append(cell)
    # Choose one dual path to exterior for each atom and xor the edges.
    order=[]
    parent={}
    for (a,b),i in left.items():
        if (b,a) not in left and i not in parent:
            parent[i]=(a,b)
            order.append(i)
    for i in order:
        for a,b in edges(atoms[i]):
            j=left.get((b,a))
            if j is not None and j not in parent:
                parent[j]=(b,a)
                order.append(j)
    assert len(parent)==len(atoms)
    bits=defaultdict(int)
    for i in order[::-1]:
        a,b=parent[i]
        m=1<<i
        for e in edges(atoms[i]):
            m^=bits[e]
        bits[a,b]=bits[b,a]=m
    rays=set(sub(b,a) for a,b in left)
    rays.update(sub(a,b) for a,b in left)
    dirs={}
    prev=None
    t=-1
    for v in sorted(rays,key=cmp_to_key(cmp)):
        if prev is None or cmp(prev,v):
            t+=1
        dirs[v]=t
        prev=v
    assert t==19
    adj=defaultdict(dict)
    for a,b in left:
        adj[a][dirs[sub(b,a)]]=b
        adj[b][dirs[sub(a,b)]]=a
    return atoms,adj,bits

def generated(adj,bits,D):
    @cache
    def close(a,b):
        x,y=sq(sub(a,b))
        return sgn(x-1024*D*D,y)<=0
    arcs=defaultdict(list)
    for p in adj:
        for d in adj[p]:
            q=p
            m=0
            while d in adj[q]:
                r=adj[q][d]
                if not close(p,r):
                    break
                m^=bits[q,r]
                arcs[p].append((r,d,m))
                q=r

    print('arcs' ,sum(map(len,arcs.values())),flush=True)
    # Start with a minimum point under any fixed total order.
    def grow(poly,d0,dlast,m):
        p=poly[0]
        for q,d,mask in arcs[poly[-1]]:
            if q<p:
                continue
            d=d0+(d-d0)%20
            if not dlast<d<dlast+10:
                continue
            if q==p:
                if d>d0+10 and len(poly)>=5:
                    yield poly,m^mask
            elif det(sub(q,poly[-1]),sub(p,poly[-1]))>0 and all(close(q,s) for s in poly[:-1]):
                yield from grow(poly+(q,),d0,d,m^mask)
    for p in sorted(adj):
        for q,d,mask in arcs[p]:
            if q>p:
                yield from grow((p,q),d,d,mask)

def inside(a,r):
    x,y=sq(a)
    return sgn(x-1024*r*r,y)<=0

def run(D):
    atoms,adj,bits=board()
    core=sum(1<<i for i,t in enumerate(atoms) if any(inside(p,9-D) for p in t))
    print('core',core.bit_count(),flush=True)
    polys={}
    seen={}
    n=0
    for poly,m in generated(adj,bits,D):
        n+=1
        if not m&core:
            continue
        sig=key(poly)
        if sig not in seen:
            v=[sub(b,a) for a,b in edges(poly)]
            seen[sig]= ((len(v)==5 and any(det(v[i],v[i-2])==0 for i in range(5)))
                        or (len(v)==6 and all(not any(x+y for x,y in zip(v[i],v[i-3])) for i in range(3))))
        if seen[sig]:
            continue
        if sig not in polys:
            polys[sig]=[0,[]]
        row=polys[sig]
        row[0]|=m&core
        row[1].append(m)
    print('cycles',n,'classes',len(polys),'shapes',Counter(map(len,polys)),flush=True)
    rows=sorted(polys.items(),key=lambda x:-x[1][0].bit_count())
    print('max',rows[0][1][0].bit_count(),flush=True)
    hits=[]
    for i,(p,(m,ms)) in enumerate(rows):
        if 2*m.bit_count()<core.bit_count():
            break
        for q,(k,ks) in rows[i:]:
            if k.bit_count()+m.bit_count()<core.bit_count():
                break
            if k|m==core:
                hits.append((p,q))
    print('omission',Counter(len(p) for p,b in seen.items() if b))
    print('hits' ,len(hits),Counter((len(a),len(b)) for a,b in hits),flush=True)


    def ibits(m):
        while m:
            x=m&-m
            yield x.bit_length()-1
            m-=x
    covers=[]
    total=0
    lookup={}
    for p,(m,ms) in polys.items():
        ind=defaultdict(list)
        for mask in ms:
            for i in ibits(mask&core):
                ind[i].append(mask)
        lookup[p]=ind
    nodes=0
    def solve(left,spent):
        nonlocal nodes
        nodes+=1
        if not left:
            return []
        best=None
        for i in ibits(left):
            options=[m for m in ind[i] if not m&spent]
            if not options:
                return None
            if best is None or len(options)<len(best):
                best=options
                if len(best)==1:
                    break
        for m in best:
            child=solve(left&~m,spent|m)
            if child is not None:
                return [m]+child
    for p,q in hits:
        total+=1
        ind={i:lookup[p][i]+lookup[q][i] for i in ibits(core)}
        witness=solve(core,0)
        if witness:
            covers.append((p,q))
            if len(covers)<6:
                print('pass',p,q,len(witness),flush=True)
        if total%2000==0:
            print(total,nodes,len(covers),flush=True)
    print('tested',total,'nodes',nodes,'covers',len(covers))

if __name__=='__main__':
    run(int(sys.argv[1]))
