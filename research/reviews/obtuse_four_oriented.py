"""Audit four-length coverage using oriented corners and mandatory occurrences."""
from base64 import b64decode
from collections import Counter, defaultdict
from functools import reduce
import json
from math import gcd
from operator import or_
from pathlib import Path

CERT = Path(__file__).resolve().parents[1] / 'certificates'
SIDES = (tuple(range(5)), tuple(range(5, 12)))
# Each token is the initial corner of a positively traversed side.
FACES = SIDES + (tuple(range(16, 11, -1)), tuple(range(23, 16, -1)))
NEXT = {j: f[(i+1) % len(f)] for f in FACES for i, j in enumerate(f)}
PREV = {j: i for i, j in NEXT.items()}
INDEX = {j: j if j < 12 else NEXT[j] - 12 for j in NEXT}


def points(bits):
    while bits:
        bit = bits & -bits
        yield bit
        bits -= bit


def union(masks):
    return reduce(or_, masks, 0)


def quotient(word, hands, mate):
    assert set(hands) <= {-1, 1} and len(hands) in (4, 6, 8, 12, 16)
    faces = []
    for i, hand in enumerate(hands):
        j = i // (len(hands)//2)
        f = [SIDES[j][hand*k] + 12*(hand == -1) for k in range(len(SIDES[j]))]
        faces.append(f)
    token = [x for f in faces for x in f]
    assert len(token) == len(mate)
    prev = []
    for f in faces:
        start = len(prev)
        prev.extend(start + (k-1) % len(f) for k in range(len(f)))
    visited, stack, stars = set(), [0], set()
    while stack:
        p = stack.pop()
        if p in visited:
            continue
        visited.add(p)
        q = mate[p]
        assert 0 <= q < len(mate) and p != q and mate[q] == p
        assert word[INDEX[token[p]]] == word[INDEX[token[q]]]
        stack.extend((q, prev[p]))
        a = mate[prev[p]]
        b = mate[prev[a]]
        assert a != p and mate[prev[b]] == p
        stars.add(tuple(sorted(token[x] % 12 for x in (p, a, b))))
    assert len(visited) == len(mate)
    return frozenset(stars)


def read():
    out = {}
    counts = Counter()
    for a, b, listings in json.loads((CERT/'obtuse-four.json').read_text())['solutions']:
        word = a+b
        assert word not in out
        out[word] = []
        for code in listings:
            faces, data = code.split('.')
            hands = [{'+':1, '-':-1}[h] for h in faces]
            out[word].append(quotient(word, hands, b64decode(data, validate=True)))
            counts[len(hands)] += 1
    assert len(out) == 1445 and counts == {4:2351, 6:48, 8:1119, 12:2, 16:22}
    return out


class Vertices:
    def __init__(self, word):
        self.sectors = {}
        self.eq = defaultdict(int)
        self.cover = [0]*13
        edges = defaultdict(int)
        choices = defaultdict(list)
        for q in NEXT:
            choices[word[INDEX[PREV[q]]]].append(q)
        follow = {p: choices[word[INDEX[p]]] for p in NEXT}
        # p crosses to the incoming side at q, q to that at r, r back to p.
        # Group cyclic rotations and whole-star reflection into one bit,
        # retaining all its absolute oriented sectors for support and crowns.
        for p in NEXT:
            for q in follow[p]:
                for r in follow[q]:
                    if p not in follow[r] or (p,q,r) != min((p,q,r), (q,r,p), (r,p,q)):
                        continue
                    u,v,w = ((k+12)%24 for k in (p,r,q))
                    if (p,q,r) > min((u,v,w), (v,w,u), (w,u,v)):
                        continue
                    bit = 1 << len(self.sectors)
                    star = tuple(sorted(x % 12 for x in (p,q,r)))
                    self.eq[star] |= bit
                    self.sectors[bit] = {(p,r,PREV[q]), (q,p,PREV[r]), (r,q,PREV[p]),
                                         (u,w,PREV[v]), (v,u,PREV[w]), (w,v,PREV[u])}
                    for i, _, k in self.sectors[bit]:
                        self.cover[i % 12] |= bit
                        edges[i,k] |= bit
                    if star[0] < 5 <= star[2]:
                        self.cover[12] |= bit
        self.full = (1 << len(self.sectors))-1
        # A physical seam has one initial endpoint on each face.
        self.pairs = sorted({tuple(sorted((edges[i,k],edges.get((k,i),0)))) for i,k in edges})

    def prune(self, mask):
        while mask:
            old = mask
            for x,y in self.pairs:
                if not x & mask:
                    mask &= ~y
                if not y & mask:
                    mask &= ~x
            if old == mask:
                break
        return mask

    def crowns(self, mask):
        paths = defaultdict(list)
        for bit in points(mask):
            for i,j,k in self.sectors[bit]:
                paths[i,j].append(k)
        rings = []
        for f in FACES:
            def extend(path):
                if len(path)==len(f):
                    if path[0] in paths[f[0],path[-1]]:
                        rings.append(tuple((p,path[i-1],path[i],path[(i+1)%len(f)])
                                           for i,p in enumerate(f)))
                    return
                for n in paths[f[len(path)],path[-1]]:
                    extend(path+(n,))
            for j in NEXT:
                extend((j,))
        return rings


def opposite(record):
    """Read the three consecutive contacts from the other side of the middle one."""
    p, before, across, after = record
    return (across, NEXT[after], p, PREV[before])


def peel(rings):
    while True:
        yield rings
        ok = {opposite(x) for r in rings for x in r}
        smaller = [r for r in rings if all(x in ok for x in r)]
        if len(smaller) == len(rings):
            break
        rings = smaller


def balanced(rings):
    from sage.all import QQ, matrix
    rows = defaultdict(Counter)
    for i, r in enumerate(rings):
        for x in r:
            rows[x][i] += 1
            rows[opposite(x)][i] -= 1
    m = [[row[i] for i in range(len(rings))]+[0] for row in rows.values()]
    m += [[int(len(r)==n) for r in rings]+[1] for n in (5,7)]
    for row in matrix(QQ,m).echelon_form():
        if row[-1] and all(x*row[-1] <= 0 for x in row[:-1]):
            return False
    return True


# Affine coordinates u=(theta-135)/45. X[i] gives the numerator of u_i,
# X[12] the common denominator as a constant form. Eliminate a free coordinate
# by substitution, testing the range of each new u_i on the open unit cube.
def restrict(X, row):
    if not any(row):
        return X
    if abs(row[-1]) >= sum(map(abs,row[:-1])):
        return None
    j = next(i for i,c in enumerate(row) if c)
    a = row[j]
    temp = []
    for u in X:
        b = u[j]
        v = tuple(a*c-b*d for c,d in zip(u,row)) if b else tuple(a*c for c in u)
        temp.append(v[:j]+v[j+1:])
    D = abs(temp[12][-1])
    if any(abs(v[-1]) >= D + sum(map(abs,v[:-1])) for v in temp[:12]):
        return None
    if D > 1024:
        g = gcd(*(gcd(*u) for u in temp))
        temp = [tuple(c//g for c in u) for u in temp]
    return tuple(temp)


def condition(X, star):
    a,b,c = star
    return tuple(x+y+z+w for x,y,z,w in zip(X[a],X[b],X[c],X[12]))


def start():
    X = tuple(tuple(int(i==j) for j in range(13)) for i in range(13))
    # sum u_i = -3 on pentagon, -1 on heptagon
    X = restrict(X, (1,)*5+(0,)*7+(3,))
    return restrict(X, (0,)*4+(1,)*7+(1,))


def mirrors(word):
    for f in SIDES:
        for i in range(len(f)):
            if sum(word[j] != word[f[i-k-1]] for k,j in enumerate(f)) == 2:
                yield [(j,f[i-k]) for k,j in enumerate(f) if j < f[i-k]]


def pair_contradiction(X):
    # Compare ranges of two dependent coordinates after eliminating a
    # common free coordinate. Both must stay in the open unit interval.
    for i,u in enumerate(X[:12]):
        for v in X[:i]:
            for a,b in zip(u[:-1],v[:-1]):
                if a and b:
                    lo = abs(b*u[-1]-a*v[-1])
                    hi = abs(X[12][-1])*(abs(a)+abs(b))
                    if lo >= hi + sum(abs(b*x-a*y) for x,y in zip(u[:-1],v[:-1])):
                        return True
    return False


def verify(word, certs):
    V = Vertices(word)
    assert all(all(V.eq.get(e) for e in t) for t in certs)
    masks = [union(V.eq[e] for e in t) for t in certs]
    sym = list(mirrors(word))
    counts = Counter()

    def visit(X, allowed):
        counts['nodes'] += 1
        if any(all(X[i] == X[j] for i,j in pairs) for pairs in sym):
            counts['reflected'] += 1
            return
        if word == '001120222203' and X[6] == X[10] and X[7] == X[9] and X[5] != X[11]:
            counts['chord'] += 1
            X = restrict(X, tuple(x-y for x,y in zip(X[5], X[11])))
            if X is None:
                return
        known = 0
        groups = {}
        for eq,mask in V.eq.items():
            if mask & allowed:
                row = condition(X,eq)
                if not any(row):
                    known |= mask
                elif abs(row[-1]) >= sum(map(abs,row[:-1])):
                    allowed &= ~mask
                else:
                    g = gcd(*row)
                    if next(c for c in row if c) < 0:
                        g = -g
                    row = row if g==1 else tuple(c//g for c in row)
                    if row not in groups:
                        groups[row] = 0
                    groups[row] |= mask
        children = {}
        for row, mask in groups.items():
            child = restrict(X,row)
            if child is None:
                allowed &= ~mask
            else:
                children[row] = child
        allowed = V.prune(allowed)
        if not all(allowed & x for x in demands):
            return
        missing = [d for d in demands if not d & known & allowed]
        if any(m & known == m for m in masks):
            counts['quotient'] += 1
            return
        # If every obligation has an implied option, test all implied crowns.
        # Failing this test forces at least one new equation in any real tiling.
        if missing:
            target = min(missing, key=lambda x: sum(bool(x & m & allowed) for m in groups.values()))
        else:
            counts['complete'] += 1
            if any(all(not any(condition(X,e)) for e in t) for t in certs):
                counts['quotient'] += 1
                return
            basis = V.prune(allowed & known)
            rings = list(peel(V.crowns(basis)))[-1] if all(x & basis for x in demands) else []
            if any(any((p%12 < 5) != (k%12 < 5) for p,j,k,l in r) for r in rings):
                if pair_contradiction(X):
                    counts['pair'] += 1
                    return
                assert not balanced(rings), (word,X,len(rings))
                counts['flow'] += 1
            target = allowed
        for row,mask in groups.items():
            if mask & target & allowed:
                visit(children[row], allowed)
                allowed = V.prune(allowed & ~mask)
                if not all(allowed & x for x in demands):
                    return

    available = V.prune(V.full)
    demands = tuple(V.cover)
    # Reindex an equilateral pentagon so a mixed vertex uses corner 0.
    # In the largest case use an occurrence of heptagon corner 8 for this.
    if word.startswith('00000'):
        demands += (V.cover[12] & V.cover[0],)
    if word == '000000010203':
        assert all(eq[0] < 5 for eq,m in V.eq.items() if m & available & V.cover[8])
        demands += (V.cover[8] & V.cover[0],)
    if all(x & available for x in demands):
        visit(start(),available)
    return counts


def words():
    # Restricted growth strings of four classes, with the first five slots
    # already canonical. Remove isomorphic words by the dihedral product.
    def extend(u, n):
        if len(u) == n:
            yield u
            return
        for c in '0123'[:int(max(u))+2]:
            yield from extend(u+c, n)

    def orbit(u):
        for v in (u,u[::-1]):
            for k in range(len(u)):
                yield v[k:]+v[:k]

    def name(w):
        labels = {}
        return ''.join(labels.setdefault(c,str(len(labels))) for c in w)

    seen = set()
    for a in extend('0',5):
        if a != min(name(u) for u in orbit(a)):
            continue
        for w in extend(a,12):
            if w in seen or '3' not in w or not set(a) & set(w[5:]):
                continue
            seen.update(name(u+v) for u in orbit(a) for v in orbit(w[5:]))
            yield w


def count(word, host):
    """Trace of a product of four-state transfer matrices, all minus unmixed."""
    def trace(labels):
        paths = {(c,c):1 for c in '0123'}
        for edge in word[host[0]:host[-1]+1]:
            result = Counter()
            for u, v in labels[edge]:
                for start in '0123':
                    if (start,u) in paths:
                        result[start,v] += paths[start,u]
            paths = result
        return sum(paths.get((c,c),0) for c in '0123')

    both, own = defaultdict(list), defaultdict(list)
    for k in NEXT:
        v = (word[INDEX[NEXT[k]]], word[INDEX[PREV[k]]])
        both[word[INDEX[k]]].append(v)
        if k%12 in host:
            own[word[INDEX[k]]].append(v)
    return trace(both)-trace(own)


def run():
    from multiprocessing import Pool
    cert = read()
    palettes = list(words())
    assert len(palettes) == 6355
    jobs = [(count(w,SIDES[0])*count(w,SIDES[1]),w) for w in palettes]
    eligible = [w for n,w in sorted(jobs, reverse=True) if n]
    assert set(cert) <= set(eligible)
    assert len(eligible) == 3275 and sum(n for n,w in jobs) == 4423026625
    print(len(palettes),len(eligible),sum(n for n,w in jobs),flush=True)
    total = Counter()
    with Pool(4) as pool:
        for c in pool.starmap(verify,[(w,cert.get(w,[])) for w in eligible],chunksize=1):
            total.update(c)
    print(total)


if __name__ == '__main__':
    run()
