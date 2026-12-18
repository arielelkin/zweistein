"""Audit all abstract face gluings and the three lower bounds from JSON alone."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from sage.all import AA, CyclotomicField, QQ, QQbar, matrix, vector

CERT = Path(__file__).resolve().parents[1] / "certificates"
NAMES = "0123456789ab"


def relation(angles, total):
    return [angles.count(c) for c in NAMES] + [-total]


def check_links(record):
    words, hands, partners = (record[k] for k in ("words", "hands", "partners"))
    half = len(hands) // 2
    assert half in (2, 3, 4) and len(hands) == len(partners) == 2 * half
    assert list(map(len, words)) == [5, 7] and set(hands) <= {-1, 1}
    equations = [relation(NAMES[:5], 540), relation(NAMES[5:], 900)]
    for s in record["stars"]:
        assert len(s) == 3 and set(s) <= set(NAMES)
        equations.append(relation(s, 360))
    rows = matrix(QQ, equations)
    assert rows[:, :-1].rank() == rows.rank() == 12 - record["angle_dimension"]
    kernel = rows.right_kernel_matrix()
    # Darts around each face are indexed by START corners of positively
    # traversed edges. Recover edge labels from both native endpoints.
    label, corner, nxt, mate = {}, {}, {}, {}
    for f, hand in enumerate(hands):
        t = f // half
        size = len(words[t])
        assert len(partners[f]) == size
        for j in range(size):
            start, end = hand*j % size, hand*(j+1) % size
            label[f, j] = words[t][start if (start+1) % size == end else end]
            corner[f, j] = NAMES[5*t+start]
            nxt[f, j] = f, (j+1) % size
            mate[f, j] = tuple(partners[f][j])
    orbit, pending = set(), [(0, 0)]
    while pending:
        p = pending.pop()
        if p not in orbit:
            orbit.add(p)
            pending.extend([nxt[p], mate[p]])
    assert orbit == set(mate)
    # Turn at an initial corner by first taking its incoming edge, then
    # crossing to the opposite face. This is the inverse of mate-then-next.
    turn = {nxt[p]: q for p, q in mate.items()}
    for p, q in mate.items():
        assert q != p and mate[q] == p and label[p] == label[q]
        a, b = turn[p], turn[turn[p]]
        assert a != p and turn[b] == p
        s = corner[p] + corner[a] + corner[b]
        assert (kernel * vector(QQ, relation(s, 360))).is_zero()


def only_crown(words, host):
    options = []
    for key in words[host]:
        sides = []
        for t, w in enumerate(words):
            for j, c in enumerate(w):
                if c == key:
                    sides += [(w[j-1], w[(j+1) % len(w)], t, j, 1),
                              (w[(j+1) % len(w)], w[j-1], t, j, -1)]
        options.append(sides)
    crown, = (r for r in product(*options)
              if all(r[i-1][1] == x[0] for i, x in enumerate(r)))
    return [x[2:] for x in crown]


def check_metric(record, minimum):
    check_links(record)
    assert len(record["hands"]) == minimum
    words = record["words"]
    field = CyclotomicField(48)
    embed = field.hom([QQbar.zeta(48)])
    lengths = [field(list(map(QQ, coeffs))) for coeffs in record["length_zeta48_coefficients"]]
    assert set(map(int, "".join(words))) == set(range(len(lengths)))
    assert len(set(lengths)) == len(lengths)
    assert all(v == v.conjugate() and AA(embed(v)) > 0 for v in lengths)
    if minimum == 4:
        assert len(lengths) == 8
    units = []
    for w, angles in zip(words, record["angles"], strict=True):
        n = len(w)
        assert len({v[j:]+v[:j] for j in range(n) for v in (w, w[::-1])}) == 2*n
        turns = [24 - QQ(a)*2/15 for a in angles]
        assert len(turns) == n and sum(turns) == 48
        assert all(t.denominator() == 1 and 0 < t < 12 for t in turns)
        units.extend(24-t for t in turns)
        edges = [lengths[int(c)] * field.gen()**int(sum(turns[1:j+1]))
                 for j, c in enumerate(w)]
        assert sum(edges) == 0
        # Every nonincident vertex is strictly left of each directed edge.
        for j, edge in enumerate(edges):
            path = edges[j:]+edges[:j]
            for k in range(2, n):
                assert embed(edge.conjugate()*sum(path[:k])).imag() > 0
    assert all(sum(units[NAMES.index(c)] for c in star) == 48 for star in record["stars"])
    a = only_crown(words, 0)
    only_crown(words, 1)
    if minimum in (4, 8):
        assert a[1] == (0, 1, -1)
    if minimum == 6:
        assert a[:2] == [(0, 1, -1), (0, 0, -1)]
    if minimum == 8:
        assert a[0] == (1, 0, 1) and a[3] == (1, 5, -1)
    print(minimum, words, "unique A crown", a)


if __name__ == "__main__":
    data = json.loads((CERT / "unrestricted-obtuse.json").read_text())
    for row in data["quotients"]:
        check_links(row)
    print(len(data["quotients"]), "link systems passed")
    motifs = json.loads((CERT / "unrestricted-obtuse-motifs.json").read_text(), parse_float=Fraction)
    for row, size in zip(motifs["drawings"], (4, 6, 8), strict=True):
        check_metric(row, size)
