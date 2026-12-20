"""Five-length coverage. Extend the independent six-length checker with flags."""
from collections import Counter, defaultdict
from itertools import product, combinations_with_replacement
from pathlib import Path
import runpy
import sys
import json

import z3

here = Path(__file__).resolve().parent
six = runpy.run_path(str(here / "pentagons-six-lengths.py"))
move, cycles, cell, ray = (six[k] for k in ("move", "cycles", "cell", "ray"))
slots = range(10)
special = "0012301134"
anchored = {"0012301442", "0012312413"}


def five(p="", n=0):
    if len(p) == 10:
        if n == 5:
            yield p
    else:
        for i in range(min(n+1, 5)):
            yield from five(p+str(i), max(i+1, n))


def marks(w):
    # A loop already gives a closed walk of length three. Test every
    # such walk, allowing the same length and the same edge repeatedly.
    for a, b in product(range(5), range(5, 10)):
        edges = {ray(w[i], w[move(i, -1)]) for i in slots if i not in (a, b)}
        if not any(all(ray(t[i-1], t[i]) in edges for i in range(3))
                   for t in product("01234", repeat=3)):
            return True
    return False


def domain():
    todo = set(five())
    assert len(todo) == 42525
    words = set()
    while todo:
        w = min(todo)
        words.add(w)
        for a, b in product(cycles(0), cycles(5)):
            for p in (a+b, b+a):
                labels = {}
                todo.discard("".join(labels.setdefault(w[i], str(len(labels))) for i in p))
    rest = {w for w in words if min(len(set(w[:5])), len(set(w[5:]))) == 4
            and six["unresolved"](w)}
    result = {w for w in rest if not marks(w)}
    print("orbit count, eligible after palette, remaining", len(words), len(rest), len(result))
    return result


def links(w):
    # Each sector uses the two native flags of one corner in either order.
    # Record the flags facing these in the neighbouring sectors.
    paths = [()]
    for size in range(1, 5):
        paths = [p + ((a, b, i),) for p in paths for i in slots
                 for a, b in ((2*i, 2*move(i, -1)+1), (2*move(i, -1)+1, 2*i))
                 if not p or w[p[-1][1]//2] == w[a//2]]
        if size < 3:
            continue
        for p in paths:
            if w[p[-1][1]//2] != w[p[0][0]//2]:
                continue
            obs = []
            for k, (a, b, i) in enumerate(p):
                x, y = p[k-1][1], p[(k+1)%size][0]
                if a == 2*i:
                    x, y = y, x
                obs.append((i, x, y))
            yield tuple(sorted(obs))


def condition(s, w, events):
    # Group the observed flags at each tile corner by the flag seen
    # opposite the native start of the chosen anchor side.
    for base in (0, 5):
        sides = range(base, base+5)
        cut = min(sides, key=lambda i: w.count(w[i]))
        labels = [r for r in range(20) if w[r//2] == w[cut]]
        edge, pop = defaultdict(list), defaultdict(list)
        for (i, x, y), values in sorted(events.items()):
            if i not in sides:
                continue
            parts = []
            for r in labels:
                if i == cut and y >= 0 and y != r:
                    continue
                if i == move(cut) and x >= 0 and x != r^1:
                    continue
                z = z3.FreshReal()
                s.add(z >= 0)
                parts.append(z)
                if x >= 0:
                    edge[r, move(i, -1), x^1].append(-z)
                if y >= 0:
                    edge[r, i, y].append(z)
                    pop[r, i].append(z)
            s.add(sum(parts) == sum(values))
        # Each tile with this anchor contributes one observation at every side.
        for r in labels:
            for i in sides:
                s.add(sum(pop[r, i]) == sum(pop[r, cut]))
        for terms in edge.values():
            s.add(sum(terms) == 0)


def pair(s, w, counts, h):
    # Generate the second inequality by reflecting both cycles as below.
    for f in (tuple(slots), tuple([5+(3-i)%5 for i in range(5)] +
                                [(3-i)%5 for i in range(5)])):
        names = {}
        for i in slots:
            j = i if f[0] == 0 else move(f[i], -1)
            names.setdefault(w[i], w[j])
            assert names[w[i]] == w[j]
        assert len(set(names.values())) == 5
        def name(t):
            return tuple(sorted(f[int(i)] for i in t))
        good = {name(t) for t in "0055 028 111 1111 126 337 4444 4499".split()}
        bad = sum(sum(vs)*sum(i in name("0124") for i in t)
                  for t, vs in counts.items() if t not in good)
        s.add(sum(counts[name("337")]) <= bad + sum(h[f[i]] for i in (0, 0, 2, 2, 6, 9)))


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
    counts, events = defaultdict(list), defaultdict(list)
    for k, obs in enumerate(sorted(set(links(w)))):
        v = z3.Real(f"v{k}")
        weights.append(v)
        s.add(v >= 0)
        counts[tuple(i for i, x, y in obs)].append(v)
        for i, x, y in obs:
            low[ray(2*move(i, -1)+1, x)].append(v)
            low[ray(2*i, y)].append(v)
            events[i, x, y].append(v)
    for c, vs in counts.items():
        s.add(z3.Or(sum(vs) == 0, sum(a[i] for i in c) == 2))
    s.add(2*(sum(weights) + high) == 3*(1+m))

    ends, excess = defaultdict(list), []
    h = [z3.Real(f"h{i}") for i in slots]
    for i, j in combinations_with_replacement(range(20), 2):
        if w[i//2] == w[j//2]:
            r = i, j
            total = z3.Real("t" + str(min(r, ray(i^1, j^1))))
            ends[i].append(total)
            ends[j].append(total)
            # Each ray is listed by both its sectors, even on a self-match.
            v = z3.FreshReal()
            s.add(v >= 0, 2*(total-v) == sum(low[r]))
            excess.append(v)
            for x, y in ((i, j), (j, i)):
                if x%2:
                    events[move(x//2), y, -1].append(v)
                else:
                    events[x//2, -1, y].append(v)
    for i in range(20):
        s.add(sum(ends[i]) == (1 if i < 10 else m))
    for i in slots:
        s.add(h[i] == sum(v for (j, x, y), vs in events.items() if j == i and x == -1 for v in vs))
    s.add(sum(excess) >= 5*high, z3.Implies(high == 0, sum(excess) == 0))
    if w in anchored:
        condition(s, w, events)
    if w == special:
        pair(s, w, counts, h)

    for faces, mates in cells:
        s.add(z3.Or([sum(a[i] for i in link) != 2 for link in cell(w, faces, mates)]))
    result = s.check()
    print(w, len(cells), result, flush=True)
    assert result == z3.unsat, (w, result, s.model() if result == z3.sat else None)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to verify the certificate")
    source = here.parent / "certificates"
    data = json.loads((source / "pentagon-five-more.json").read_text())
    print(sys.version.split()[0], z3.get_version_string(), len(data), "words")
    print(Counter(len(f) for cells in data.values() for f, m in cells))
    assert special not in data and anchored <= set(data)
    data[special] = json.loads((source / "five-1134.json").read_text())
    print("Special", Counter(len(f) for f, m in data[special]))
    assert set(data) == domain()
    for w in sorted(data, key=lambda w: (w != special, w not in anchored, w)):
        check(w, data[w])
    print("All counterexample systems UNSAT")
