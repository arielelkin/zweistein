"""Cross-check full Penrose vertex sector candidates with shared placements."""
from itertools import combinations
from pathlib import Path
import json
from penrose_chord_cloud import board, real, norm, sign, polygons, key, sub, det, O

def vertices():
    _,_,cloud,_,_=board()
    grid=[q for q in cloud if cloud[q]<7]
    roots=sorted((q for q in grid if sign(norm(q)-25)<=0),key=real)
    result=[]
    examples={}
    for p in roots:
        near=[real(q-p) for q in grid if q!=p and sign(norm(q-p)-12)<=0]
        by={}
        for poly,a,b,n,flat in polygons(near,1,12):
            typ=key(poly)
            examples.setdefault(typ,poly)
            by.setdefault(typ,[]).append((poly,a,b,n,flat))
        assert by
        result.append((real(p),by))
    return result,examples

def interval(a,b,n):
    return sum(1<<(j%n) for j in range(a,b if b>a else b+n))

def possible(rows):
    if not rows:
        return False
    n=rows[0][3]
    target=(1<<n)-1
    sectors={(interval(a,b,n),flat) for _,a,b,_,flat in rows}
    def exact(bits,corner):
        if not bits:
            return corner
        probe=bits&-bits
        return any(exact(bits^s,corner or not flat) for s,flat in sectors if s&probe and s&bits==s)
    return exact(target,False)

def solve(vertices,examples,count):
    masks={x:0 for x in examples}
    shift=0
    for p,by in vertices:
        for x,rows in by.items():
            for poly,a,b,n,flat in rows:
                masks[x]|=interval(a,b,n)<<shift
        shift+=n
    target=(1<<shift)-1
    result=[]
    for group in combinations(examples,count):
        mask=0
        for x in group:
            mask|=masks[x]
        if mask!=target:
            continue
        wedges=[sum([by.get(x,[]) for x in group],[]) for p,by in vertices]
        failure=next((i for i,w in enumerate(wedges) if not possible(w)),None)
        if count==2:
            p=vertices[failure][0]
            result.append(dict(prototypes=[examples[x] for x in group],failed_origin=p,
                               incident_local=wedges[failure]))
        elif failure is None:
            result.append(dict(prototypes=[examples[x] for x in group],shared=shared(vertices,wedges)))
    return result

def shared(vertices,wedges):
    # All rooted sectors must agree on each placement.
    index={}
    cover=[]
    required=[]
    for (p,by),rows in zip(vertices,wedges):
        n=rows[0][3]
        sites=[set() for _ in range(n)]
        corner=set()
        for poly,a,b,n,flat in rows:
            placed=tuple(tuple(i+j for i,j in zip(c,p)) for c in poly)
            k=min(placed[i:]+placed[:i] for i in range(len(placed)))
            r=index.setdefault(k,len(index))
            if not flat:
                corner.add(r)
            bits=interval(a,b,n)
            for i in range(n):
                if bits>>i&1:
                    sites[i].add(r)
        cover.extend(sites)
        required.append(corner)
    pieces=list(index)
    cells=[set() for _ in pieces]
    for i,options in enumerate(cover):
        for j in options:
            cells[j].add(i)
    # Seek a two-root obstruction. Every selected polygon that meets
    # both roots must participate in both stars.
    def stars(remaining,corner,used=()):
        if not remaining:
            if corner.intersection(used):
                yield set(used)
            return
        i=min(remaining)
        for k in sorted(cover[i]):
            if all(cells[k].isdisjoint(cells[h]) for h in used):
                yield from stars(remaining-cells[k],corner,used+(k,))
    catalogs=[]
    part_start=0
    for (_,by),rows,corner in zip(vertices,wedges,required):
        size=rows[0][3]
        catalogs.append(list(stars(set(range(part_start,part_start+size)),corner)))
        assert catalogs[-1]
        part_start+=size
    candidate_sets=[]
    for (_,by),rows in zip(vertices,wedges):
        n=rows[0][3]
        j=sum(r[0][3] for r in wedges[:len(candidate_sets)])
        candidate_sets.append(set().union(*cover[j:j+n]))
    # Repeatedly remove stars contradicted by all stars next door.
    edges={(i,j):s&t for i,s in enumerate(candidate_sets)
            for j,t in enumerate(candidate_sets) if i!=j and not s.isdisjoint(t)}
    def inconsistent(nodes):
        active={i:catalogs[i] for i in nodes}
        while True:
            change=False
            for (i,j),common in edges.items():
                if i not in active or j not in active:
                    continue
                signatures={frozenset(x&common) for x in active[j]}
                keep=[x for x in active[i] if frozenset(x&common) in signatures]
                if not keep:
                    return True
                if len(keep)<len(active[i]):
                    change=True
                    active[i]=keep
            if not change:
                return False
    nodes=set(range(len(vertices)))
    clash=None
    if inconsistent(nodes):
        for i in sorted(nodes,key=lambda j:-len(catalogs[j])):
            if inconsistent(nodes-{i}):
                nodes.remove(i)
        clash=[dict(root=vertices[k][0],stars=[[pieces[h] for h in sorted(st)]
                for st in catalogs[k]]) for k in sorted(nodes)]

    def overlaps(a,b):
        for s,t in ((a,b),(b,a)):
            for u,v in zip(s,s[1:]+s[:1]):
                if all(det(sub(v,u),sub(z,u))<=0 for z in t):
                    return False
        return True
    stats=[0,0]
    def search(remaining,used):
        stats[0]+=1
        if not remaining:
            if all(group.intersection(used) for group in required):
                stats[1]+=1
                if all(not overlaps(pieces[a],pieces[b]) for a,b in combinations(used,2)):
                    return [pieces[k] for k in used]
            return
        best=None
        for i in sorted(remaining):
            choices=[j for j in sorted(cover[i]) if cells[j]<=remaining]
            if not choices:
                return
            if best is None or len(choices)<len(best):
                best=choices
        for j in best:
            solution=search(remaining-cells[j],used+[j])
            if solution:
                return solution
    out=search(set(range(len(cover))),[])
    return dict(pieces=len(pieces),directions=len(cover),stats=stats,witness=out,conflict=clash)

if __name__=='__main__':
    vertices,examples=vertices()
    assert len(examples)==73
    result={'roots':[p for p,by in vertices],'pairs':solve(vertices,examples,2),
            'triples':solve(vertices,examples,3)}
    print('pairs',len(result['pairs']),'triples',len(result['triples']))
    for t in result['triples']:
        r=t['shared']
        print(r['stats'],len(r['witness'] or []),[len(s['stars']) for s in r['conflict'] or []])
    path=Path('research/certificates/penrose-chord-shared.json')
    import sys
    data=json.dumps(result,separators=(',',':'))+'\n'
    if '--write' in sys.argv:
        path.write_text(data)
    else:
        assert data==path.read_text()
