"""Independent orbit and obstruction checks plus fast/recursive differential."""
from ast import literal_eval
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path
import sys

from sympy import Matrix, Poly, Symbol, cyclotomic_poly

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "searches"))
import penrose_vertex_binary_low_rank as subject
from penrose_vertex_binary_rank import spaces
from penrose_vertex_lines import isolated, signatures


@cache
def group(word):
    edges = {frozenset((i, (i+1)%5)): x for i, x in enumerate(word)}
    return [p for p in permutations(range(5))
            if all(edges.get(frozenset((p[i], p[(i+1)%5]))) == x
                   for i, x in enumerate(word))]


@cache
def orbit(word, basis):
    return min(tuple(Matrix([[row[j] for j in p] + [row[-1]] for row in basis]).rref()[0])
               for p in group(word))


def roots(w, v):
    kernels, coronas = subject.roots(w, v, False)
    assert {orbit(w, k) for k in kernels} == {orbit(w, k) for k in spaces(w)}
    assert set(coronas) == {min(tuple(c[j] for j in p) for p in group(v))
                            for c in set(isolated(w, v))}
    # Compare tagged representatives on a strided subset of every kernel.
    sample = coronas[::max(1, len(coronas)//5)]
    stop = len(kernels)*len(sample)
    assert (set(subject.cases(w, v, kernels, sample, 0, stop, True)) ==
            set(subject.cases(w, v, kernels, sample, 0, stop, False)))
    return len(kernels)*len(coronas), stop


@cache
def nonreal(word, angles, h):
    # Rotate side 4 to direction 1. A real ratio requires Im(A conjugate(B))=0.
    turns = [sum(h-t for t in angles[:i+1]) for i in range(5)]
    x = Symbol("x")
    f = sum(x**((a-b)%(2*h))-x**((b-a)%(2*h))
            for a, i in zip(turns, word) if i == '0'
            for b, j in zip(turns, word) if j == '1')
    return not Poly(f, x).rem(Poly(cyclotomic_poly(2*h, x), x)).is_zero


def verify(w, v, points):
    if not points:
        return
    inventory = signatures(w, v)
    for z in sorted(points):
        h = z[-1]
        assert len(z) == 11 and sum(z[:5]) == sum(z[5:10]) == 3*h
        rows = [[1]*5+[0]*5, [0]*5+[1]*5]
        for s in inventory:
            if sum(z[i] for i in s) == 2*h:
                rows.append([s.count(i) for i in range(10)])
        # With straight coordinate fixed, rank ten forces this unique point.
        free = Matrix(rows).nullspace()
        if free:
            # Agree at the two ends of some corresponding edge.
            if w != v or not any(
                all(r[i] == r[5+p[i]] for r in [z, *free] for i in [j, (j+1)%5])
                for p in group(w) for j in range(5)
            ):
                print("open family", w, v, z)
            continue
        assert all(0 < i < h for i in z[:-1])
        if not (nonreal(w, z[:5], h) or nonreal(v, z[5:10], h)):
            if w == v and any(tuple(z[i] for i in p) == z[5:10] for p in group(w)):
                print("congruent", w, v, z)
            else:
                print("open point", w, v, z)


def logs(w, v, total):
    points = set()
    ends = []
    counts = Counter()
    for path in (HERE.parent/"certificates"/"penrose-vertex-binary-low-rank").glob(f"{w}-{v}-*.log"):
        lines = path.read_text().splitlines()
        if "--live" in sys.argv and (not lines or not lines[-1].startswith("complete")):
            continue
        a, b, i, j, n = lines[0].split()
        assert (a, b, int(n)) == (w, v, total)
        assert path.stem == f"{a}-{b}-{i}-{j}"
        assert 0 <= int(i) < int(j) <= total
        ends.append((int(i), int(j)))
        assert lines[-1].startswith('complete Counter(') and lines[-1].endswith(')')
        c = Counter(literal_eval(lines[-1][17:-1] or '{}'))
        assert sum(c.values()) <= int(lines[1].split()[1])
        rows = [literal_eval(line[9:]) for line in lines if line.startswith("survivor ")]
        assert len(rows) == c[0] == len(set(rows))
        counts.update(c)
        points.update(rows)
    ends.sort()
    assert all(j <= k for (_, j), (k, _) in zip(ends, ends[1:]))
    return points, sum(j-i for i, j in ends), counts


if __name__ == "__main__":
    for w, choices in subject.pairs.items():
        for v in choices:
            total, sample = roots(w, v)
            points, done, counts = logs(w, v, total)
            print(w, v, "coverage", done, total, "sample", sample, "points", len(points), counts, flush=True)
            verify(w, v, points)
            if "--complete" in sys.argv:
                assert done == total
    print("audit complete, inspect open cases above")
