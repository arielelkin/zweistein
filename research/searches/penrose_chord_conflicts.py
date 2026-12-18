"""Audit four triple conflicts by direct placement of archived prototypes."""
from pathlib import Path
import json
from itertools import permutations, product
from functools import cache

source=Path(__file__).with_name('penrose-center-voronoi-quadrilateral-2026-10-19.py')
exec(source.read_text().split('centers=',1)[0])
sign=cache(sign)
grid={p for _,face in rh for p in face}
cert=json.loads(Path('research/certificates/penrose-chord-shared.json').read_text())

def decode(z):
    a,b,c,d=z
    return (a+b*phi+(w-1/w)*(c+d*phi)/2)/16

def edges(poly):
    return zip(poly,poly[1:]+poly[:1])

def interior(p,poly):
    return all(sign(cross(b-a,p-a))>0 for a,b in edges(poly))

def candidates(p,shapes):
    local={z for z in grid if sign(norm(z-p)-12)<=0}
    assert p in local
    lines=defaultdict(list)
    for x,y in permutations(local,2):
        if onseg(p,x,y):
            lines[norm(y-x)].append((x,y))
    pieces={}
    for poly in shapes:
        assert all(sign(cross(b-a,c-a))>0 for a,b in edges(poly)
                   for c in poly if c not in (a,b))
        for t in (poly,tuple(z.conjugate() for z in poly[::-1])):
            for a,b in edges(t):
                for x,y in lines[norm(b-a)]:
                    scale=(y-x)/(b-a)
                    face=tuple(x+scale*(z-a) for z in t)
                    if not set(face)<=local:
                        continue
                    if any(interior(z,face) for z in local):
                        continue
                    u=next(y-p for x,y in edges(face) if y!=p and onseg(p,x,y))
                    v=next(x-p for x,y in edges(face) if x!=p and onseg(p,x,y))
                    pieces[frozenset(face)]=(u,v)
    return pieces

def equalray(u,v):
    return not cross(u,v) and sign(dot(u,v))>0

def stars(p,pieces):
    # Starting at a true corner, use its outgoing ray as branch cut.
    def extend(selected,start,current):
        if equalray(start,current):
            yield frozenset(selected)
            return
        for f,(u,v) in pieces.items():
            if not equalray(current,u) or f in selected:
                continue
            # A chord wedge must not wrap through start in its interior.
            if sign(cross(u,start))>0 and sign(cross(start,v))>0:
                continue
            yield from extend(selected|{f},start,v)
    return {cycle for f,(u,v) in pieces.items() if p in f
            for cycle in extend({f},u,v)}

for row in cert['triples']:
    shapes=[tuple(map(decode,g)) for g in row['prototypes']]
    options=[]
    allowed=[]
    for site in row['shared']['conflict']:
        p=decode(site['root'])
        new=candidates(p,shapes)
        actual=stars(p,new)
        stored={frozenset(frozenset(map(decode,face)) for face in st)
                for st in site['stars']}
        assert actual==stored and actual
        options.append(actual)
        allowed.append(set(new))
    trials=0
    for assignment in product(*options):
        whole=set().union(*assignment)
        assert any(whole&seen != st for seen,st in zip(allowed,assignment))
        trials+=1
    print(len(options),'roots',trials,'assignments contradicted')
