"""Audit raw roles, edge/angle indexing, cells and open boards for fan-variable."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
import json
import runpy

root = Path(__file__).resolve().parents[1]
checker = runpy.run_path(str(root / "searches/fan-variable-check.py"))


def decode(key):
    # Ordered H,C only. For the reverse role H=f, C=f-2.
    if key[1] == "p":
        p = [(0, 2)] + [(v % 5, (v + (2 if v < 5 else -2)) % 5)
                        for v in map(int, key[2:])]
        return p, [(0, 2)]
    other = [None, (1, 3), (2, 4), (0, 3), (1, 4), (2, 0), (3, 1), (4, 2)]
    return tuple([(0, 2)] + ([other[t]] if t else []) for t in map(int, key[1:]))


def images(roles, dual):
    for k, s in product(range(5), (1, -1)):
        yield frozenset(tuple((k + s*x) % 5 for x in (r[::-1] if dual else r))
                        for r in roles)


def coverage(n, keys):
    raw = [(h, c) for h, c in product(range(5), repeat=2) if (h-c) % 5 in (2, 3)]
    inputs = {(frozenset(p), frozenset(q)) for m in (3, 4) for i in range(1, m)
              for p in combinations(raw, i) for q in combinations(raw, m-i)}
    sizes = Counter()
    for key in keys:
        if int(key[0]) != n:
            continue
        p, q = decode(key)
        orbit = set()
        for dual in ([False, True] if n == 4 else [False]):
            for x, y in product(images(p, dual), images(q, dual)):
                orbit.update(((x, y), (y, x)))
        if not orbit & inputs:
            assert key in ("460", "470")
            continue
        assert orbit <= inputs
        inputs -= orbit
        sizes[len(orbit)] += 1
    assert not inputs
    print(n, "orbit sizes", sizes, "labeled pairs", sum(i*j for i, j in sizes.items()))


def native(base, h, c):
    r, = set(((h+1) % 5, (h-1) % 5)) & set(((c+1) % 5, (c-1) % 5))
    b, = set(((c+1) % 5, (c-1) % 5)) - {r}
    t, = set(((h+1) % 5, (h-1) % 5)) - {r}
    return tuple(base+i for i in (h, r, c, b, t))


def side(i, j):
    assert i//5 == j//5
    return max(i, j) if abs(i-j) == 4 else min(i, j)


def cell_equations(cell):
    faces, mates = cell
    corners, after = [], []
    for face in faces:
        origin = len(corners)
        corners.extend((abs(face)-1)*5 + (i*face//abs(face)) % 5 for i in range(5))
        after.extend(origin+(i+1) % 5 for i in range(5))
    labels = [side(x, corners[j]) for x, j in zip(corners, after)]
    components = list(range(len(labels)))
    pairs = set()
    for i, j in enumerate(mates):
        assert i != j and mates[j] == i
        pairs.add(tuple(sorted((labels[i], labels[j]))))
        u, v = components[i], components[after[j]]
        if u != v:
            components = [u if t == v else t for t in components]
    links = defaultdict(list)
    for vertex, angle in zip(components, corners, strict=True):
        links[vertex].append(angle)
    return pairs, {tuple(sorted(v)) for v in links.values()}


@cache
def board(n, L):
    # Corners on a square or a sixty degree lattice.
    offsets = [[(1, 0), (1, 1), (0, 1), (0, 0)]] if n == 4 else [
        [(0, 0), (1, -1), (1, 0)], [(1, -1), (0, 0), (0, -1)]]
    hubs, joints, edges, points = [], [], {}, defaultdict(list)
    for x, y, d in product(range(L), range(L), range(len(offsets))):
        vertices = [(x+i, y+j) for i, j in offsets[d]]
        ids = tuple(n*len(hubs)+i for i in range(n))
        if (x, y, d) == (L//2, L//2, 0):
            center = ids[0]
        hubs.append(ids)
        for t, v in enumerate(vertices):
            w = vertices[(t+1) % n]
            points[v].append(ids[t])
            pair = ids[t], ids[(t+1) % n]
            if (w, v) in edges:
                joints.append(pair+edges[w, v])
            edges[v, w] = pair
    q = 6 if n == 3 else 4
    rings = [tuple(row) for row in points.values() if len(row) == q]
    return hubs, joints, rings, center, n*len(hubs)


def row_masks(indices, rows, width):
    masks = [[0]*width for _ in indices]
    for k, row in enumerate(rows):
        for i, r in enumerate(row):
            masks[i][r] |= 1 << k
    return masks


def infeasible(count, r, center, constraints):
    # Each table uses a bit for each allowed row.
    def feasible(state):
        changed = True
        while changed:
            changed = False
            for ids, masks in constraints:
                allowed = -1
                for i, rows in zip(ids, masks):
                    permitted = 0
                    for a in state[i]:
                        permitted |= rows[a]
                    allowed &= permitted
                    if not allowed:
                        return False
                for i, rows in zip(ids, masks):
                    options = [a for a in state[i] if rows[a] & allowed]
                    if len(options) < len(state[i]):
                        changed = True
                        state[i] = options
        for i, values in enumerate(state):
            if len(values) > 1:
                return any(feasible(state[:i]+[[v]]+state[i+1:]) for v in values)
        return True

    for value in range(r):
        domains = [list(range(r))]*count
        domains[center] = [value]
        if not feasible(domains):
            return True
    return False


def audit(key, cells, bad):
    n = int(key[0])
    roles = [native(5*i, *r) for i, part in enumerate(decode(key)) for r in part]
    assert roles == checker["records"](key)
    for cell in cells:
        assert cell_equations(cell) == checker["checked_cell"](cell)
    R = range(len(roles))
    equations = {}
    for w in product(R, repeat=4):
        pairs, triples = set(), set()
        for i, j, k, l in (w, w[2:]+w[:2]):
            h, _, c, b, t = roles[i]
            g, r, _, _, _ = roles[j]
            _, _, _, B, T = roles[k]
            _, s, z, _, _ = roles[l]
            triples.add(tuple(sorted((t, r, B))))
            for a, d in [(side(t, h), side(g, r)), (side(c, b), side(s, z)),
                         (side(b, t), side(B, T))]:
                pairs.add(tuple(sorted((a, d))))
        assert (triples, pairs) == checker["joint_data"](roles, w)
        equations[w] = triples, pairs
    hubs = [(w, tuple(sorted(roles[i][0] for i in w))) for w in product(R, repeat=n)]
    q = 6 if n == 3 else 4
    corners = [(w, tuple(sorted(roles[i][2] for i in w))) for w in product(R, repeat=q)]
    for L, lengths, angles in bad:
        stars = set(map(tuple, angles))
        matches = [w for w, (a, p) in equations.items()
                   if a <= stars and all(lengths[i] == lengths[j] for i, j in p)]
        tokens = {w[:2] for w in matches}
        faces = [w for w, a in hubs if a in stars and
                 all((w[i-1], w[i]) in tokens for i in range(n))]
        vertices = [w for w, a in corners if a in stars]
        H, J, C, center, count = board(n, L)
        tables = []
        for rows, ids in ((faces, H), (matches, J), (vertices, C)):
            masks = row_masks(ids[0], rows, len(R))
            tables.extend((indices, masks) for indices in ids)
        assert infeasible(count, len(R), center, tables), (key, L)


if __name__ == "__main__":
    data = {}
    for stem in ("fan-variable", "fan-variable-extra"):
        data.update(json.loads((root / "certificates" / (stem + ".json")).read_text()))
    for n in (3, 4):
        coverage(n, sorted(data))
    counts = defaultdict(Counter)
    opens = defaultdict(Counter)
    for key, (cells, bad) in sorted(data.items()):
        group = (key[0], "split" if "p" in key else "initial"
                 if key[-1] == "0" or key[1:] == "55" else "two")
        counts[group].update(len(x) for x, _ in cells)
        opens[group].update(x for x, _, _ in bad)
        audit(key, cells, bad)
    for group in sorted(counts):
        print(group, counts[group], opens[group])
