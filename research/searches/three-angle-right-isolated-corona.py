"""Exact bounded-bank corona test at the isolated 01 metric."""
import argparse
import json
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product

from sage.all import AA, QQ, PolynomialRing, matrix, vector

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--steps", type=int, default=3)
parser.add_argument("--geometry", type=Path)
args = parser.parse_args()

R = PolynomialRing(QQ, "t")
t = R.gen()
roots = [r for r in (7*t**6-35*t**4+21*t**2-1).roots(AA, multiplicities=False)
         if QQ(797)/1000 < r < QQ(798)/1000]
(t,) = roots
c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
cos_alpha_turn, d = 1-2*c*c, 2*c*s
directions = [[(1,0),(cos_alpha_turn,d),(-d,cos_alpha_turn),(-s,-c),(0,-1)],
              [(1,0),(cos_alpha_turn,d),(-c,s),(-s,-c),(0,-1)]]
angles = "0102201202"
aliases = {(1, 7), (4, 9)}

def row(terms):
    return [terms.get(i, 0) for i in range(10)]

rows = [row(terms) for terms in ({1:1,7:-1},{4:1,9:-1},{3:1,6:-1},
                                  {0:1,3:-1,5:1},{1:2,3:-1},{0:2,2:-1,8:-1})]
for species, dirs in enumerate(directions):
    rows.extend(row({5*species+i:u[k] for i,u in enumerate(dirs)}) for k in range(2))
kernel = matrix(AA, rows).right_kernel_matrix()
assert kernel.nrows() == 1
lengths = list(kernel[0]/kernel[0][0])
assert all(x > 0 for x in lengths)

def nxt(i):
    return i-i%5+(i+1)%5

def prev(i):
    return i-i%5+(i-1)%5

ends = {i:(i,nxt(i)) for i in range(10)}
right = {i:v for i, vs in ends.items() for v in vs if angles[v] == "0"}
assert {(i,j) for i,j in combinations(sorted(right),2) if lengths[i]==lengths[j]} == aliases

def far(i, v):
    return sum(ends[i])-v

def companion(i):
    return prev(i) if right[i] == i else nxt(i)

banks = [((i,v),) for i,vs in ends.items() if i not in right for v in vs]
for i,j in product(right, repeat=2):
    k,l = companion(i),companion(j)
    if lengths[k] == lengths[l] and (angles[far(k,right[i])],angles[far(l,right[j])]) != ("1","1"):
        banks.append(((i,far(i,right[i])),(j,right[j])))
        banks.append(((k,right[i]),))
        banks.append(((k,far(k,right[i])),))

banks = sorted(set(banks))

def bank_length(bank):
    return sum(lengths[i] for i,_ in bank)

def legal(a,b):
    if bank_length(a) != bank_length(b):
        return False
    if len(a)==len(b)==2 and lengths[a[0][0]]==lengths[b[0][0]]:
        return False
    starts = [bank[0][1] for bank in (a,b)]
    finishes = [far(*bank[-1]) for bank in (a,b)]
    if any("0" in (angles[u], angles[v]) and (angles[u], angles[v]) != ("0", "0")
           for u,v in (starts, finishes)):
        return False
    return all(tuple(angles[v] for v in ends) != ("1","1") for ends in (starts,finishes))

V = vector(AA, (0,0))
vertices = []
for species, dirs in enumerate(directions):
    polygon = [V]
    for i, u in enumerate(dirs):
        polygon.append(polygon[-1]+lengths[5*species+i]*vector(AA,u))
    assert polygon.pop() == V
    vertices.append(polygon)

def perp(u):
    return vector(AA,(-u[1],u[0]))

def placed(bank, side, origin, ray):
    tiles = []
    for i,v in bank:
        species = i//5
        polygon = vertices[species]
        offset = polygon[v%5]
        walk = (polygon[far(i,v)%5]-offset)/lengths[i]
        sign = side if i == v else -side
        tiles.append(tuple(tuple(origin+ray*(p-offset).dot_product(walk)
                                 +sign*perp(ray)*(p-offset).dot_product(perp(walk)))
                           for p in polygon))
        origin += ray*lengths[i]
    return tiles

@lru_cache(maxsize=None)
def disjoint(a,b):
    for poly in (a,b):
        for p,q in zip(poly,poly[1:]+poly[:1]):
            x,y = q[0]-p[0],q[1]-p[1]
            u = [x*v[1]-y*v[0] for v in a]
            w = [x*v[1]-y*v[0] for v in b]
            if max(u)<=min(w) or max(w)<=min(u):
                return True
    return False

def compatible(tiles):
    return all(a==b or disjoint(a,b) for a,b in combinations(tiles,2))

def corona(options, tiles=()):
    if not options:
        yield frozenset(tiles)
        return
    for candidate in options[0]:
        if all(a==b or disjoint(a,b) for a,b in product(tiles,candidate)):
            yield from corona(options[1:],tiles+candidate)

@lru_cache(maxsize=None)
def angle_at(poly, p):
    if p in poly:
        i = poly.index(p)
        incoming = vector(AA,poly[i-1])-vector(AA,p)
        outgoing = vector(AA,poly[(i+1)%5])-vector(AA,p)
        dot = incoming.dot_product(outgoing)
        norm = (incoming.dot_product(incoming)*outgoing.dot_product(outgoing)).sqrt()
        for cosine, unit in [(AA(0),7),(-cos_alpha_turn,12),(-c,8)]:
            if dot == cosine*norm:
                return unit
        raise AssertionError("unrecognized polygon corner")
    for x,y in zip(poly,poly[1:]+poly[:1]):
        d = vector(AA,y)-vector(AA,x)
        v = vector(AA,p)-vector(AA,x)
        if d[0]*v[1]==d[1]*v[0] and 0<d.dot_product(v)<d.dot_product(d):
            return 14
    return 0

library = []
for species in range(2):
    options = []
    native = tuple(tuple(p) for p in vertices[species])
    for local in range(5):
        edge = 5*species+local
        ray = vector(AA,directions[species][local])
        choices = set()
        metric_count = 0
        for a,b in product(banks, repeat=2):
            for index, item in enumerate(a):
                if item != (edge,edge) or not legal(a,b):
                    continue
                metric_count += 1
                origin = vertices[species][local]-sum(lengths[i] for i,_ in a[:index])*ray
                tiles = placed(a,1,origin,ray)+placed(b,-1,origin,ray)
                assert tiles[index] == native
                if compatible(tiles):
                    choices.add(tuple(tiles[:index]+tiles[index+1:]))
        options.append(choices)
        print("edge", edge, "metric", metric_count, "block", len(choices), flush=True)
    counts = [len(c) for c in options]
    crowns = set(corona(sorted(options,key=len)))
    complete = [tiles for tiles in crowns
                if all(sum(angle_at(tile,p) for tile in (*tiles,native)) == 28
                       for p in native)]
    print(species, counts, len(crowns), len(complete), flush=True)

    library.append(tuple(sorted(complete,key=lambda tiles:tuple(sorted(tiles)))))

natives = [tuple(tuple(p) for p in poly) for poly in vertices]
assert all(len(set(lengths[5*k:5*k+5])) == 5 for k in range(2))
squared_first = [lengths[5*k]**2 for k in range(2)]
assert len(set(squared_first)) == 2

@lru_cache(maxsize=None)
def chart(tile):
    p,q,r = map(lambda v: vector(AA,v),tile[:3])
    ray = q-p
    norm = ray.dot_product(ray)
    species = squared_first.index(norm)
    hand = 1 if perp(ray).dot_product(r-p)>0 else -1
    return species,p,ray/lengths[5*species],hand

def transform(poly, chart):
    _,origin,ray,hand = chart
    normal = hand*perp(ray)
    return tuple(tuple(origin+x*ray+y*normal) for x,y in poly)

@lru_cache(maxsize=None)
def supports(species,index,neighbor):
    frame = chart(neighbor)
    available = []
    center = natives[species]
    crown = library[species][index]
    for j,candidate in enumerate(library[frame[0]]):
        placed_crown = {transform(poly,frame) for poly in candidate}
        if center in placed_crown and all(a==b or disjoint(a,b)
                                         for a,b in product(crown,placed_crown)):
            available.append(j)
    return frozenset(available)

active = [set(range(len(crowns))) for crowns in library]
while True:
    following = [set(),set()]
    for species,indices in enumerate(active):
        for i in indices:
            if all(supports(species,i,neighbor) & active[chart(neighbor)[0]]
                   for neighbor in library[species][i]):
                following[species].add(i)
    print("neighbor consistency", list(map(len,following)), flush=True)
    if following == active or not all(following):
        break
    active = following

transitions = {}
if all(following):
    for species,indices in enumerate(following):
        for i in sorted(indices):
            choices = []
            incoming = sorted(library[species][i])
            for neighbor in incoming:
                frame = chart(neighbor)
                allowed = supports(species,i,neighbor) & following[frame[0]]
                choices.append({j:tuple(transform(poly,frame) for poly in library[frame[0]][j])
                                for j in sorted(allowed)})
            patches = set(corona(sorted([list(x.values()) for x in choices],key=len)))
            print("simultaneous second ring", species, i, len(patches), flush=True)
            if len(patches)==1:
                (patch,) = patches
                successors = []
                for neighbor,options in zip(incoming,choices):
                    fitting = [j for j,tiles in options.items() if set(tiles)<=patch]
                    if len(fitting)==1:
                        successors.append((neighbor,fitting[0]))
                if len(successors)==len(incoming):
                    transitions[species,i] = successors

def grow(seed, levels):
    tiles = {seed[0]:seed[1]}
    frontier = [seed]
    for _ in range(levels):
        next_frontier = []
        for tile,i in frontier:
            frame = chart(tile)
            for relative,j in transitions[frame[0],i]:
                neighbor = transform(relative,frame)
                if neighbor in tiles:
                    if tiles[neighbor] != j:
                        return None
                    continue
                if any(not disjoint(neighbor,old) for old in tiles):
                    return None
                tiles[neighbor] = j
                next_frontier.append((neighbor,j))
        frontier = next_frontier
        print("forced patch", len(tiles), flush=True)
    return tiles

if len(transitions)==sum(map(len,following)) and all(following):
    pure_first = sum(all(chart(tile)[0]==0 for tile,_ in transitions[0,i])
                     for i in following[0])
    print("first species surviving crowns without second species", pure_first, flush=True)
    (j,) = following[1]
    forced = grow((natives[1],j),args.steps)
    print("forced patch consistent", forced is not None, flush=True)
    if forced:
        poses = defaultdict(list)
        for tile,state in forced.items():
            species,origin,ray,hand = chart(tile)
            poses[species,state,tuple(ray),hand].append(origin)
        translations = {tuple(delta) if tuple(delta)>(0,0) else tuple(-delta)
                        for points in poses.values()
                        for origin,p in combinations(points,2)
                        if any(delta:=p-origin)}
        print("candidate translations", len(translations), flush=True)
        same_second = [tuple(chart(tile)[1]) for tile in forced
                       if chart(tile)[0]==1 and tuple(chart(tile)[2])==(1,0)
                       and chart(tile)[3]==1 and tile!=natives[1]]
        print("matching second species translations", sorted(same_second), flush=True)

def det(p,q):
    return p[0]*q[1]-p[1]*q[0]

def area(poly):
    return sum(det(p,q) for p,q in zip(poly,poly[1:]+poly[:1]))/2

def quotient(u,v,seed):
    signed = det(u,v)
    if not signed:
        return
    volume = abs(signed)
    sizes = [area(poly) for poly in natives]

    def coordinates(point):
        return det(point,v)/signed,det(u,point)/signed

    def shift(poly,x,y):
        dx,dy = x*u[0]+y*v[0],x*u[1]+y*v[1]
        return tuple((px+dx,py+dy) for px,py in poly)

    def normalize(poly):
        x,y = coordinates(poly[0])
        return shift(poly,-x.floor(),-y.floor())

    tiles = {seed[0]:seed[1]}
    measure = sizes[1]
    queue = [seed]
    for tile,i in queue:
        frame = chart(tile)
        for relative,j in transitions[frame[0],i]:
            neighbor = normalize(transform(relative,frame))
            if neighbor in tiles:
                if tiles[neighbor] != j:
                    return
            else:
                measure += sizes[chart(neighbor)[0]]
                if measure > volume:
                    return
                tiles[neighbor] = j
                queue.append((neighbor,j))
    if measure != volume:
        return
    bounds = {}
    for poly in tiles:
        x,y = zip(*(coordinates(p) for p in poly))
        bounds[poly] = min(x),max(x),min(y),max(y)
    for poly,other in product(tiles,repeat=2):
        a,b,c,d = bounds[poly]
        e,f,g,h = bounds[other]
        for x in range(int((a-f).ceil()),int((b-e).floor())+1):
            for y in range(int((c-h).ceil()),int((d-g).floor())+1):
                if (poly!=other or x or y) and not disjoint(poly,shift(other,x,y)):
                    return
    return tiles

if len(transitions)==sum(map(len,following)) and all(following) and forced:
    attempted = 0
    for u,v in sorted(combinations(sorted(translations),2),key=lambda pair:(abs(det(*pair)),pair)):
        if not det(u,v):
            continue
        attempted += 1
        cell = quotient(u,v,(natives[1],j))
        if cell:
            print("periodic construction", len(cell), u,v, flush=True)
            if args.geometry:
                data = {
                    "basis": [[float(x) for x in point] for point in (u,v)],
                    "faces": [[[float(x) for x in point] for point in tile] for tile in cell],
                    "kinds": [chart(tile)[0] for tile in cell],
                }
                args.geometry.write_text(json.dumps(data,indent=2)+"\n")
            break
    print("lattice candidates checked", attempted, flush=True)
