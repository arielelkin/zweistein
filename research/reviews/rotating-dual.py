"""Audit the patch, diagrams, witnesses and boundary sensitivity without CP-SAT."""
from collections import Counter, defaultdict
from functools import cache, cmp_to_key
from itertools import combinations, product
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'searches'))
check = runpy.run_path(str(ROOT / 'searches' / 'rotating-dual-check.py'))
board = check['B']


def cross(p, q):
    return p[0]*q[1] - p[1]*q[0]


def diff(p, q):
    return p[0]-q[0], p[1]-q[1]


def dist2(p, q):
    return sum(x*x for x in diff(p, q))


def cycle(points, origin):
    def compare(p, q):
        u, v = diff(p, origin), diff(q, origin)
        a, b = u < (0, 0), v < (0, 0)
        return a-b if a != b else cross(v, u)
    return sorted(points, key=cmp_to_key(compare))


# Right corner, long tip, short tip, in generation order.
template = [
    ((2,0),(0,0),(2,1)), ((2,0),(4,0),(2,1)), ((4,0),(4,2),(5,0)),
    ((4,1),(2,1),(4,2)), ((4,1),(2,1),(4,0))
]
S = 625
triangles = [((0,0),(2*S,0),(0,S))]
for _ in range(4):
    children = []
    for o, l, s in triangles:
        def point(x, y):
            v = tuple(a*10+(b-a)*(10-2*x-y)+(c-a)*(2*x-4*y)
                      for a,b,c in zip(o,l,s))
            assert all(t % 10 == 0 for t in v)
            return tuple(t//10 for t in v)
        children.extend(tuple(point(*v) for v in t) for t in template)
    triangles = children
pairs = defaultdict(list)
for i,(o,l,s) in enumerate(triangles):
    assert (dist2(o,l),dist2(o,s),dist2(l,s)) == (4*S,S,5*S)
    pairs[tuple(sorted((l,s)))].append(i)
assert Counter(map(len,pairs.values())) == {1:25,2:300}
pts = set().union(*triangles)
cells = []
fans = defaultdict(dict)
for i,k in sorted(v for v in pairs.values() if len(v)==2):
    # Find all boundary points by scanning all source endpoints.
    corners = set(triangles[i]+triangles[k])
    boundary = set()
    for t in (triangles[i],triangles[k]):
        a = t[0]
        for b in t[1:]:
            boundary.update(p for p in pts if min(a,b)<=p<=max(a,b)
                            and cross(diff(b,a),diff(p,a))==0)
    # Radial sort around the centroid of the four true vertices.
    cx,cy = map(sum,zip(*corners))
    ring = cycle([(4*x,4*y) for x,y in boundary], (cx,cy))
    c = [(x//4,y//4) for x,y in ring]
    cut = c.index(min(c))
    c = tuple(c[cut:]+c[:cut])
    for j,p in enumerate(c):
        assert cross(diff(p,c[j-1]),diff(c[(j+1)%len(c)],p))>=0
        fans[p][c[(j+1)%len(c)]] = (len(cells),j,c[j-1])
    cells.append(c)
assert cells == board.cells
closed = {}
for p, portions in fans.items():
    if {a for _,_,a in portions.values()} == set(portions):
        closed[p] = tuple(portions[q][:2] for q in cycle(portions,p))
assert closed.keys() == board.fans.keys()
for p,f in closed.items():
    assert any(f[i:]+f[:i]==board.fans[p] for i in range(len(f)))


@cache
def diagrams(lo, hi):
    """Select the face on [lo,hi], then fill each complementary sector."""
    if hi == lo+1:
        return ((),)
    out = []
    for count in range(1,hi-lo):
        for middle in combinations(range(lo+1,hi),count):
            face = (lo,)+middle+(hi,)
            for sectors in product(*(diagrams(a,b) for a,b in zip(face,face[1:]))):
                out.append((face,)+sum(sectors,()))
    return out


def chord_key(row):
    d = Counter(tuple(sorted((a,b))) for f in row for a,b in zip(f,f[1:]+f[:1]))
    chords = sorted(e for e,n in d.items() if n==2)
    return len(chords),chords


rows = {}
for m,n in ((4,3),(5,11),(6,45)):
    rows[m] = sorted(diagrams(0,m-1),key=chord_key)
    assert len(rows[m]) == n == len(check['patterns'](m))
    for row,other in zip(rows[m],check['patterns'](m)):
        assert set(row)==set(other)
        for j,ordered in enumerate(check['corners'](other)):
            ray = (j+1)%m
            for face in ordered:
                assert face[(face.index(j)+1)%len(face)] == ray
                ray = face[face.index(j)-1]
            assert ray==(j-1)%m and len(ordered)==sum(j in f for f in row)


def signature(c,row):
    """Canonical edge-labeled distance matrix for a dissected cell."""
    d = chord_key(row)[1]
    m = len(c)
    return min(tuple((dist2(c[i],c[j]),tuple(sorted((i,j))) in d)
                     for i,j in combinations([(a+t*b)%m for t in range(m)],2))
               for a in range(m) for b in (-1,1))


# Independently distinguish the six geometric classes by straight
# vertices and diagonal lengths of the quadrilateral after removing them.
classes = Counter()
for i,c in enumerate(cells):
    m = len(c)
    true = [p for j,p in enumerate(c)
            if cross(diff(c[j-1],p),diff(c[(j+1)%m],p))]
    assert len(true)==4
    rect = dist2(true[0],true[2])==dist2(true[1],true[3])
    kind = {(2,False):0,(2,True):1,(1,True):2,(1,False):3,
            (0,False):4,(0,True):5}[m-4,rect]
    assert kind==board.labels[i]
    classes[kind]+=1
    if m==5:
        for order in board.canon[i]:
            assert c[order[0]] not in true
            for row in check['choices'](i):
                d = sorted(tuple(sorted((order.index(a),order.index(b))))
                           for a,b in chord_key(row)[1])
                assert d in ([(0,2)],[(0,3)]) if rect else d==[(1,3),(1,4)]
assert classes==dict(enumerate((36,8,95,62,34,65)))
# Canonical vectors must never split a genuine isometry orbit.
seen = {}
for i,c in enumerate(cells):
    if board.labels[i] in (0,2,3):
        for row in rows[len(c)]:
            k = board.key(i,row)
            assert seen.setdefault(signature(c,row),k)==k


for n,line in zip((6,7),(ROOT/'certificates'/'rotating-dual.txt').read_text().splitlines(),strict=True):
    label,data = line.split()
    assert int(label)==n
    degree = Counter()
    faces = Counter()
    common = defaultdict(set)
    for i,(c,b) in enumerate(zip(cells,bytes.fromhex(data),strict=True)):
        row = rows[len(c)][b]
        if len(c)==5:
            common[board.labels[i]].add(signature(c,row))
        for f in row:
            faces[len(f)]+=1
            degree.update(c[j] for j in f)
            if n==7:
                a,b,t = (c[j] for j in f)
                assert cross(diff(b,a),diff(t,a))>0
    histogram = Counter(degree[p] for p in closed)
    if n==6:
        assert all(len(common[k])==1 for k in (2,3))
        assert histogram=={5:265,6:107} and faces=={3:545,4:150}
    else:
        assert histogram=={5:197,7:175} and faces=={3:845}
print('Geometry, fan cycles, face orders and both witnesses verified.')

# Reuse the reviewed propagation code but discard every constraint on a fan
# with at least one incident cell exposed along an outer supertriangle edge.
def margins(p):
    x,y = p
    return x,y,2*S-x-2*y


exposed = {i for i,c in enumerate(cells) if any(
    0 in tuple(u+v for u,v in zip(margins(p),margins(q)))
    for p,q in zip(c,c[1:]+c[:1]))}
board.fans = {p:f for p,f in closed.items() if all(i not in exposed for i,_ in f)}
assert (len(exposed),len(board.fans)) == (42,301)
print('Restricting to',len(board.fans),'fans')
for test in ('degrees','variability','test_angles'):
    check[test]()
