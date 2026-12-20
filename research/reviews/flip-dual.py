"""Independent angle and incidence checks for the partially triangulated sun."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

import z3

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "searches"))
from penrose_spoke_geometry import audit_source, rhombs, w

# Unordered meetings expressed as words.
REQUIRED = {7: {"PPP", "PPQ", "PQQ", "QQQ", "PPPQ", "PPQQ"},
            8: {"PPP", "PPQ", "PQQ", "PPPP", "PPPQ"}}
COUNTS = {7: (75, 274, 112), 8: (139, 349, 37)}


def geometry():
    audit_source()
    assert len(rhombs) == 430
    stars = defaultdict(list)
    totals = Counter()
    angles = {w**m + w**(-m): m for m in range(1, 5)}
    for i, face in enumerate(rhombs):
        for j, v in enumerate(face):
            u, t = face[j-1] - v, face[(j+1) % 4] - v
            totals[v] += angles[u.conjugate()*t + t.conjugate()*u]
            stars[v].append((i, j))
    assert max(totals.values()) == 10
    full = {v: s for v, s in stars.items() if totals[v] == 10}
    assert Counter(map(len, full.values())) == {3: 215, 4: 35, 5: 101, 6: 10, 7: 25}
    print(len(full), "full stars,", sum(all(v in full for v in r) for r in rhombs),
          "rhombs with four full stars")
    return full


def regions(i):
    a, b, c, d = rhombs[i]
    return (((a, b, c), (c, d, a)), ((b, c, d), (d, a, b)), ((a, b, c, d),))


def positive(stars):
    words = (ROOT / "certificates/flip-dual.txt").read_text().splitlines()
    assert [row.split()[0] for row in words] == ["7", "8"]
    for row in words:
        key, digits = row.split()
        n = int(key)
        assert len(digits) == len(rhombs) and set(digits) <= set("012")
        degree = Counter()
        for i, k in enumerate(digits):
            for region in regions(i)[int(k)]:
                degree.update(region)
        shape = {v: {5: "P", n: "Q"}[degree[v]] for v in stars}
        meetings = Counter("".join(sorted(shape[v] for v in region))
                           for i, k in enumerate(digits) if all(v in stars for v in rhombs[i])
                           for region in regions(i)[int(k)])
        assert set(meetings) == REQUIRED[n]
        counts = Counter(shape.values())
        assert (digits.count("2"), counts["P"], counts["Q"]) == COUNTS[n]
        print(n, dict(meetings))


def count_is(terms, k):
    return z3.PbEq([(t, 1) for t in terms], k)


def negative(stars, n):
    s = z3.SolverFor("QF_FD")
    cuts = [(z3.Bool(f"a{i}"), z3.Bool(f"b{i}")) for i in range(len(rhombs))]
    s.add([z3.Or(~a, ~b) for a, b in cuts])
    empty = [z3.And(~a, ~b) for a, b in cuts]
    q = {v: z3.Bool(f"q{i}") for i, v in enumerate(stars)}
    for v, fan in stars.items():
        terms = [cuts[i][int(j in (1, 3))] for i, j in fan]
        s.add(z3.If(q[v], count_is(terms, n-len(fan)), count_is(terms, 5-len(fan))))

    if n > 8:
        assert s.check() == z3.unsat
        print(n, "excluded")
        return

    assert s.check() == z3.sat

    def reject(clauses):
        s.push()
        s.add(clauses)
        assert s.check() == z3.unsat
        s.pop()

    quads = {v: [(empty[i], 1) for i, _ in fan] for v, fan in stars.items()}
    reject([z3.Or(q[v], z3.PbLe(terms, n - 6)) for v, terms in quads.items()])
    for k in range(13 - n):
        reject([z3.Or(~q[v], z3.PbEq(terms, k)) for v, terms in quads.items()])
    for word in sorted(REQUIRED[n]):
        reject([z3.Or(~used, ~count_is([q[v] for v in region], word.count("Q")))
                for i, face in enumerate(rhombs) if all(v in stars for v in face)
                for used, parts in zip((*cuts[i], empty[i]), regions(i), strict=True)
                for region in parts if len(region) == len(word)])
    print(n, "quad and meeting bounds confirmed")


def homogeneous(d):
    # Determinant of polygon and triple rows is nonzero and bounded by 3d.
    for den in range(1, 3*d+1):
        for lo in range(1, den):
            for hi in range(lo, den):
                if not any(t*lo+(3-t)*hi == 2*den for t in range(4)):
                    continue
                for m in range(1, d):
                    if m*lo+(d-m)*hi == (d-2)*den:
                        yield (F(lo, den),)*m + (F(hi, den),)*(d-m)


def octagons(p):
    for x, y in product(p, repeat=2):
        u = 2-x-y
        for k in range(1, 8):
            v = (6-k*u)/(8-k)
            if 0 < min(u, v) and max(u, v) < 1:
                yield tuple(sorted([u]*k + [v]*(8-k)))


def angle_test():
    pentagons = {p for p in homogeneous(5)
                 if p[0]+p[-1] != 1 and p.count(F(1, 2)) <= 2}
    right = (F(1, 2),)*2
    assert pentagons == {right+(F(2, 3),)*3, (F(5, 9),)*3+(F(2, 3),)*2,
                         (F(7, 12),)*4+(F(2, 3),), (F(4, 7),)*4+(F(5, 7),)}
    survivors = set()
    for p in pentagons:
        for q in set(homogeneous(7)) | set(octagons(p)):
            values = {"P": set(p), "Q": set(q)}
            if all(2 in {sum(s) for s in product(*(values[x] for x in word))}
                   for word in REQUIRED[len(q)]):
                survivors.add((p, q))
    assert survivors == {(right+(F(2, 3),)*3, right+(F(5, 6),)*6)}
    print("angle lists confirmed")


if __name__ == "__main__":
    full = geometry()
    positive(full)
    angle_test()
    for size in range(7, 13):
        negative(full, size)
