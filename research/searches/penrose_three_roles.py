"""Enumerate all spoke patterns with three distinguished triangular roles."""
from itertools import product, permutations, combinations



def words(n):
    if n == 0:
        yield ()
    else:
        for prev in words(n-1):
            for i in range(max(prev,default=-1)+2):
                yield prev+(i,)


def labelings(n):
    for order in permutations(range(n)):
        for hand in product((0,1), repeat=n):
            yield tuple(2*i+(h^j) for i,h in zip(order,hand) for j in (0,1))


def canonical(x):
    labels = {}
    return tuple(labels.setdefault(i,len(labels)) for i in x)


def patterns(n):
    relabels = list(labelings(n))
    for block in words(2*n):
        sym = []
        for perm in relabels:
            y = canonical(block[i] for i in perm)
            if y < block:
                break
            if y == block:
                sym.append(perm)
        else:
            # At equal radius, equality of both endpoint radii forces equal Z
            # and equal Z forces equality of the other endpoint radius.
            groups = []
            for group in range(max(block)+1):
                opposites = sorted(set(block[i^1] for i,b in enumerate(block) if b == group))
                groups.append([dict(zip(opposites,s)) for s in permutations(range(5),len(opposites)) if 0 in s])
            for offsets in product(*groups):
                shifts = tuple(offsets[b][block[i^1]] for i,b in enumerate(block))
                if all(tuple(shifts[i] for i in perm)>=shifts for perm in sym):
                    yield block,shifts


def dimer_data(block,shift):
    n = len(block)//2
    R = range(2*n)
    maxima = {x:max(k for y,k in zip(block,shift) if y==x) for x in set(block)}
    def turn(z,m):
        return 10*block[z]+shift[z]+m
    def role(a,L,H):
        return a//2, (H,L) if a%2 else (L,H)
    anchors = [set(),set()]
    rep = {}
    for a,c in product(R,repeat=2):
        if a>c or c==a^1:
            continue
        for b,d,m in product(R,R,(1,2)):
            x = role(a,turn(d,m),turn(b^1,5-m))
            y = role(c,turn(b,m),turn(d^1,5-m))
            if a==c and x!=y:
                continue
            if any(v%10 <= maxima[v//10] for v in x[1]+y[1]):
                continue
            if periodic(block,(m,a,b,c,d)):
                continue
            key = (x,y) if a!=c else (x,)
            rep.setdefault(key,set()).add((m,a,b,c,d))
            anchors[m-1].add(key)
    return rep,anchors


def candidates(entries,anchors,n):
    # Generate by a thin and thick anchor then cover the remaining role.
    single = [set() for _ in range(n)]
    extra = {}
    for key in entries:
        x = key[0]
        if len(key)==1:
            single[x[0]].add(x)
        else:
            y = key[1]
            extra.setdefault((x,y[0]),set()).add(y)
            extra.setdefault((y,x[0]),set()).add(x)

    result = set()
    for a,b in product(*anchors):
        joined = dict(a+b)
        if any(joined[r]!=v for r,v in a):
            continue
        if len(joined)==n:
            result.add(tuple(sorted(joined.items())))
        elif len(joined)==n-1:
            r = next(i for i in range(n) if i not in joined)
            ext = single[r].copy()
            for v in joined.items():
                ext.update(extra.get((v,r),()))
            for d in ext:
                result.add(tuple(sorted((*joined.items(),d))))
        else:
            raise AssertionError("same role covers both rhomb types")
    return result


def source_graph():
    from penrose_spoke_geometry import color,rhombs,unit_angle,seams
    for phase in (0,1):
        m = []
        neighbors=[[] for p in rhombs]
        starts=[]
        for i,p in enumerate(rhombs):
            j = next(j for j in (0,1) if color[p[j]]==phase)
            starts.append(j)
            m.append(unit_angle(i,j))
        for pair in seams.values():
            if len(pair)!=2:
                continue
            for (i,j),(k,l) in (pair,pair[::-1]):
                neighbors[i].append(((j-starts[i])%4,k,(l-starts[k])%4))
        yield m,neighbors


def orientations(states):
    rows = [set() for _ in range(5)]
    for m,a,b,c,d in states:
        rows[m].update([(a,b,c,d),(c,d,a,b)])
        rows[5-m].update([(a^1,d^1,c^1,b^1),(c^1,b^1,a^1,d^1)])
    return rows


def periodic(block, s):
    m,a,b,c,d=s
    def same(i,j):
        return block[i] == block[j] and block[i^1] == block[j^1]
    return (same(a,b^1) and same(c,d^1)) or (same(a,d^1) and same(c,b^1))



def stars(g):
    m,neighbors=g
    return {(m[i],*(m[k] for u,k,v in sorted(E))):i for i,E in enumerate(neighbors) if len(E)==4}


def match(rows,star):
    m,*around=star
    return any(all(any(t[1-u%2]==s[u] for t in rows[neighbor])
                   for u,neighbor in enumerate(around)) for s in rows[m])



STARS = ((2,2,1,2,4), (1,2,2,1,3), (1,2,2,3,1), (1,2,2,3,3))


def audit():
    for graph in source_graph():
        witness = stars(graph)
        print("Rhomb indices in star order", [witness[s] for s in STARS])
    counts = [0]*5
    orbital = list(patterns(3))
    print("Triangle patterns", len(orbital))
    for block,shift in orbital:
        dimers,anchors = dimer_data(block,shift)
        for assignment in candidates(dimers,anchors,3):
            states = [s for k in (1,2) for sub in combinations(assignment,k)
                      for s in dimers.get(sub,())]
            rows = orientations(states)
            counts[0] += 1
            for i,star in enumerate(STARS):
                if not match(rows,star):
                    break
                counts[i+1] += 1
    print("Surviving assignments after zero through four stars",counts)
    assert counts[-1]==0


if __name__=="__main__":
    audit()
