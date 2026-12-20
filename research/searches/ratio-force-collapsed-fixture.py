"""Exact area and orbit checks for a collapsed-direction pentagon/heptagon."""
from collections import Counter
from itertools import combinations_with_replacement, product
from sage.all import AA, QQbar, CyclotomicField, matrix, vector


A_ANGLES = (100, 100, 140, 100, 100)
A_LABELS = (0, 1, 1, 0, 2)
B_ANGLES = (120, 140, 120, 120, 160, 120, 120)
B_LABELS = (3, 0, 4, 1, 2, 5, 6)

F = CyclotomicField(36)
ZETA = F.gen()
I = ZETA**9
EMBED = F.hom([QQbar.zeta(36)])


def real_part(z):
    return (z + z.conjugate()) / 2


def imag_part(z):
    return (z - z.conjugate()) / (2 * I)


def directions(angles):
    assert sum(180 - a for a in angles) == 360
    assert all(90 < a < 180 and a % 20 == 0 for a in angles)
    return [ZETA**(sum(180 - a for a in angles[1:j+1]) // 10)
            for j in range(len(angles))]


def closure(angles, labels):
    row = vector(F, 7)
    for u, j in zip(directions(angles), labels):
        row[j] += u
    return [vector(F, [part(z) for z in row])
            for part in (real_part, imag_part)]


def signed_area(lengths, angles, labels):
    edges = [u * lengths[j] for u, j in zip(directions(angles), labels)]
    assert sum(edges) == 0
    p = F.zero()
    area = F.zero()
    for edge in edges:
        area += imag_part(p.conjugate() * edge) / 2
        p += edge
    return area


def main():
    a_rows = closure(A_ANGLES, A_LABELS)
    b_rows = closure(B_ANGLES, B_LABELS)
    rows = matrix(F, a_rows + b_rows)
    assert rows.rank() == 3
    assert len(set(B_LABELS)) == len(B_LABELS) == 7

    # Fix these four exact lengths and solve for labels 2, 3 and 6.
    known = {0: F(1), 1: F(11)/10, 4: F(23)/20, 5: F(6)/5}
    unknown = [2, 3, 6]
    independent_rows = list(rows.transpose().pivots())
    reduced = rows.matrix_from_rows(independent_rows)
    known_part = vector(F, [known.get(j, 0) for j in range(7)])
    solution = reduced.matrix_from_columns(unknown).solve_right(-reduced * known_part)
    lengths = vector(F, [known[j] if j in known else solution[unknown.index(j)]
                         for j in range(7)])
    assert rows * lengths == 0
    assert len(set(lengths)) == 7
    assert all(AA(EMBED(x)) > 0 for x in lengths)

    stars = [s for s in combinations_with_replacement(
        sorted(set(A_ANGLES + B_ANGLES)), 3) if sum(s) == 360]
    assert stars == [(100, 100, 160), (100, 120, 140), (120, 120, 120)]
    census = Counter()
    for star in stars:
        census.update(star)
    assert all(3 * (A_ANGLES + B_ANGLES).count(a)
               == sum((3, 6, 3)[j] * star.count(a) for j, star in enumerate(stars))
               for a in census)

    # In any whole-edge tiling, 100, 140 and 160 counts force r = 1:
    # stars of the first type have rate b, stars of the second a+b,
    # and 4a = 2b + a + b.
    basis = list(rows.right_kernel().basis())
    assert len(basis) == 4

    def area(x):
        return signed_area(x, A_ANGLES, A_LABELS) + signed_area(x, B_ANGLES, B_LABELS)

    diagonal = [area(x) for x in basis]
    pencil = matrix(F, [[(area(x + y) - diagonal[j] - diagonal[k])/2
                         for k, y in enumerate(basis)]
                        for j, x in enumerate(basis)])
    assert pencil.rank() == 4
    assert all(u**18 == 1 for u in directions(A_ANGLES) + directions(B_ANGLES))
    assert any(u.multiplicative_order() == 18
               for u in directions(A_ANGLES) + directions(B_ANGLES))
    # Record the scope of this fixture. It fails an earlier local star test.
    corners = []
    for species, angles, labels in (("A", A_ANGLES, A_LABELS),
                                    ("B", B_ANGLES, B_LABELS)):
        for j, angle in enumerate(angles):
            for lower, upper in ((labels[j-1], labels[j]),
                                 (labels[j], labels[j-1])):
                corners.append((species, j, angle, lower, upper))
    cyclic_stars = [
        triple for triple in product(corners, repeat=3)
        if sum(c[2] for c in triple) == 360
        and all(triple[j][4] == triple[(j+1) % 3][3] for j in range(3))
    ]
    assert len(cyclic_stars) == 24
    assert {(c[0], c[1]) for triple in cyclic_stars for c in triple} == {
        ("A", 0), ("A", 1), ("A", 3), ("A", 4), ("B", 4),
    }
    print("PASS: positive distinct lengths, angle ratio one, physical area rank four, heading order 18")
    print("The 24 ordered colored stars miss seven native corners.")


if __name__ == "__main__":
    main()
