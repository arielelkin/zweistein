"""Finite incidence tests on the rotating patch. No external solver needed."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
from pinwheel_closure import pieces, adjacency, area2

def rotations(t):
    for seq in t, t[::-1]:
        for j in range(len(t)):
            yield seq[j:]+seq[:j]


@cache
def patterns(m):
    """Sets of pairwise noncrossing diagonals, in lexicographic layers."""
    ds = [e for e in combinations(range(m), 2) if 1 < e[1]-e[0] < m-1]
    result = []
    for size in range(m-2):
        for chords in combinations(ds, size):
            if any(a<c<b<d for (a,b),(c,d) in combinations(chords,2)):
                continue
            faces = [tuple(range(m))]
            for i,j in chords:
                face, = (f for f in faces if i in f and j in f)
                faces.remove(face)
                a,b = face.index(i),face.index(j)
                faces += [face[a:b+1], face[:a+1]+face[b:]]
            result.append(tuple(faces))
    return result


def corners(faces):
    m = 1+max(max(f) for f in faces)
    return tuple(tuple(sorted((f for f in faces if j in f),
                              key=lambda f:(f[(f.index(j)+1)%len(f)]-j)%m))
                 for j in range(m))


class Board:
    def __init__(self, depth):
        triangles, unit = pieces(depth,'native',True)
        graph, _ = adjacency(triangles,unit)
        def size(p,q):
            a,r = divmod(sum((x-y)**2 for x,y in zip(p,q))*5**(depth+1), unit**2)
            assert not r
            return a
        def signature(c):
            return tuple(size(p,q) for p,q in combinations(c,2))

        cells = []
        for i,adj in enumerate(graph):
            for j,a,b in adj:
                if i>=j or size(a,b)!=25:
                    continue
                assert a in triangles[i] and b in triangles[i]
                nxt = {}
                for k in (i,j):
                    for _,p,q in graph[k]:
                        if size(p,q)!=25:
                            nxt[p] = q
                    t = triangles[k]
                    for p,q in zip(t,t[1:]+t[:1]):
                        if size(p,q)!=25:
                            nxt.setdefault(p,q)
                c = [min(nxt)]
                while nxt[c[-1]]!=c[0]:
                    c.append(nxt[c[-1]])
                    assert len(c)<=6
                assert len(c)==len(nxt) and area2(c)==area2(triangles[i])+area2(triangles[j])
                cells.append(tuple(c))
        self.cells = cells
        keys = [min(signature(r) for r in rotations(c)) for c in cells]
        self.types = sorted(set(keys))
        self.labels = [self.types.index(s) for s in keys]
        self.canon = [[tuple(c.index(p) for p in r) for r in rotations(c) if signature(r)==s]
                      for c,s in zip(cells,keys)]
        fans = defaultdict(dict)
        for i,c in enumerate(cells):
            for j,p in enumerate(c):
                q = c[(j+1)%len(c)]
                assert q not in fans[p]
                fans[p][q] = i,j
        self.fans = {}
        for p,arcs in fans.items():
            first = q = min(arcs)
            walk = []
            while q in arcs:
                i,j = arcs[q]
                walk.append((i,j))
                q = cells[i][j-1]
                if q==first:
                    assert len(walk)==len(arcs)
                    self.fans[p] = tuple(walk)
                    break
                assert len(walk)<=len(arcs)
        print('depth',depth,'paired regions',sorted(Counter(self.labels).items()),
              'closed fans',len(self.fans),sorted(Counter(map(len,self.fans.values())).items()))

    def key(self,i,faces):
        deg = tuple(map(len,corners(faces)))
        return min(tuple(deg[j] for j in order) for order in self.canon[i])


B = Board(4)
print('canonical signatures',B.types)
allowed = [{k:tuple(f for f in patterns(len(c)) if B.key(i,f)==k)
            for k in sorted({B.key(i,f) for f in patterns(len(c))})}
           for i,c in enumerate(B.cells)]
special = {2:(2,1,1,2,1), 3:(1,3,1,2,2)}


def propagate(dom, check):
    work = set(B.fans)
    while work:
        p = work.pop()
        fan = B.fans[p]
        opts = tuple(frozenset(r[j] for r in dom[i]) for i,j in fan)
        keep = check(opts)
        if not keep[0]:
            return False
        for (i,j),s,t in zip(fan,keep,opts):
            if s!=t:
                dom[i] = tuple(r for r in dom[i] if r[j] in s)
                work.update(q for q in B.cells[i] if q in B.fans and q!=p)
    return True


def support(opts,ok):
    keep = [set() for _ in opts]
    for row in product(*opts):
        if ok(row):
            for x,s in zip(row,keep):
                s.add(x)
    return tuple(keep)


def degrees():
    @cache
    def check(n,opts):
        return support(opts, lambda row: sum(row) in (5,n) if n else sum(row)>=6)
    domains = [{key:tuple(tuple(map(len,corners(f))) for f in rows)
                for key,rows in tab.items()} for tab in allowed]
    all_rows = [sum(tab.values(),()) for tab in domains]
    def sweep(types,ns):
        for keys in product(*(allowed[B.labels.index(k)] for k in types)):
            choice = dict(zip(types,keys))
            dom = [tab[choice[k]] if k in choice else all_rows[i]
                   for i,(k,tab) in enumerate(zip(B.labels,domains))]
            for n in ns:
                if propagate(dom[:],lambda opts:check(n,opts)):
                    yield n,choice
    print('one T classes', [len(allowed[B.labels.index(k)]) for k in (2,3)])
    assert not list(sweep([2,3],[None]))
    survivors = list(sweep([2,3],range(5,17)))
    print('degree survivors',survivors)
    assert survivors==[(6,special)]
    assert all(len(choices(i))==({2:2,3:1}[k]) for i,k in enumerate(B.labels) if k in special)
    for key in allowed[B.labels.index(0)]:
        choice = special|{0:key}
        dom = [tab[choice[k]] if k in choice else all_rows[i]
               for i,(k,tab) in enumerate(zip(B.labels,domains))]
        assert not propagate(dom,lambda opts:check(6,opts))
    print('two T kite uniformity excluded')


def choices(i):
    k = B.labels[i]
    return allowed[i][special[k]] if k in special else patterns(len(B.cells[i]))


def variability():
    dom = [tuple(tuple((len(fs),sum(len(f)>3 for f in fs)) for fs in corners(faces))
                 for faces in choices(i)) for i in range(len(B.cells))]
    for d in (5,6):
        result = []
        for width in range(3):
            passes = []
            for a in range(d+1-width):
                def ok(row):
                    n,b = map(sum,zip(*row))
                    return n in (5,6) and (n!=d or a<=b<=a+width)
                if propagate(dom[:],lambda opts:support(opts,ok)):
                    passes.append(a)
            result.append(passes)
        print('valence range',d,result)
        assert result==[[],[],[0]]


def angles(word5,word6):
    @cache
    def fan_rows(m):
        return {tuple(s[a:b] for a,b in zip((0,)+cuts,cuts+(len(s),)))
                for t in (word5,word6) for s in rotations(t)
                for cuts in combinations(range(1,len(s)),m-1)}
    @cache
    def tables(faces):
        if any(len(f)>4 for f in faces):
            return ()
        return tuple(tuple((faces.index(f),len(f)) for f in fs) for fs in corners(faces))
    @cache
    def check(faces,opts):
        # 0 other, 1 right, 2 larger hexagon angle, 3 smallest hexagon
        # nonright. The two labels 2 and 3 are used only in the second pass.
        # At a triple disallow repeated rights or a large hexagon angle
        # together with any hexagon nonright. A quadruple needs all rights.
        keep = [set() for _ in opts]
        table = tables(faces)
        if not table:
            return keep
        avail = [tuple(w for w in o if len(w)==len(r) and
                       all(m==3 or a==1 for a,(i,m) in zip(w,r)))
                 for r,o in zip(table,opts)]
        if not all(avail):
            return keep
        totals = [[] for _ in faces]
        forbidden = {(1,1), (2,2), (2,3), (3,2)}
        def search(k):
            if k==len(order):
                return True
            j = order[k]
            for w in ([first] if k==0 else avail[j]):
                if any(m==3 and any((a,b) in forbidden for b in totals[i])
                       for a,(i,m) in zip(w,table[j])):
                    continue
                for a,(i,m) in zip(w,table[j]):
                    totals[i].append(a)
                found = search(k+1)
                for a,(i,m) in zip(w,table[j]):
                    totals[i].pop()
                if found:
                    keep[j].add(w)
                    return True
            return False
        for j,words in enumerate(avail):
            order = [j]+sorted((i for i in range(len(opts)) if i!=j),key=lambda i:len(avail[i]))
            for first in words:
                if first not in keep[j]:
                    search(0)
            if not keep[j]:
                break
        return keep
    dom = {p:fan_rows(len(fan)) for p,fan in B.fans.items()}
    active = {i for i,c in enumerate(B.cells) if all(p in dom for p in c)}
    index = {(i,j):k for fan in B.fans.values() for k,(i,j) in enumerate(fan)}
    queue = active.copy()
    while queue:
        i = queue.pop()
        c = B.cells[i]
        opts = tuple(frozenset(r[index[i,j]] for r in dom[p]) for j,p in enumerate(c))
        keep = [set() for _ in opts]
        for faces in choices(i):
            for good,new in zip(keep,check(faces,opts)):
                good.update(new)
        if not keep[0]:
            return False
        for j,(p,old,new) in enumerate(zip(c,opts,keep)):
            if new!=old:
                dom[p] = {r for r in dom[p] if r[index[i,j]] in new}
                queue.update(a for a,b in B.fans[p] if a!=i and a in active)
    return True


def test_angles():
    p = (1,0,1,0,0)
    cases = []
    for q in product(range(2),repeat=6):
        if sum(q) in (2,3) and min(rotations(q))==q:
            if angles(p,q):
                cases.append(q)
    print('right angle survivors',cases)
    assert cases==[(0,0,1,0,1,1)]
    for q in cases:
        for i,b in enumerate(q):
            if not b:
                word = tuple(3 if j==i else 1 if x else 2 for j,x in enumerate(q))
                assert not angles(p,word)
                print('hexagon obstruction',word)


def witnesses():
    path = Path(__file__).parents[1]/'certificates'/'rotating-dual.txt'
    data = [(int(n),bytes.fromhex(w)) for n,w in
            (line.split() for line in path.read_text().splitlines())]
    assert [n for n,_ in data]==[6,7]
    for n,word in data:
        assert len(word)==len(B.cells)
        rows = [patterns(len(c))[w] for c,w in zip(B.cells,word)]
        if n==6:
            assert all(row in choices(i) for i,row in enumerate(rows))
        else:
            assert all(len(f)==3 and area2([c[j] for j in f])>0
                       for c,row in zip(B.cells,rows) for f in row)
        degree = Counter(sum(sum(j in f for f in rows[i]) for i,j in fan)
                         for fan in B.fans.values())
        assert set(degree)=={5,n}
        print('degree witness',n,degree,Counter(len(f) for row in rows for f in row))


if __name__=='__main__':
    witnesses()
    degrees()
    variability()
    test_angles()
