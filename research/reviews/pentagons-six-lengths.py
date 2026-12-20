"""Independent check of the six-length implication. Run with assertions enabled."""
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from pathlib import Path

import z3

slots = range(10)


def move(i, step=1):
    return i - i % 5 + (i + step) % 5


def cycles(start):
    for i, d in product(range(start, start + 5), (1, -1)):
        yield tuple(move(i, d * k) for k in range(5))


def partitions(prefix="", n=0):
    if len(prefix) == 10:
        if n == 6:
            yield prefix
    elif 10 - len(prefix) >= 6 - n:
        for i in range(min(n + 1, 6)):
            yield from partitions(prefix + str(i), max(n, i + 1))


def unresolved(w):
    a, b = w[:5], w[5:]
    if set(a).isdisjoint(b) or any(sum(w.count(x) == 1 for x in t) >= 4 for t in (a, b)):
        return False

    def rails(t):
        for i in range(5):
            u = t[i:] + t[:i]
            yield {u[0], u[2]}, {u[1], u[3], u[4]}

    for (x, y), (v, z) in product(rails(a), rails(b)):
        if (x | v).isdisjoint(y | z):
            if len(y) == len(z) == 3:
                return False
            if max(len(y), len(z)) == 3 and (x.isdisjoint(v) or y.isdisjoint(z)):
                return False
    nbr = defaultdict(set)
    for i in slots:
        r, s = w[i], w[move(i)]
        nbr[r].add(s)
        nbr[s].add(r)
    count = [sum(bool(nbr[t[i]] & nbr[t[i-1]]) for i in range(5)) for t in (a, b)]
    return max(count) > 3 or min(count) == 3


def domain():
    todo = set(partitions())
    assert len(todo) == 22827
    words = set()
    while todo:
        w = min(todo)
        words.add(w)
        for a, b in product(cycles(0), cycles(5)):
            for p in (a+b, b+a):
                labels = {}
                todo.discard("".join(labels.setdefault(w[i], str(len(labels))) for i in p))
    rest = {w for w in words if unresolved(w)}
    assert len(words) == 208 and len(rest) == 128
    distinct = {w for w in rest if len(set(w[:5])) == len(set(w[5:])) == 5}
    assert distinct == {"0123402415"}
    return rest - distinct


def ray(x, y):
    return tuple(sorted((x, y)))


def links(w):
    # Flag 2i belongs to the initial corner of side i, 2i+1 to its terminal.
    # List both ways through each corner and all cyclically closed walks.
    paths = [()]
    for size in range(1, 5):
        paths = [p + ((a, b, i),) for p in paths for i in slots
                 for a, b in ((2*i, 2*move(i, -1)+1), (2*move(i, -1)+1, 2*i))
                 if not p or w[p[-1][1]//2] == w[a//2]]
        if size >= 3:
            for p in paths:
                if w[p[-1][1]//2] == w[p[0][0]//2]:
                    yield (tuple(sorted(i for _, _, i in p)),
                           tuple(sorted(ray(p[k-1][1], p[k][0]) for k in range(size))))


def cell(w, faces, mates):
    # Work with endpoints. The connected components of the corner adjacency
    # graph are the glued vertices. Multiplicities include loops.
    n = 5 * len(faces)
    assert n == len(mates) > 0
    assert all(type(f) is int and abs(f) in (1, 2) for f in faces)
    assert all(type(j) is int and 0 <= j < n for j in mates)
    corner, side = [], []
    for f in faces:
        v = 5 * (abs(f)-1)
        for i in range(5):
            corner.append(move(v, i if f > 0 else -i))
            side.append(move(v, i if f > 0 else -i-1))
    graph = [[] for _ in mates]
    for i, j in enumerate(mates):
        assert mates[j] == i != j and w[side[i]] == w[side[j]]
        graph[i].append(move(j))
        graph[move(j)].append(i)
    assert all(len(g) == 2 for g in graph)
    left = set(range(n))
    while left:
        todo, link = [min(left)], []
        while todo:
            u = todo.pop()
            if u in left:
                left.remove(u)
                link.append(corner[u])
                todo.extend(graph[u])
        yield link


def check(w, cells):
    s = z3.SolverFor("QF_LRA")
    a = [z3.Real(f"a{i}") for i in slots]
    for x in a:
        s.add(x > 0, x < 1)
    for base in (0, 5):
        s.add(sum(a[base:base+5]) == 3)
        for p in cycles(base):
            x, y, z, t, u = (a[i] for i in p)
            A, B, C, D, E = (w[i if p[1] == move(p[0]) else move(i, -1)] for i in p)
            # Rao Table 2 in the source order, both hands.
            s.add(x+y+z != 2)
            if C == E:
                s.add(x+y+t != 2)
            if D == E and B == C:
                s.add(z3.Or(x+y+t != 2, z3.And(2*u != 1, 3*u != 2)))
            if A == E and B != D:
                s.add(z3.Or(y != u, z != t))

    m, high = z3.Reals("m high")
    s.add(m > 0, high >= 0)
    weights, low = [], defaultdict(list)
    for k, (corners, rays) in enumerate(sorted(set(links(w)))):
        v = z3.Real(f"v{k}")
        weights.append(v)
        s.add(v >= 0, z3.Or(v == 0, sum(a[i] for i in corners) == 2))
        for r in rays:
            low[r].append(v)
    s.add(2*(sum(weights) + high) == 3*(1+m))

    # Total ray frequencies. Identify each ray with its mate at the far
    # endpoint. Nonnegative excess over low frequencies counts high rays.
    ends, excess = defaultdict(list), []
    for i, j in combinations_with_replacement(range(20), 2):
        if w[i//2] == w[j//2]:
            r = i, j
            total = z3.Real("t" + str(min(r, ray(i^1, j^1))))
            ends[i].append(total)
            ends[j].append(total)
            h = total - sum(low[r])
            s.add(h >= 0)
            excess.append(h)
    for i in range(20):
        s.add(sum(ends[i]) == (1 if i < 10 else m))
    s.add(sum(excess) >= 5*high, z3.Implies(high == 0, sum(excess) == 0))

    for faces, mates in cells:
        s.add(z3.Or([sum(a[i] for i in link) != 2 for link in cell(w, faces, mates)]))
    result = s.check()
    assert result == z3.unsat, (w, result, s.model() if result == z3.sat else None)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to verify the certificate")
    source = Path(__file__).resolve().parents[1] / "certificates" / "pentagon-six-lengths.json"
    data = json.loads(source.read_text())
    assert set(data) == domain()
    print(sys.version.split()[0], z3.get_version_string(), len(data), "words")
    print(Counter(map(len, data.values())))
    print(Counter(len(f) for cells in data.values() for f, m in cells))
    for w in sorted(data):
        check(w, data[w])
    print("All counterexample systems UNSAT")
