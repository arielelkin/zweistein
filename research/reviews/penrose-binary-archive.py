"""Independent root-domain and archived-log cross-check."""

import ast
from collections import Counter
import hashlib
from itertools import product
import json
from math import lcm
from pathlib import Path
import sys
from zipfile import ZipFile

from sympy import Matrix

SEARCHES = Path(__file__).resolve().parents[1] / "searches"
sys.path.insert(0, str(SEARCHES))


def corners(word):
    return [(i, *sides) for i in range(5)
            for sides in {(word[i - 1], word[i]), (word[i], word[i - 1])}]


def sides(word, label):
    for i, x in enumerate(word):
        if x == label:
            j = (i + 1) % 5
            yield i, j, word[i - 1], word[j]
            yield j, i, word[j], word[i - 1]


def split_rows(word):
    atoms = corners(word)
    for label in sorted(set(word)):
        for edge_a, edge_b in product(sides(word, label), repeat=2):
            i, j, a, b = edge_a
            k, l, c, d = edge_b
            for (p, x, y), (q, f, g), (r, h, z) in product(atoms, repeat=3):
                if (x, y, f, z) == (a, c, b, d) and g == h:
                    yield (i, k, p), (j, l, q, r)


def corona_rows(w, v):
    atoms = corners(w)
    for edges in product(*(sides(w, label) for label in v)):
        choices = []
        for i, (start, _, after, _) in enumerate(edges):
            _, stop, _, before = edges[i - 1]
            options = {(stop, start)} if before == after else set()
            options.update((stop, start, j) for j, a, b in atoms
                           if (a, b) == (before, after))
            choices.append(options)
        for link in product(*choices):
            gains = {i for i, row in enumerate(link) if len(row) == 3}
            if len(gains) <= 2 and not any((i + 1) % 5 in gains for i in gains):
                yield tuple(tuple(sorted(row)) for row in link)


def symmetries(word):
    for base in range(5):
        for direction in (1, -1):
            order = tuple((base + direction * i) % 5 for i in range(5))
            if all(word[i] == word[order[i] if direction == 1 else order[(i+1) % 5]]
                   for i in range(5)):
                yield order


def keep_kernel(rows, word):
    for i in range(5):
        if all(r[i] == 0 for r in rows) or all(r[i] == r[5] for r in rows):
            return False
        for j in range(i):
            adjacent = (i - j) in (1, 4)
            if (adjacent or word[i] == word[j] or word[i-1] == word[j-1]) and all(
                    r[i] + r[j] == r[5] for r in rows):
                return False
    return any(r[5] for r in rows)


def orbit_key(matrix, word):
    return min(tuple(matrix[:, [*p, 5]].rref()[0]) for p in symmetries(word))


def board_patterns():
    from penrose_vertex_corona import rh, stars

    result = set()
    for star in stars:
        if len(star) > 5:
            continue
        word = tuple(rh[i][0] for i, _ in star)
        regions = [word]
        for first in range(len(word)):
            for last in range(first + 2, len(word)):
                if last - first < len(word) - 1:
                    regions.extend((word[first:last + 1], word[last:] + word[:first + 1]))
        for region in regions:
            result.add(min(r[i:] + r[:i] for r in (region, region[::-1])
                           for i in range(len(region))))
    return result


def independent_signatures(w, v, patterns):
    atoms = {1: corners(w), 0: [(i + 5, a, b) for i, a, b in corners(v)]}

    def chain(spec, indices, first_side, last_side):
        if not spec:
            if first_side == last_side:
                yield tuple(sorted(indices))
            return
        for i, a, b in atoms[spec[0]]:
            if a == last_side:
                yield from chain(spec[1:], (*indices, i), first_side, b)

    return {signature for pattern in patterns for i, a, b in atoms[pattern[0]]
            for signature in chain(pattern[1:], (i,), a, b)}


def verify_metric(survivor, signatures):
    from sage.all import AA, CyclotomicField, LaurentPolynomialRing, PolynomialRing, QQbar
    from sympy import linsolve, symbols

    w, v, angles = survivor
    assert w == v == "00001"
    variables = symbols("a:10")
    equations = [sum(variables[:5]) - 3, sum(variables[5:]) - 3]
    equations.extend(sum(variables[i] for i in sig) - 2 for sig in signatures
                     if sum(angles[i] for i in sig) == 2 * angles[-1])
    solution, = linsolve(equations, variables)
    for ends in ((5, 9), (9, 5)):
        if solution[0] == solution[ends[0]] and solution[4] == solution[ends[1]]:
            return "congruent species"

    parameter, = set.union(*(angle.free_symbols for angle in solution))
    center = [angle.subs(parameter, 0) for angle in solution]
    slope = [angle.diff(parameter) for angle in solution]
    lower, upper = 0, 1
    for a, b in zip(center, slope):
        if not b:
            assert 0 < a < 1
        else:
            left, right = sorted((-a / b, (1 - a) / b))
            lower, upper = max(lower, left), min(upper, right)
    assert lower < upper

    denominator = lcm(*(x.q for x in center + slope))
    field = CyclotomicField(2 * denominator)
    z = field.gen()
    x = LaurentPolynomialRing(field, "x").gen()

    def unit_sides(offset):
        directions = []
        turn0 = turn1 = 0
        for i in range(offset, offset + 4):
            turn0 += int((1 - center[i]) * denominator)
            turn1 -= int(slope[i] * denominator)
            directions.append(z ** turn0 * x ** turn1)
        return sum(directions)

    thick, thin = unit_sides(0), unit_sides(5)
    field_embedding = field.hom([QQbar.zeta(2 * denominator)], QQbar)
    ring = PolynomialRing(field, "Y")
    y = ring.gen()

    def ordinary(poly):
        return sum(coefficient * y ** (power - min(poly.dict()))
                   for power, coefficient in poly.dict().items()) if poly else ring.zero()

    conjugate_thick = sum(c.conjugate() * x ** (-n) for n, c in thick.dict().items())
    common = ordinary(thick - thin).gcd(ordinary(thick - conjugate_thick))
    assert common
    if common.degree() == 0:
        return "line closure polynomials"

    def exponential(t):
        return QQbar.zeta(2 * denominator * t.q) ** int(t.p)

    midpoint = exponential((lower + upper) / 2)
    arc_cosine = AA(exponential((upper - lower) / 2).real())
    forbidden = []
    for offset in (0, 5):
        for i in range(5):
            for j in range(i):
                if (i - j not in (1, 4)
                        and w[i] != w[j] and w[i - 1] != w[j - 1]):
                    continue
                a = center[offset + i] + center[offset + j]
                b = slope[offset + i] + slope[offset + j]
                if not b:
                    assert a != 1
                elif lower < (1 - a) / b < upper:
                    forbidden.append(exponential((1 - a) / b))

    algebraic_poly = PolynomialRing(QQbar, "Y")([field_embedding(c) for c in common.list()])
    for root in algebraic_poly.roots(multiplicities=False):
        if root * root.conjugate() != 1:
            continue
        if AA((root * midpoint.conjugate()).real()) <= arc_cosine or root in forbidden:
            continue
        ratio = -sum(field_embedding(c) * root ** n for n, c in thick.dict().items())
        assert not ratio.imag()
        assert AA(ratio.real()) <= 0 or ratio == 1, (survivor, ratio)
    return "line closure roots"


def main():
    from penrose_vertex_binary_low_rank import roots
    from penrose_vertex_binary_rank import pairs
    from penrose_vertex_corona import split, isolated
    from penrose_vertex_lines import signatures

    patterns = board_patterns()
    assert len(patterns) == 9

    with ZipFile(sys.argv[1]) as archive:
        manifest = json.loads(archive.read("manifest.json"))
        assert manifest["mode"] == "exact" and not manifest["partial"]
        assert Counter(archive.namelist()) == Counter(
            ["manifest.json", *(s["name"] for s in manifest["shards"])])
        assert {(s["thick"], s["thin"]) for s in manifest["shards"]} == {
            (w, v) for w, words in pairs.items() for v in words}
        all_survivors, inline = set(), Counter()
        for w, words in pairs.items():
            raw_split = {(tuple(sorted(a)), tuple(sorted(b))) for a, b in split_rows(w)}
            assert raw_split == set(split(w))
            keys = set()
            for a, b in sorted(raw_split):
                matrix = Matrix([[1]*5 + [-3], [a.count(i) for i in range(5)] + [-2],
                                 [b.count(i) for i in range(5)] + [-2]])
                rows = [tuple(row) for row in matrix.nullspace()]
                if keep_kernel(rows, w):
                    keys.add(orbit_key(Matrix(rows), w))
            for v in words:
                assert independent_signatures(w, v, patterns) == set(signatures(w, v))
                raw_coronas = set(corona_rows(w, v))
                assert raw_coronas == set(isolated(w, v))
                reduced = {min(tuple(c[i] for i in p) for p in symmetries(v))
                           for c in raw_coronas}
                kernels, coronas = roots(w, v, False)
                assert len(kernels) == len(keys)
                assert {orbit_key(Matrix(k), w) for k in kernels} == keys
                assert len(coronas) == len(reduced) and set(coronas) == reduced
                total = len(keys) * len(reduced)
                shards = sorted((s for s in manifest["shards"] if (s["thick"], s["thin"]) == (w, v)),
                                key=lambda s: s["first"])
                stop = 0
                for shard in shards:
                    first, last = shard["first"], shard["last"]
                    assert first == stop < last == min(first + 8192, total)
                    assert total == shard["total"]
                    assert shard["name"] == f"{w}-{v}-{first}-{last}.log"
                    data = archive.read(shard["name"])
                    assert hashlib.sha256(data).hexdigest() == shard["sha256"]
                    header, candidates, *body, complete = data.decode().splitlines()
                    assert header.split() == [w, v, str(first), str(last), str(total)]
                    label, number = candidates.split()
                    assert label == "candidates"
                    assert complete.startswith("complete Counter(") and complete.endswith(")")
                    counts = ast.literal_eval(complete[17:-1] or "{}")
                    survivors = [ast.literal_eval(line[9:]) for line in body
                                 if line.startswith("survivor ")]
                    assert counts.get(0, 0) == len(survivors)
                    assert sum(counts.values()) <= int(number)
                    all_survivors.update((w, v, z) for z in survivors)
                    inline.update({k: n for k, n in counts.items() if isinstance(k, str)})
                    stop = last
                assert stop == total
                print(w, v, len(raw_split), len(keys), len(raw_coronas), len(reduced), total)
        assert len(all_survivors) == 70 and inline.total() == 70858
        print(len(all_survivors), inline.total(), dict(inline))
        inventory = independent_signatures("00001", "00001", patterns)
        outcomes = Counter(verify_metric(survivor, inventory) for survivor in sorted(all_survivors))
        assert outcomes == Counter({"congruent species": 43, "line closure roots": 24,
                                    "line closure polynomials": 3}), outcomes
        print(dict(outcomes))


if __name__ == "__main__":
    main()
