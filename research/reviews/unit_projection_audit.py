"""Rebuild the four examples and terminal crown ranks from native directions."""
from base64 import b64decode
from collections import Counter
from itertools import product, combinations_with_replacement
from sage.all import QQ, CyclotomicField, PolynomialRing, matrix

# Angles are exterior turns in (60 degrees, parameter) units.
P = [(2,-2), (1,0), (1,1), (1,1), (1,0)]
examples = [
    ([(1,1),(0,3),(0,3),(1,1),(4,-8)], [(2,-4),(0,3),(3,-6),(-1,5),(-1,5),(3,-6),(0,3)],
     '++++.BgsVDhEMABcQExYBBRIDFAgEDQkPAgoH', (1,0), '045 135 144 234', 10),
    (P, [(1,1),(1,-2),(1,0),(0,3),(1,0),(1,-1),(1,-1)],
     '+++-.EgcKFg0UCwERDwIGEwQVCRcIAAwFDgMQ', (1,1), '035 114 123 222', 8),
    (P, [(1,1),(0,1),(1,0),(1,0),(1,0),(1,-2),(1,0)],
     '++++++.CwUPGh4BChYhEAYAHRMXAgkgGA0jGwcOEh8DFSIMBBkRCBwU', (2,1), '014 113 222 222', 9),
    (P, [(2,-2),(1,0),(0,1),(1,0),(1,1),(1,-1),(0,1)],
     '++--++--.JBAqKBYmFCANGC0bGQgfKwEjLx0GJQQnCQwhCywTLg4HGikRABUFFwMiAg8cCh4S',
     (0,1), '014 014 123 222', 6)
]
slots = (tuple(range(5)), tuple(range(5,12)))
directions = tuple(product(range(12), (-1,1)))


def along(t, n=1):
    i,d = t
    f = slots[i>=5]
    return (f[(f.index(i)+d*n)%len(f)],d)


def reverse(t):
    j,d = along(t)
    return (j,-d)


def rank(rows):
    return matrix(QQ, [[s.count(i) for i in range(12)] for s in rows]).rank()


def closure(face, beta):
    k = CyclotomicField(6)
    w = k.gen()
    x = PolynomialRing(k,'x').gen()
    poly = (3*x*x-(2*w-1)*x-3 if beta else
            w*x**8 + x**7 + x**4 + x + w.conjugate())
    edges = []
    a = b = 0
    for u,v in face:
        a += u
        b += v
        edges.append((a,b))
    assert (a,b) == (6,0)
    offset = min(b for a,b in edges)
    assert sum(w**a * x**(b-offset) for a,b in edges) % poly == 0


def gluing(blob, legal):
    signs, data = blob.split('.')
    mate = list(b64decode(data))
    fs = [slots[int(i*2>=len(signs))][::1] for i in range(len(signs))]
    vertices = []
    next_side = []
    for f,h in zip(fs, signs, strict=True):
        base = len(vertices)
        for j in range(len(f)):
            vertices.append(f[j if h=='+' else -j])
            next_side.append(base+(j+1)%len(f))
    size = len(vertices)
    assert len(mate) == size
    links = [{j} for j in range(size)]
    reached = {0}
    for j,k in enumerate(mate):
        assert mate[k] == j and k != j
        u = links[j] | links[next_side[k]]
        for x in u:
            links[x] = u
    for _ in vertices:
        reached.update({mate[i] for i in reached} | {next_side[i] for i in reached})
    assert len(reached) == size
    assert all(len(s) == 3 for s in links)
    present = {tuple(sorted(vertices[t] for t in s)) for s in links}
    assert present <= legal
    return present


def crowns(legal):
    # A neighbor's step is in the host's direction of travel.
    follow = {(h,a): [b for b in directions if
                      tuple(sorted((h,along(a)[0],b[0]))) in legal]
              for h in range(12) for a in directions}
    rings = set()
    for f,d in product(slots, (-1,1)):
        host = [along((f[0],d), j) for j in range(len(f))]
        def extend(w):
            if len(w) < len(host):
                for b in follow[host[len(w)][0], w[-1]]:
                    extend(w+(b,))
            elif w[0] in follow[host[0][0], w[-1]]:
                rings.add(tuple((h,w[j-1],w[j],w[(j+1)%len(w)]) for j,h in enumerate(host)))
        for b in directions:
            extend((b,))
    counts = [len(rings)]
    while True:
        records = {x for r in rings for x in r}
        keep = {r for r in rings if all(
            (reverse(b),along(c,-1),reverse(h),along(a)) in records for h,a,b,c in r)}
        if keep == rings:
            break
        rings = keep
        counts.append(len(rings))
    rows = {tuple(sorted((h[0],along(a)[0],b[0]))) for r in rings for h,a,b,c in r}
    return rows,counts


def check(index, p, q, code, projection, weighted, expected):
    for face in p,q:
        closure(face,index!=0)
    delta = [(1-u,-v) for u,v in p+q]
    labels = sorted(set(delta))
    x,y = projection
    outputs = {x*a+y*b for a,b in labels}
    assert len(outputs)+1 >= len(labels) and 0 in outputs
    assert len({abs(t) for t in outputs if t}) <= 8
    if not any((a or b) and x*a+y*b==0 for a,b in labels):
        assert delta.count((0,0)) >= 2 and len(outputs) < len(labels)
    legal = {s for s in combinations_with_replacement(range(12),3)
             if all(sum(delta[j][i] for j in s)==0 for i in (0,1))}
    counts = Counter()
    balanced = set()
    for t in weighted.split():
        lab = [labels[int(i)] for i in t]
        counts.update(lab)
        balanced.update(tuple(sorted(s)) for s in product(
            *[[j for j in range(12) if delta[j]==u] for u in lab]))
    assert counts == Counter(delta) and balanced <= legal and rank(balanced)==10
    actual = gluing(code,legal)
    if index == 0:
        rev = [(3-i)%5 if i<5 else 5+((5-i)%7) for i in range(12)]
        assert all(delta[i]==delta[j] for i,j in enumerate(rev))
        actual = {tuple(sorted(v)) for s in actual for v in product(*[(i,rev[i]) for i in s])}
        assert len(actual)==34 and rank(actual)==10
    rows,history = crowns(legal)
    assert actual <= rows and rank(rows)==expected
    print(index, len(legal), history, len(rows), rank(rows),flush=True)


if __name__ == '__main__':
    for i,rec in enumerate(examples):
        check(i,*rec)
