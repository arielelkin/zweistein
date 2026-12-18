"""Exact single-instance check for research/lemmas/odd-area-forms.md."""
from itertools import product
from pathlib import Path
import runpy

from sage.all import AA, QQ, CyclotomicField, QQbar, matrix, vector


F = CyclotomicField(24)
z = F.gen()
embedding = F.hom([QQbar.zeta(24)])
angles = [[105]*4 + [120], [150]*2 + [120]*5]
slots = [[0, 1, 2, 3, 4], [1, 3, 0, 5, 0, 6, 4]]


def unit(k):
    u = z**k
    return vector(F, [(u + 1/u)/2, (u - 1/u)/(2*z**6)])


def headings(word):
    assert all(a % 15 == 0 for a in word)
    return [sum((180-a)//15 for a in word[1:j+1]) for j in range(len(word))]


directions = [headings(word) for word in angles]
assert directions == [[0, 5, 10, 15, 19], [0, 2, 6, 10, 14, 18, 22]]


def closure(k):
    m = matrix(F, 4, 7)
    for t, (directions_t, slots_t) in enumerate(zip(directions, slots, strict=True)):
        for f, label in zip(directions_t, slots_t, strict=True):
            m[2*t:2*t+2, label] += matrix([unit(k*f)]).transpose()
    return m


def check_polygons():
    prescribed = matrix.identity(F, 7).matrix_from_rows([1, 4, 5])
    m = closure(1).stack(prescribed)
    assert m.rank() == 7
    x = m.solve_right(vector(F, [0, 0, 0, 0, 1, QQ(11)/10, QQ(13)/10]))
    assert len(set(x)) == 7 and all(AA(embedding(t)) > 0 for t in x)
    for dirs, labels in zip(directions, slots, strict=True):
        v = [vector(F, [0, 0])]
        for f, label in zip(dirs, labels, strict=True):
            v.append(v[-1] + x[label]*unit(f))
        assert v.pop() == v[0]
        for a, b in zip(v, v[1:] + v[:1], strict=True):
            assert all(AA(embedding(matrix([b-a, t-a]).det())) > 0
                       for t in v if t != a and t != b)
    # This comparison to an older local screen is separate from the proof.
    cyclic = runpy.run_path(str(Path(__file__).with_name("cyclic-side-cover-2026-12-01.py")))
    corner_set = set(angles[0] + angles[1])
    assert min(corner_set) > 90
    stars = {s for s in product(corner_set, repeat=3) if sum(s) == 360}
    assert {tuple(sorted(s)) for s in stars} == {(105, 105, 150), (120, 120, 120)}
    together = {(a, b) for a, b, _ in stars}
    sides = [[(AA(embedding(x[label])), word[i], word[(i+1) % len(word)])
              for i, label in enumerate(row)]
             for row, word in zip(slots, angles, strict=True)]
    result = cyclic["examine_sides"](sides, together, set(), set(), stars)
    counts = [r["closing_endpoint_pairs"] for r in result]
    assert counts == [1, 1]
    print("Seven distinct positive lengths. Cyclic endpoint counts", counts)


def forms(t, k, w):
    # Both matrices are scaled by 4, including the imaginary skew part.
    h = matrix(F, 3)
    c = matrix(F, 3)
    row, dirs = slots[t], directions[t]
    for j in range(len(row)):
        for i in range(j):
            cosine, sine = unit(k*(dirs[j]-dirs[i]))
            m = w[row[i]].outer_product(w[row[j]])
            h += sine*(m + m.transpose())
            c -= cosine*(m - m.transpose())
    assert h == h.transpose() and c == -c.transpose()
    return h, vector(F, [c[1, 2], c[2, 0], c[0, 1]])


def equation(k):
    # Use the first three labels as coordinates, avoiding a basis convention.
    m = closure(k).stack(matrix.identity(F, 7).matrix_from_rows([0, 1, 2]))
    assert m.rank() == 7
    w = m.inverse()[:, 4:]
    assert w[:3, :] == matrix.identity(F, 3)
    a, u = forms(0, k, w)
    b, v = forms(1, k, w)
    h = a + b
    assert h.det() != 0
    if k == 1:
        sqrt2 = z**3 + z**-3
        sqrt3 = z**2 + z**-2
        d = (9*sqrt2 + 7*sqrt2*sqrt3)/6
        assert h[1, 2]**2 - h[1, 1]*h[2, 2] == d**2
        y = vector(F, [0, -h[1, 2] + d, h[1, 1]])
        assert any(y) and y*h*y == 0
        print("Original ternary area form is nonsingular and isotropic.")
    return vector(F, [u*h*u, 2*u*h*v, v*h*v, h.det()])


if __name__ == "__main__":
    check_polygons()
    system = matrix([equation(k) for k in (1, 5, 7, 11)])
    assert system.det() == -QQ(188416)/27
    print("Four-row determinant", system.det())
