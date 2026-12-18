"""Audit mixed two-hub cases via explicit collapse involutions and CP-SAT."""

from collections import Counter
from fractions import Fraction
from functools import cache
import itertools as it
import json
from pathlib import Path

from verify_sphinx_sectors import triangles, hubs, flip
from verify_sphinx_chiral_hubs import infeasible, check_array


def collapses(alphabet):
    # Enumerate all additive complement patterns realizable by a subset
    # of one real plus one complex orbit or by two complex orbits.
    x, y = sorted({abs(k) for k in alphabet})
    first = {frozenset((x, flip(x)))}
    second = {frozenset((y, -y))}
    yield first
    yield second
    yield first | second
    if x % 2:
        for j in (y, -y):
            yield {frozenset((x, j)), frozenset((-x, -j))}


def face_pairs(alphabet):
    T = {min(triangles(t)) for t in it.product(alphabet, repeat=6)}
    pairs = set()
    for C in collapses(alphabet):
        choices = [t for t in T if sum(frozenset((t[i], t[i+3])) in C for i in range(3)) == 1]
        pairs.update(it.combinations(sorted(choices), 2))
    return sorted(pairs)


@cache
def incidence(w, step):
    E = Counter()
    for i in range(0, 6, step):
        a, b = w[i], w[(i+1) % 6]
        E[min((a, b), (flip(b), flip(a)))] += step
    return E


def intersects(q, p, a, b):
    # The open segments are disjoint if their supports differ.
    if q.keys() | p.keys() != a.keys() | b.keys():
        return False
    rows = [(p[k]-q[k], a[k]-b[k], a[k]-q[k]) for k in q.keys() | p.keys()]
    pivots = [(x, y, z) for x, y, z in rows if x or y]
    if not pivots:
        return all(not z for _, _, z in rows)
    x, y, z = pivots[0]
    for u, v, w in pivots:
        det = x*v-y*u
        if det:
            L = Fraction(v*z-y*w, det)
            R = Fraction(x*w-u*z, det)
            return (0 < L < 1 and 0 < R < 1 and
                    all(i*L+j*R == k for i, j, k in rows))
    return (min(x, 0)+min(y, 0) < z < max(x, 0)+max(y, 0) and
            all(x*k == i*z and y*k == j*z for i, j, k in rows))


def main():
    data = json.loads(Path("research/certificates/sphinx-chiral-hub-pairs.json").read_text())
    answers = {(tuple(A), tuple(q), tuple(p), *sorted((tuple(t), tuple(s)))): r
               for A, q, p, t, s, r in data}
    assert len(answers) == len(data)
    for A in [(2, 3, -3), (3, -3, 5, -5)]:
        c = Counter()
        for t, s in face_pairs(A):
            c["collapse"] += 1
            F = set(triangles(t)) | set(triangles(s))
            candidates = hubs(F)
            for q, p in it.combinations(candidates, 2):
                c["pairs"] += 1
                if not intersects(incidence(q, 1), incidence(p, 1),
                                  incidence(t, 2), incidence(s, 2)):
                    continue
                r = answers.pop((A, q, p, t, s))
                if isinstance(r, int):
                    assert 0 < r <= 3 and infeasible(q, F, r, p)
                    c[f"radius_{r}"] += 1
                else:
                    check_array(q, F, r, p)
                    c[f"index_{len(r[-1])}"] += 1
        print(A, dict(sorted(c.items())))
    assert not answers


if __name__ == "__main__":
    main()
