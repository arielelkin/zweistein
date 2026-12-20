"""Independent finite check of distinct-whole.md. Python 3, assertions on."""
import ast
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from pathlib import Path

P = tuple(range(5))


def cyclic(word):
    for i in range(len(word)):
        yield word[i:] + word[:i]


def orbit(q):
    """Minimize over traversal and over all starting labels on P and Q."""
    # A missing length is a hole. Its local name can be restored by position.
    return min(tuple(labels[x] if x < 5 else 5 for x in t)
               for labels in (*cyclic(P), *cyclic(P[::-1]))
               for t in (*cyclic(q), *cyclic(q[::-1])))


def assignments(n):
    # First choose which P names will be shared. Then assign their locations.
    for k in range(6):
        for names in combinations(P, k):
            for positions in permutations(range(n), k):
                q = list(range(5, 5+n))
                for i, x in zip(positions, names):
                    q[i] = x
                yield tuple(q)


def read_certificate():
    cert = {}
    path = Path(__file__).parents[1] / 'certificates/pentagon-high-partner.txt'
    lines = iter(path.read_text().splitlines())
    for line in lines:
        if line.startswith(('6 [', '7 [')):  # Recompute summaries separately
            continue
        word, size, kind = line.rsplit(' ', 2)
        q = ast.literal_eval(word)
        assert all(x < 5 or x == 5+i for i, x in enumerate(q))
        assert len(set(q)) == len(q) and min(q) >= 0
        key = orbit(q)
        assert key not in cert
        cells = [] if kind == 'odd' else [ast.literal_eval(next(lines))
                                         for _ in range(int(kind))]
        assert cells or kind == 'odd'
        cert[key] = (q, int(size), cells)
    return cert


def star(w):
    # A corner is (species, incoming length, outgoing length).
    reflected = tuple((s, b, a) for s, a, b in reversed(w))
    return min(*cyclic(w), *cyclic(reflected))


def incidence(q):
    # Undirected multigraph on lengths, with corners as edges.
    around = defaultdict(set)
    step = defaultdict(list)
    for s, word in enumerate((P, q)):
        for a, b, *_ in cyclic(word):
            for x, y in ((a, b), (b, a)):
                around[s, x].add(y)
                step[x].append((s, y))
    assert all(len(v) == 2 for v in around.values())
    selections = []
    for bits in range(1 << (5+len(q))):
        x = {name for name in step if bits & (1 << name)}
        if len(x) != bits.bit_count() or any(len(x.intersection(t)) != 2 for t in (P, q)):
            continue
        if not any(a in x and b in x for a in x for _, b in step[a]):
            selections.append(x)
    assert selections

    # Try all walks with directed first ray, retaining repetitions.
    paths = [((s, x, y),) for x in step for s, y in step[x]]
    stars = set()
    for length in (2, 3, 4):
        paths = [w + ((s, w[-1][2], z),)
                 for w in paths for s, z in step[w[-1][2]]]
        if length >= 3:
            for w in paths:
                if w[0][1] == w[-1][2] and all(
                    sum(a in x for _, a, _ in w) == length-2 for x in selections
                ):
                    stars.add(star(w))

    # Each endpoint has one incident corner on each flank of a matched ray.
    # Record both possible senses of reading the same endpoint.
    arcs, need = {}, {}
    for w in stars:
        arcs[w], need[w] = set(), set()
        for (i, a, e), (j, f, b), *_ in cyclic(w):
            assert e == f
            (c,) = around[i, e] - {a}
            (d,) = around[j, e] - {b}
            arcs[w].update(((i, a, e, j, b), (j, b, e, i, a)))
            need[w].add((i, c, e, j, d))
    while True:
        endpoints = set().union(*(arcs[w] for w in stars))
        rejected = {w for w in stars if need[w] - endpoints}
        if not rejected:
            return stars, arcs, need
        stars -= rejected


def links(q, sign, masks):
    # Use oriented face boundaries. Each flag (face, edge, end) has two
    # involutions, one along the corner and one across the seam.
    assert sign in (-1, 1) and len(masks) == 5
    words = (P, P, q[::sign], q[::sign])
    corner, seam = {}, {}
    for f, word in enumerate(words):
        for a, b, *_ in cyclic(word):
            corner[f, a, 1] = (f, b, 0)
            corner[f, b, 0] = (f, a, 1)
            g = f ^ (masks[a] if a < 5 else 1)
            assert g != f and 0 <= g < 4 and a in words[g]
            for t in (0, 1):
                seam[f, a, t] = (g, a, 1-t)
    for inv in (corner, seam):
        assert len(inv) == 4*(5+len(q)) and all(inv[inv[u]] == u for u in inv)
    remaining = set(corner)
    cycles = set()
    vertices = 0
    while remaining:
        u = start = min(remaining)
        w = []
        while True:
            f, a, t = u
            v = corner[u]
            remaining.remove(u)
            remaining.remove(v)
            w.append((f//2, a, v[1]))
            u = seam[v]
            if u == start:
                break
        vertices += 1
        cycles.add(star(tuple(w)))
    assert vertices == 5+len(q)-4
    return frozenset(cycles)


def check(q, size, cells):
    stars, arcs, need = incidence(q)
    assert len(stars) == size
    if not stars:
        return 'empty', 0

    # Can one P tile assign a neighbor species to each side?
    options = {(a, i, b, j) for w in stars
               for (i, _, a), (s, _, b), (j, _, _), *_ in cyclic(w) if s == 0}
    options |= {(b, j, a, i) for a, i, b, j in options}
    possible = any(all((a, row[a], b, row[b]) in options for a, b, *_ in cyclic(P))
                   for row in product((0, 1), repeat=5))
    if not possible:
        assert cells == [] and all(i != j for _, i, _, j in options)
        return 'odd', 0

    assert cells
    maps = {links(q, sign, masks) for sign, masks in cells}
    corners = {(s, frozenset((a, b))) for s, word in enumerate((P, q))
               for a, b, *_ in cyclic(word)}
    feasible = []
    ordered = sorted(stars)
    for use in product((False, True), repeat=len(stars)):
        group = frozenset(w for w, flag in zip(ordered, use) if flag)
        if {(s, frozenset((a, b))) for w in group for s, a, b in w} != corners:
            continue
        if set().union(*(need[w] for w in group)) - set().union(*(arcs[w] for w in group)):
            continue
        assert any(cell <= group for cell in maps)
        feasible.append(group)
    minimal = {g for g in feasible if not any(h < g for h in feasible)}
    assert maps == minimal and len(minimal) == len(cells)
    return 'map', len(minimal)


def run():
    if not __debug__:
        raise RuntimeError('Enable Python assertions for this check.')
    cert = read_certificate()
    for n, total, expected, count in [(6, 4051, (43, 1, 4), 5), (7, 9276, (83, 0, 3), 4)]:
        raw = list(assignments(n))
        assert len(set(raw)) == len(raw) == total
        reps = {orbit(q): q for q in raw}
        tally = Counter()
        maps = 0
        for key, q in reps.items():
            rep, size, cells = cert.pop(key, (q, 0, None))
            assert rep in raw
            status, num = check(rep, size, cells)
            tally[status] += 1
            maps += num
        assert tuple(tally[k] for k in ('empty', 'odd', 'map')) == expected and maps == count
        print(n, len(raw), len(reps), dict(sorted(tally.items())), maps)
    assert not cert


if __name__ == '__main__':
    run()
