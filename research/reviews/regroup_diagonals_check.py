"""Independent exact census and set-packing check for the diameter-four sun."""

from collections import Counter, defaultdict
from functools import cache

from sage.all import AA, QQbar, CyclotomicField


def edges(polygon):
    return zip(polygon, polygon[1:] + polygon[:1])


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def sun():
    field = CyclotomicField(10)
    w = field.gen()
    phi = w + 1 / w
    embed = field.hom([QQbar.zeta(10)])
    origin = field(0)
    triangles = []
    for i in range(10):
        a, b = w**i, w**(i + 1)
        triangles.append((0, origin, a, b) if i % 2 else (0, origin, b, a))
    for _ in range(5):
        children = []
        for color, a, b, c in triangles:
            if color == 0:
                p = (a + phi * b) / phi**2
                children += [(0, c, p, b), (1, p, c, a)]
            else:
                q, r = (b + phi * a) / phi**2, (b + phi * c) / phi**2
                children += [(1, r, c, a), (1, q, r, b), (0, r, q, a)]
        triangles = children

    def area(a, b):
        return (a.conjugate() * b - a * b.conjugate()) / (w - 1 / w)

    def norm(a):
        return a * a.conjugate()

    def orient(a, b, c):
        determinant = AA(embed(area(b - a, c - a)))
        assert determinant
        return (a, b, c) if determinant > 0 else (b, a, c)

    scaled = [(a * phi**5, b * phi**5, c * phi**5) for _, a, b, c in triangles]
    outer = tuple(phi**5 * w**i for i in range(10))
    full_edges = Counter(e for p in scaled for e in edges(orient(*p)))
    assert max(full_edges.values()) == 1
    outside = [e for e in full_edges if e[::-1] not in full_edges]
    accounted = 0
    for x, y in edges(outer):
        intervals = sorted(tuple(AA(embed((v - x) / (y - x))) for v in (a, b))
                           for a, b in outside if area(y - x, a - x) == area(y - x, b - x) == 0)
        endpoint = 0
        for start, end in intervals:
            assert start == endpoint < end
            endpoint = end
        assert endpoint == 1
        accounted += len(intervals)
    assert accounted == len(outside)

    by_base = defaultdict(list)
    for a, b, c in scaled:
        by_base[frozenset((b, c))].append((a, b, c))
    atoms = []
    rhombs = 0
    for pieces in by_base.values():
        if len(pieces) == 1:
            a, b, c = pieces[0]
            assert norm(a - b) == norm(a - c) == 1
            assert (b, c) in outside or (c, b) in outside
            continue
        assert len(pieces) == 2
        (a, b, c), (d, _, _) = pieces
        assert a + d == b + c
        assert all(norm(v - x) == 1 for v in (a, d) for x in (b, c))
        rhombs += 1
        center = (b + c) / 2
        atoms.extend(orient(x, y, center) for x, y in edges((a, b, d, c)))
    assert rhombs == 430
    assert any(origin in t for t in atoms)
    atom_edges = Counter(e for t in atoms for e in edges(t))
    assert max(atom_edges.values()) == 1
    for a, b in atom_edges:
        if (b, a) in atom_edges:
            continue
        projected = -a / (b - a)
        ratio = AA(embed((projected + projected.conjugate()) / 2))
        if ratio <= 0:
            distance2 = norm(a)
        elif ratio >= 1:
            distance2 = norm(b)
        else:
            distance2 = (1 - (phi / 2)**2) * area(b - a, -a)**2 / norm(b - a)
        assert AA(embed(distance2)) > 81

    orthogonal = w - 1 / w

    def pair(real):
        a, _, b, _ = real.vector()
        a, b = 16 * (a - b), 16 * b
        assert 16 * real == a + b * phi and a.denominator() == b.denominator() == 1
        return int(a), int(b)

    def chart(p):
        return (*pair((p + p.conjugate()) / 2), *pair((p - p.conjugate()) / orthogonal))

    vertices = sorted({chart(p) for t in atoms for p in t})
    vertex_ids = {p: i for i, p in enumerate(vertices)}
    cells = [tuple(vertex_ids[chart(p)] for p in t) for t in atoms]
    return vertices, cells


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


def mul(a, b, c, d):
    return a * c + b * d, a * d + b * c + b * d


def sign(a, b):
    # Compare 2a+b against -b sqrt(5), without approximation.
    linear = 2 * a + b
    if b < 0:
        return -sign(-a, -b)
    if linear >= 0:
        return int(linear > 0 or b > 0)
    return 1 if 5 * b * b > linear * linear else -1


def cross(u, v):
    a, b, c, d = u
    e, f, g, h = v
    x, y = mul(a, b, g, h)
    z, t = mul(c, d, e, f)
    return x - z, y - t


@cache
def norm(u):
    a, b, c, d = u
    xx, xy = mul(a, b, a, b)
    yy, yz = mul(c, d, c, d)
    yx, yphi = mul(3, -1, yy, yz)
    return 4 * xx + yx, 4 * xy + yphi


def within(u, radius):
    a, b = norm(u)
    return sign(a - (32 * radius)**2, b) <= 0


def graph(vertices, cells):
    neighbors = [set() for _ in vertices]
    for t in cells:
        for i, j in edges(t):
            neighbors[i].add(j)
            neighbors[j].add(i)
    nearby = [0 for _ in vertices]
    for i, p in enumerate(vertices):
        for j in range(i):
            if within(sub(p, vertices[j]), 4):
                nearby[i] |= 1 << j
                nearby[j] |= 1 << i
    segments = [dict() for _ in vertices]
    supporting = {}

    @cache
    def continuation(i, j):
        direction = sub(vertices[j], vertices[i])
        choices = [k for k in neighbors[j] if k != i
                   and cross(direction, sub(vertices[k], vertices[j])) == (0, 0)]
        assert len(choices) < 2
        return choices[0] if choices else None

    @cache
    def last(i, j):
        k = continuation(i, j)
        return j if k is None else last(j, k)

    for i, p in enumerate(vertices):
        for j in neighbors[i]:
            direction = sub(vertices[j], p)
            left = sum(1 << k for k in indices(nearby[i])
                       if sign(*cross(direction, sub(vertices[k], p))) > 0)
            line = (last(j, i), last(i, j))
            before, end = i, j
            while end is not None and (1 << end) & nearby[i]:
                assert end not in segments[i]
                segments[i][end] = left
                supporting[i, end] = line
                before, end = end, continuation(before, end)
    assert sum(map(len, segments)) == 14160
    return nearby, segments, supporting


def polygons(nearby, segments):
    # Append only vertices strictly left of all earlier edges, and keep only
    # new edges that have all earlier vertices on their left.
    def walk(path, used, allowed):
        first, end = path[0], path[-1]
        if len(path) >= 5 and first in segments[end]:
            if not (used ^ (1 << first) ^ (1 << end)) & ~segments[end][first]:
                yield path
        for next_, left in segments[end].items():
            bit = 1 << next_
            if allowed & bit and not (used ^ (1 << end)) & ~left:
                yield from walk(path + (next_,), used | bit, allowed & left & nearby[next_])

    for i, out in enumerate(segments):
        larger = ~((1 << (i + 1)) - 1)
        for j, left in out.items():
            if j > i:
                yield from walk((i, j), (1 << i) | (1 << j), larger & left & nearby[j])


def placements(vertices, cells, nearby, segments, supporting):
    centroids = [tuple(map(sum, zip(*(vertices[i] for i in cell)))) for cell in cells]
    core = sum(1 << i for i, cell in enumerate(cells)
               if any(within(vertices[v], 5) for v in cell))
    assert core.bit_count() == 460

    @cache
    def interior(i, j):
        direction = sub(vertices[j], vertices[i])
        offset = tuple(3 * x for x in vertices[i])
        mask = 0
        for cell, center in enumerate(centroids):
            if sign(*cross(direction, sub(center, offset))) > 0:
                mask |= 1 << cell
        return mask

    @cache
    def distance(i, j):
        return norm(sub(vertices[i], vertices[j]))

    def signature(p):
        # Use the complete cyclic distance matrix, including all long chords.
        n = len(p)
        matrix = [[distance(i, j) for j in p] for i in p]
        first = min(matrix[i][(i + 1) % n] for i in range(n))
        return min(tuple(matrix[(s + t * k) % n][(s + t * (k + d)) % n]
                         for k in range(n) for d in range(1, n // 2 + 1))
                   for s in range(n) for t in (-1, 1) if matrix[s][(s + t) % n] == first)

    omitted = set()
    retained = defaultdict(set)
    counts = {}
    count = 0
    for p in polygons(nearby, segments):
        count += 1
        mask = -1
        for i, j in edges(p):
            mask &= interior(*supporting[i, j])
            if not mask & core:
                break
        if not mask & core:
            continue
        key = signature(p)
        counts[key] = len(p)
        sides = [sub(vertices[j], vertices[i]) for i, j in edges(p)]
        if len(p) == 5:
            periodic = any(cross(sides[i - 1], sides[(i + 1) % 5]) == (0, 0) for i in range(5))
        else:
            periodic = len(p) == 6 and all(not any(sub(sides[i], tuple(-x for x in sides[i + 3])))
                                           for i in range(3))
        if periodic:
            omitted.add(key)
        else:
            retained[key].add(mask)
    assert count == 87703, count
    assert Counter(counts[k] for k in omitted) == {5: 223, 6: 8}
    assert Counter(counts[k] for k in retained) == {5: 192, 6: 457, 7: 225, 8: 97, 9: 10, 10: 3}
    print(f"Verified {count} convex circuits and {len(retained)} retained classes.", flush=True)
    return core, list(retained.values())


def check_cover(core, shapes):
    universe = []
    cover = defaultdict(int)
    classes = []
    for masks in shapes:
        covered, group = 0, 0
        for mask in sorted(masks):
            bit = 1 << len(universe)
            for i in indices(mask):
                cover[i] |= bit
            covered |= mask & core
            group |= bit
            universe.append(mask)
        classes.append((covered, group))
    classes.sort(key=lambda row: row[0].bit_count(), reverse=True)

    @cache
    def conflicts(j):
        forbidden = 0
        for i in indices(universe[j]):
            forbidden |= cover[i]
        return forbidden

    def can_pack(left, allowed):
        if not left:
            return True
        options = min((allowed & cover[i] for i in indices(left)), key=int.bit_count)
        return any(can_pack(left & ~universe[j], allowed & ~conflicts(j)) for j in indices(options))

    pairs = 0
    for a, (first, group) in enumerate(classes):
        missing = core ^ first
        for second, other in classes[a:]:
            if second.bit_count() < missing.bit_count():
                break
            if missing & ~second:
                continue
            pairs += 1
            assert not can_pack(core, group | other), (first, second)
    assert pairs == 43086, pairs
    print(f"Verified {pairs} candidate pairs and zero covers of {core.bit_count()} atoms.")


if __name__ == "__main__":
    vertices, cells = sun()
    print(f"Verified the sun with {len(cells)} atoms and boundary clearance greater than nine.", flush=True)
    nearby, segments, supporting = graph(vertices, cells)
    print(f"Verified {sum(map(len, segments))} directed boundary segments.", flush=True)
    check_cover(*placements(vertices, cells, nearby, segments, supporting))
