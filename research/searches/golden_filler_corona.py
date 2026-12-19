"""Exact fixed-metric carrier screening and first-corona replay."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path

from sage.all import QuadraticField, matrix, vector


K = QuadraticField(5, "r")
r = K.gen()
phi = (1 + r) / 2
assert r > 2
D = [(K(1), K(0)), (K(0), K(1))]
for _ in range(8):
    D.append(tuple(phi * b - a for a, b in zip(D[-2], D[-1])))


def advance(point, length, direction):
    return tuple(x + length * v for x, v in zip(point, D[direction % 10]))


def cross(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def edges(poly):
    return zip(poly, poly[1:] + poly[:1])


@lru_cache(maxsize=20000)
def disjoint(a, b):
    return any(all(cross(x, y, p) <= 0 for p in other)
               for poly, other in ((a, b), (b, a)) for x, y in edges(poly))


def rotate_min(poly):
    i = poly.index(min(poly))
    return poly[i:] + poly[:i]


def tile(slot, start, direction, length, angles):
    species, index, step = slot
    lens, corners = length[species], angles[species]
    points = []
    native_angles = {}
    for _ in lens:
        angle = corners[index] if step == 1 else corners[(index + 1) % len(lens)]
        native_angles[start] = angle
        points.append(start)
        start = advance(start, lens[index], direction)
        index = (index + step) % len(lens)
        next_angle = corners[index] if step == 1 else corners[(index + 1) % len(lens)]
        direction += 5 - next_angle
    assert start == points[0]
    return (species, rotate_min(tuple(points))), native_angles


def bank_data(length, angles):
    slots = [(s, i, d) for s in range(2) for i in range(len(length[s])) for d in (1, -1)]
    banks = [(slot,) for slot in slots]
    for p, q in product((x for x in slots if x[0] == 0), (x for x in slots if x[0] == 1)):
        _, i, d = q
        if angles[1][i if d == 1 else (i + 1) % 7] == 2:
            banks.append((p, q))
        if angles[1][(i + 1) % 7 if d == 1 else i] == 2:
            banks.append((q, p))
    by_total = {}
    data = []
    for bank in banks:
        widths = tuple(length[s][i] for s, i, _ in bank)
        row = bank, widths
        data.append(row)
        by_total.setdefault(sum(widths), []).append(row)
    return data, by_total


def choices(root_slot, start, direction, length, angles, data, by_total):
    options = {}
    for same_bank, own_widths in data:
        if root_slot not in same_bank:
            continue
        position = same_bank.index(root_slot)
        low = sum(own_widths[:position])
        high = low + own_widths[position]
        for opposite, widths in by_total[sum(own_widths)]:
            if len(same_bank) == len(opposite) == 2:
                if same_bank[0][0] == opposite[0][0] or own_widths[0] == widths[0]:
                    continue
            layer = []
            seen_labels = []
            offset = K(0)
            for (s, i, step), width in zip(opposite, widths):
                end = offset + width
                if max(low, offset) < min(high, end):
                    point = advance(start, end - low, direction)
                    layer.append(tile((s, i, -step), point, direction + 5, length, angles))
                    seen_labels.append(s)
                offset = end
            key = tuple(x for x, _ in layer), tuple(seen_labels)
            options[key] = layer, tuple(seen_labels)
    return tuple(options.values())


P, Q = 0, 1
STAR_TYPES = [
    ((P, 3), (P, 3), (Q, 4)),
    ((P, 3), (Q, 3), (Q, 4)),
    ((Q, 2), (Q, 4), (Q, 4)),
    ((P, 3), (P, 3), (Q, 2), (Q, 2)),
    ((P, 5), (P, 3), (Q, 2)),
    ((Q, 5), (P, 3), (Q, 2)),
]
STARS = tuple(Counter(star) for star in STAR_TYPES)


def compatible_star(point, placements):
    present = Counter()
    for (species, poly), angles in placements.items():
        if point in angles:
            present[species, angles[point]] += 1
        elif any(cross(a, b, point) == 0 and
                 all(min(x, y) <= z <= max(x, y) for x, y, z in zip(a, b, point))
                 for a, b in edges(poly)):
            present[species, 5] += 1
    return any(not (present - star) for star in STARS)


def corona(j, p, q, species):
    length = p, q
    angles = (3,) * 5, tuple(2 if i == 0 else 3 if i == j else 4 for i in range(7))
    banks, totals = bank_data(length, angles)
    root, root_angles = tile((species, 0, 1), (K(0), K(0)), 0, length, angles)
    point = K(0), K(0)
    direction = 0
    layers = []
    vertices = []
    for i, width in enumerate(length[species]):
        vertices.append(point)
        candidates = choices((species, i, 1), point, direction, length, angles, banks, totals)
        layers.append(tuple((layer, labels) for layer, labels in candidates
                            if all(disjoint(root[1], pose[1]) for pose, _ in layer)
                            and all(disjoint(a[0][1], b[0][1]) for a, b in combinations(layer, 2))))
        point = advance(point, width, direction)
        direction += 5 - angles[species][(i + 1) % len(length[species])]
    counts = tuple(map(len, layers))
    if not all(counts):
        return "missing-side", counts, 0
    visited = 0

    def extend(i, placements, labels, cost):
        nonlocal visited
        if i == len(layers):
            final_cost = cost + (labels[-1][-1] == labels[0][0])
            return (species != P or final_cost == 1) and compatible_star(vertices[0], placements)
        for layer, word in layers[i]:
            visited += 1
            new_cost = cost
            if species == P:
                new_cost += len(word) - 1 + (i > 0 and labels[-1][-1] == word[0])
                if new_cost > 1:
                    continue
            if species == Q and i == j and labels[-1][-1] == word[0]:
                continue
            added = {pose: a for pose, a in layer if pose not in placements}
            if any(not disjoint(a[1], b[1]) for a, b in product(added, placements)):
                continue
            merged = placements | added
            if i > 0 and not compatible_star(vertices[i], merged):
                continue
            if extend(i + 1, merged, labels + [word], new_cost):
                return True
        return False

    ok = extend(0, {root: root_angles}, [], 0)
    return "survives" if ok else "no-corona", counts, visited


def exact_values(record):
    return vector(K, [K(v.replace("s", "r")) for v in record["exact_parameters"][:12]])


def metric_samples(j, p, q):
    samples = set()
    for delta in metric_directions(j, p, q):
        for numerator in (-10, -1, 1, 10):
            metric = tuple(q + K(numerator) / 100 * delta)
            if min(metric) > 0:
                samples.add(metric)
    return sorted(samples)


def metric_directions(j, p, q):
    closure = matrix(K, D[:j] + D[j + 1:8]).transpose()
    shared = [i for i, x in enumerate(q) if x in p]
    for keep in combinations(shared, 4):
        system = closure.stack(matrix.identity(K, 7).matrix_from_rows(list(keep)))
        nullspace = system.right_kernel()
        if nullspace.dimension() == 1:
            yield nullspace.basis()[0]


def corner_filter(j, p, q):
    length = p, q
    angles = (3,) * 5, tuple(2 if i == 0 else 3 if i == j else 4 for i in range(7))
    data, totals = bank_data(length, angles)
    layers = []
    for i, width in enumerate(q):
        options = set()
        for same, own_widths in data:
            if (Q, i, 1) not in same:
                continue
            k = same.index((Q, i, 1))
            low = sum(own_widths[:k])
            high = low + width
            for other, widths in totals[sum(own_widths)]:
                if len(same) == len(other) == 2:
                    if same[0][0] == other[0][0] or own_widths[0] == widths[0]:
                        continue
                contacts = []
                offset = K(0)
                for (s, n, hand), w in zip(other, widths):
                    end = offset + w
                    if max(low, offset) < min(high, end):
                        left, right = angles[s][n], angles[s][(n + 1) % len(angles[s])]
                        if hand == -1:
                            left, right = right, left
                        contacts.append(((s, left if low == offset else 5),
                                         (s, right if high == end else 5)))
                    offset = end
                options.add((contacts[0][0], contacts[-1][1]))
        layers.append(options)

    def valid(i, left, right):
        if i == j and left[0] == right[0]:
            return False
        present = Counter(((Q, angles[Q][i]), left, right))
        return any(not (present - star) for star in STARS)

    for first in layers[0]:
        partial = {first[1]}
        for i, options in enumerate(layers[1:], 1):
            partial = {out for inc, out in options if any(valid(i, x, inc) for x in partial)}
        if any(valid(0, x, first[0]) for x in partial):
            return True
    return False


def line_strata(p, q, delta):
    p_affine = {(x, K(0)) for x in p}
    q_affine = set(zip(q, delta))
    prefixes = {(K(0), K(0))} | p_affine | q_affine
    prefixes.update((a + b, da + db) for (a, da), (b, db) in product(p_affine, q_affine))
    cuts = sorted({(b - a) / (da - db)
                   for (a, da), (b, db) in combinations(sorted(prefixes), 2) if da != db})
    for t in cuts + [cuts[0] - 1, cuts[-1] + 1] + [(a + b) / 2 for a, b in zip(cuts, cuts[1:])]:
        q_at_t = tuple(q + t * delta)
        if min(q_at_t) > 0:
            yield t in cuts, q_at_t


def replay():
    expected = {
        (2, "regular"): (32, 19, 8, 4),
        (2, "deformed"): (234, 212, 17, 13),
        (3, "regular"): (25, 9, 11, 7),
        (3, "deformed"): (220, 196, 19, 15),
    }
    rows = json.loads(Path("research/certificates/golden-filler-deformed.json").read_text())
    for j in (2, 3):
        regular_q = vector(K, [r if j == 2 else 2, 1, (3 - r) / 2, 1, 1, 1, 1])
        p = vector(K, [1] * 5)
        record = rows[j - 2]
        values = exact_values(record)
        controls = [("regular", p, regular_q), ("deformed", values[7:], values[:7])]
        for label, p, q in controls:
            for species in (P, Q):
                result = corona(j, tuple(p), tuple(q), species)
                print(j, label, species, result, flush=True)
                assert result[0] == "survives"
            outcomes = Counter()
            maximum = 0
            for sample in metric_samples(j, p, q):
                result = corona(j, tuple(p), sample, Q)
                maximum = max(maximum, result[2])
                outcomes[result[0]] += 1
                if result[0] == "survives":
                    result = corona(j, tuple(p), sample, P)
                    outcomes["P " + result[0]] += 1
            print(j, label, "sweep", dict(outcomes), "max Q branches", maximum, flush=True)
            assert outcomes == {"no-corona": 20}
            totals = Counter()
            survivors = set()
            for delta in metric_directions(j, p, q):
                for point, profile in line_strata(p, q, delta):
                    result = corner_filter(j, tuple(p), profile)
                    totals[point, result] += 1
                    if result:
                        assert point
                        survivors.add(profile)
            print(j, label, "affine line strata", dict(sorted(totals.items())), flush=True)
            remaining = []
            for profile in sorted(survivors):
                if all(corona(j, tuple(p), profile, kind)[0] == "survives" for kind in (Q, P)):
                    remaining.append(profile)
            other = [profile for profile in remaining if profile != tuple(q)]
            assert tuple(q) in remaining
            assert (totals[False, False], totals[True, False], totals[True, True],
                    len(remaining)) == expected[j, label]
            print(j, label, "point metrics", len(survivors), "non-control", other, flush=True)


if __name__ == "__main__":
    replay()
