"""Audit equilateral propagation and the binary incidence domain."""
from collections import Counter
from itertools import combinations, product
from unittest.mock import patch

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location("corona_review", Path(__file__).with_name("penrose_vertex_corona.py"))
review = module_from_spec(spec)
spec.loader.exec_module(review)
from penrose_vertex_expand import cuts
import penrose_vertex_eq as equal


def arc(a, b, x):
    return min(a, b) < x < max(a, b)


def matchings(n):
    chords = [(a, b) for a, b in combinations(range(n), 2) if 1 < b - a < n - 1]
    for k in range(n // 2 + 1):
        for edges in combinations(chords, k):
            if len({v for edge in edges for v in edge}) != 2 * k:
                continue
            if any(arc(a, b, c) != arc(a, b, d) for (a, b), (c, d) in combinations(edges, 2)):
                continue
            yield frozenset(edges)


def incident_rows(word, gain):
    # Explicitly traverse the five original sides starting at the gain.
    result = set()
    for side, sign in product(range(5), (1, -1)):
        ordered = [int(word[(side + sign * i) % 5]) for i in range(5)]
        old = {j: ordered[1 + (j - gain) % 4] for j in range(4)}
        result.add((ordered[0],) + tuple(old[i] for i in range(4)))
    return result


def canon(word):
    return min(t[i:] + t[:i] for t in (word, word[::-1]) for i in range(5))


def binary_domain():
    words = {"".join(word) for word in product("01", repeat=5)}
    names = {canon(word) for word in words}
    assert names == {canon(word) for word in (
        "00000", "00001", "00011", "00101", "11100", "11010", "11110", "11111")}
    assert {canon(word) for word in words if 0 < word.count("1") <= 2} == {
        "00001", "00011", "00101"}
    for n in {len(star) for star in review.subject.stars}:
        assert set(matchings(n)) == {
            frozenset(chords) for chords in cuts(n)
            if len({v for chord in chords for v in chord}) == 2 * len(chords)}
    for word in names:
        for j in range(4):
            observed = set()
            for hand in (word, word[::-1]):
                for k in range(5):
                    a, *r = map(int, hand[k:] + hand[:k])
                    observed.add((a, *r[-j:], *r[:-j]))
            assert observed == incident_rows(word, j)
    for word, expected in (("00001", 1), ("00011", 0), ("00101", 3)):
        dependent = {(c, d) for c, d in review.corona(word)
                     if tuple(d.count(i) for i in range(5)) ==
                        tuple(2 - 2 * c.count(i) for i in range(5))
                     and d[-1] - d[0] in (2, 3)}
        assert len(dependent) == expected
    print("binary necklaces, placement tables and all source link dissections verified")


def equilateral():
    independent = set(review.corona("00000"))
    assert independent == set(equal.split("00000"))
    A = list(equal.chambers())
    assert len(A) == 79

    # Compare independently evaluated Laurent sums directly with the
    # shifted polynomial evaluator, for both exponent signs.
    for c, d in A:
        X, Y, Z = equal.params(c, d)
        f, g, K, _, _, _ = equal.equations(c, d)
        z = K.gen()
        for sign, poly in ((1, f), (-1, g)):
            rows = [(0, 0, 0)]
            h = Z[-1]
            for i in range(4):
                a, b, k = rows[-1]
                rows.append((a - X[i], b - Y[i], k + h - Z[i]))
            offsets = [min(sign * v[i] for v in rows) for i in (0, 1)]
            shifted = sum(K(2)**(sign * a - offsets[0]) * K(3)**(sign * b - offsets[1])
                          * z**(sign * k) for a, b, k in rows)
            assert poly(2, 3) == shifted

    with patch.object(equal, "propagate", review.propagate):
        totals = Counter(equal.check(T, env) for c, d in A
                         for T, env in equal.solutions(c, d))
    assert totals == {0: 28, "supp": 22, 2: 4, 4: 2, 6: 2}
    print("equilateral independent propagation", totals)


if __name__ == "__main__":
    review.verify_board()
    binary_domain()
    equilateral()
