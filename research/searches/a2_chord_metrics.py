"""Exact interval and non-native contact test for the A2 movable chord design."""

from pathlib import Path
import json
import sys
from sage.all import QuadraticField, matrix, vector
from collections import Counter, defaultdict
import itertools as it

F = QuadraticField(3,'r')
r = F.gen()
# P a b c d 1, Q A B C D E 1
# 0 1 2 3      4 5 6 7 8
e = matrix.identity(F,10).rows()
a,b,c,d,A,B,C,D,E,u = e
base = [2*a-r*c-d+u, 2*b+c-r*d-r*u, 2*A-r*C-r*D+u, 2*B+C-D-2*E-r*u]
qpairs = [(i,i+1) for i in [5,6,7]]
ppairs = [(i,i+1) for i in [0,2]]
def oriented(pairs):
    return [word for pair in pairs for word in (pair,pair[::-1])]
def templates():
    for pp,qq,k,pq1,pq2 in it.product(oriented(qpairs),oriented(ppairs),(0,3),oriented(qpairs),oriented(ppairs)):
        edges = ((0,3),(4,8),(k,4),(3-k,8))
        yield (pp,qq,k,pq1,pq2), sorted((min(i,j),max(i,j)) for edge,match in zip(edges,(pp,qq,pq1,pq2)) for i,j in zip(edge,match) if i!=j)
def reduced():
    groups = {}
    for key, eqs in templates():
        mat = matrix(F,base+[e[i]-e[j] for i,j in eqs])
        ker = mat.right_kernel().basis_matrix()
        tup = tuple(tuple(row) for row in ker)
        groups.setdefault(tup,[]).append(key)
    return groups


def families(groups):
    for space, keys in groups.items():
        rows = [vector(F,row) for row in space]
        if not any(row[-1] for row in rows):
            continue
        base = next(row / row[-1] for row in rows if row[-1])
        if len(space)==1:
            assert not all(1 < x < 2 for x in base[:-1])
            continue
        assert len(space)==2
        move = next(row-row[-1]*base for row in rows if row-row[-1]*base)
        if any(m==0 and not 1<x<2 for x,m in zip(base[:-1],move[:-1])):
            continue
        intervals = [sorted(((1-x)/m,(2-x)/m)) for x,m in zip(base[:-1],move[:-1]) if m]
        lo,hi = max(k[0] for k in intervals),min(k[1] for k in intervals)
        if lo < hi:
            yield keys,base,move,lo,hi


def events(base,move,lo,hi):
    # All pair sums include single-side comparisons by cancelling one side.
    pairs = list(it.combinations_with_replacement(range(10),2))
    hits=set()
    for (i,j),(k,l) in it.combinations(pairs,2):
        intercept = base[i]+base[j]-base[k]-base[l]
        slope = move[i]+move[j]-move[k]-move[l]
        if slope and lo < -intercept/slope < hi:
            hits.add(-intercept/slope)
    return sorted(hits)


def candidates(base,move,lo,hi):
    last=lo
    for hit in events(base,move,lo,hi):
        yield (last+hit)/2,'open'
        yield hit,'event'
        last=hit
    yield (last+hi)/2,'open'


ANGLES = (120,90,120,90,120,120,90,120,120,120,150)
CYCLES = ((0,1,2,3,9),(4,5,6,7,8,9))


def inspect(lengths):
    ends = {}
    legs = defaultdict(set)
    for root,cycle in zip((0,5),CYCLES):
        for i,k in enumerate(cycle):
            x = lengths[k]
            n = len(cycle)
            ends[root+i,1] = (x,root+(i+1)%n)
            ends[root+(i+1)%n,-1] = (x,root+i)
            if ANGLES[root+i]==90:
                y=lengths[cycle[i-1]]
                legs[x].add(y)
                legs[y].add(x)
    partners={x:set(z for y in legs[x] for z in legs[y]) for x in list(legs)}
    orth = set()
    for x,y in it.permutations(legs,2):
        if any(x+u==y+v for u,v in it.product(partners[x],partners[y])):
            orth.add((x,y))
    def match(c,d):
        # c's positive ray vs d's negative ray, with intrinsic signs adjusted.
        x,a = ends[c]
        y,b = ends[d[0],-d[1]]
        if x==y:
            return 1
        if ANGLES[a]==ANGLES[b]==90 and (x,y) in orth:
            return 2
        return 0
    oriented=list(it.product(range(11),(-1,1)))
    def search(word,remaining):
        if remaining==0:
            if match(word[-1],word[0]):
                yield tuple(word)
            return
        for c in oriented:
            if ANGLES[c[0]]<=remaining and (not word or (word[0]<=c and match(word[-1],c))):
                yield from search(word+[c],remaining-ANGLES[c[0]])
    stars=set(search([],360))
    def pairs(star):
        for i,c in enumerate(star):
            yield c,star[(i+1)%len(star)]
    def far(c,d):
        return (ends[d[0],-d[1]][1],d[1]),(ends[c][1],c[1])
    def mandatory(c,d):
        if match(c,d)==2:
            return False
        return ANGLES[ends[c][1]]!=90 or ANGLES[ends[d[0],-d[1]][1]]!=90
    rounds=[len(stars)]
    while True:
        alive={pair for s in stars for pair in pairs(s)}
        updated={s for s in stars if all(not mandatory(c,d) or far(c,d) in alive for c,d in pairs(s))}
        if stars==updated:
            break
        stars=updated
        rounds.append(len(stars))
    absent=tuple(k for k,a in enumerate(ANGLES) if a!=90 and not any(k==j for s in stars for j,h in s))
    return rounds,absent


directions=[vector(F,[1,0])]
rot=matrix(F,[[r,-1],[1,r]])/2
for i in range(11):
    directions.append(rot*directions[-1])


def strict(poly):
    n = len(poly)
    return all(det(poly[(i+1)%n] - p, q-p) > 0
               for i,p in enumerate(poly) for q in poly if q != p and q != poly[(i+1)%n])


def det(x,y):
    return x[0]*y[1] - x[1]*y[0]


def separate(p,q):
    for poly,other in ((p,q),(q,p)):
        for i,a in enumerate(poly):
            if all(det(poly[(i+1)%len(poly)]-a,b-a)<=0 for b in other):
                return True
    return False


def polygon(headings, lengths):
    pts = [vector(F,[1,0])]
    for k,t in zip(headings,lengths,strict=True):
        pts.append(pts[-1]+t*directions[k])
    assert pts[-1]==pts[0] and strict(pts[:-1])
    return pts[:-1]


def exact(x):
    return str(x)


def emit(poly):
    return [[exact(x),exact(y)] for x,y in poly]


def pose(poly,anchor,target,hand,turn):
    x,y = directions[turn]
    m = matrix(F,[[x,-hand*y],[y,hand*x]])
    pts = [target+m*(p-poly[anchor]) for p in poly]
    if hand<0:
        pts.reverse()
    assert strict(pts)
    return pts


def local():
    lengths = vector(F,[128+31*r,115,-11+110*r,18+73*r,128+31*r,128+31*r,
                        18+73*r,44+43*r,115,92])/92
    assert all(1<x<2 for x in lengths[:-1])
    assert all(z.dot_product(lengths)==0 for z in base)
    assert len(set(lengths))==6
    sums=[x+y for x,y in it.combinations_with_replacement(set(lengths),2)]
    assert len(set(sums))==21
    proto = [polygon(h,[lengths[i] for i in cycle]) for h,cycle in
             zip(((2,5,7,10,0),(2,5,7,9,11,0)),CYCLES)]
    patches=[]
    for first,second in ((0,0),(0,1),(1,1)):
        faces=[proto[first],pose(proto[second],0,vector(F,[0,0]),1,6)]
        kinds=[first,second]
        assert separate(*faces)
        # Fill both gaps by full contact with both exposed flanks.
        for endpoint in (0,-1):
            target = faces[0][endpoint]
            assert target==faces[1][-1-endpoint]
            neighbors = (faces[0][1 if endpoint==0 else -2],
                         faces[1][-2 if endpoint==0 else 1])
            available = []
            for idx,poly in enumerate(proto):
                for anchor,hand,turn in it.product(range(len(poly)),(-1,1),range(12)):
                    p = pose(poly,anchor,target,hand,turn)
                    j = p.index(target)
                    if all(q in (p[j-1],p[(j+1)%len(p)]) for q in neighbors):
                        if all(separate(f,p) for f in faces):
                            available.append((idx,p))
            assert len(available)==1
            idx,p = available[0]
            faces.append(p)
            kinds.append(idx)
        assert sorted(kinds)==[0,0,1,1]
        patches.append(dict(kinds=kinds, faces=list(map(emit,faces))))
    return dict(lengths=list(map(exact,lengths)),prototypes=list(map(emit,proto)),
                patches=patches, pruning=inspect(lengths))


def record():
    groups = reduced()
    cases=[]
    for keys,intercept,slope,lo,hi in families(groups):
        runs=[]
        for t,kind in candidates(intercept,slope,lo,hi):
            rounds,missing=inspect(intercept+t*slope)
            assert missing
            runs.append(dict(sample=exact(t),type=kind,stars=rounds,missing=missing))
        cases.append(dict(templates=keys,low=exact(lo),high=exact(hi),
                          intercept=list(map(exact,intercept)),slope=list(map(exact,slope)),
                          runs=runs))
    return dict(nullity=dict(Counter(len(s) for s in groups for k in groups[s])),
                families=cases, local=local())


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1]/"certificates"/"a2-chord-metrics.json"
    result = record()
    raw = json.dumps(result,indent=2,sort_keys=True)+"\n"
    if sys.argv[1:]==["--check"]:
        assert raw==path.read_text()
    else:
        assert not sys.argv[1:]
        path.write_text(raw)
    print(result["nullity"],len(result["families"]),"families")
    print([x["kinds"] for x in result["local"]["patches"]])
