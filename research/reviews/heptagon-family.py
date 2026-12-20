"""Recover the heptagon family's angles, lengths and resonance table from vectors.

Run with assertions enabled in arisearch as described in heptagon-family.md.
There are no file inputs. All geometry uses Q(sqrt(3))[x,c].
"""

from collections import Counter, defaultdict
from itertools import combinations_with_replacement

from sage.all import PolynomialRing, QQ, QuadraticField, matrix, vector


K = QuadraticField(3, "h")
h = K.gen()  # choose the positive embedding
S = PolynomialRing(K, "x,c")
x, c = S.gens()
s, b = 1 - x, (QQ(1)/2 + x + c) / h
k = h * b / 2


def point(a, d):
    return vector(S, (a, d))


# Direct coordinates for the parent and the cut points.
v = [point(*pair) for pair in [
    (0, 0), (-k, -b/2), (QQ(1)/2-k, -(h+b)/2),
    (QQ(5)/2-k, -(h+b)/2), (3-k, -b/2), (3, -b), (3+k, -b/2),
    (QQ(5)/2+k, (h-b)/2), (QQ(3)/2+k, (h-b)/2),
    (QQ(3)/2+k, (h+b)/2), (QQ(3)/2, h/2+b), (1, b), (0, b),
]]
v += [v[2]+point(x, 0), v[8]+point(s, 0), point(k, -b/2), point(1+x/2, b-h*x/2)]

special = [(0, 0), (-123, -41), (-23, -141), (377, -141), (477, -41),
           (600, -82), (723, -41), (623, 59), (423, 59), (423, 141),
           (300, 182), (200, 82), (0, 82), (73, -141), (527, 59),
           (123, -41), (248, 34)]
hat = [(0, 0), (-1, -1), (0, -2), (2, -2), (2, -1), (4, -2), (5, -1),
       (4, 0), (3, 0), (2, 2), (0, 3), (0, 2), (-1, 2)]
for p, (X, Y) in zip(v, special, strict=True):
    assert [200*z(QQ(12)/25, QQ(1)/4) for z in p] == [X, Y*h]
for p, (X, Y) in zip(v[:13], hat, strict=True):
    # Polynomial specialization b = sqrt(3), outside the cut domain.
    assert [2*z(2, QQ(1)/2) for z in p] == [2*X+Y, Y*h]

rot = matrix(S, [[h, -1], [1, h]]) / K(2)
base = [("1", 1), ("b", b), ("x", x), ("s", s), ("L", 1+s)]
patterns = [(tag, 0, point(L, 0)) for tag, L in base]
patterns += [("r", j, point(c, j*h/2)) for j in (-1, 1)]
headings = {tuple(rot**n * q): (tag, n*30, j)
            for tag, j, q in patterns for n in range(12)}
assert len(headings) == 84


def pairs(ids):
    return list(zip(ids, ids[1:] + ids[:1], strict=True))


walk = [v[j]-v[i] for i, j in pairs(list(range(13)))]
walk[2:3] = [point(1, 0), point(1, 0)]
assert v[3]-v[2] == point(2, 0)
assert [headings[tuple(p)] for p in walk] == [
    ("b" if a % 2 else "1", a*30 % 360, 0)
    for a in [-5, -2, 0, 0, 2, -1, 1, 4, 6, 3, 5, -4, 6, -3]
]

pieces = [
    ([0, 1, 2, 13, 15], "URUBA", "b1xrb"),
    ([4, 5, 6, 7, 14], "AURUB", "bb1xr"),
    ([16, 8, 9, 10, 11], "BAURU", "rbb1x"),
    ([11, 12, 0, 15, 16], "URUAB", "1bbrx"),
    ([15, 13, 3, 4, 14, 8, 16], "CDUEDEF", "rL1rsrr"),
]
boundary = [0, 1, 2, 13, 3, 4, 5, 6, 7, 14, 8, 9, 10, 11, 12]
seams = [(15, 13), (4, 14), (8, 16), (16, 15), (0, 15), (11, 16)]
assert Counter(edge for ids, _, _ in pieces for edge in pairs(ids)) == Counter(
    pairs(boundary) + seams + [(j, i) for i, j in seams]
)

angles = {}
native = []
for m, (ids, labels, expected) in enumerate(pieces):
    steps = [headings[tuple(v[j]-v[i])] for i, j in pairs(ids)]
    assert "".join(z[0] for z in steps) == expected
    constant = slope = 0
    for i, (tag, a, d) in enumerate(steps):
        _, old_a, old_d = steps[i-1]
        A, D = old_a-a+180, old_d-d  # formal interior angle A + D*t
        A -= 360 * ((A + 75*D) // 360)
        low, high = sorted([A+60*D, A+90*D])
        assert low >= 60 and high <= 180 and 60 < A+75*D < 180
        constant += A
        slope += D
        assert angles.setdefault(labels[i], (A, D)) == (A, D)
        if m in (1, 4):
            native.append((labels[i], A, D))
    assert (constant, slope) == (180*(len(ids)-2), 0)

assert angles == dict(A=(30, 1), B=(180, -1), C=(300, -2), D=(0, 1),
                      E=(240, -1), F=(0, 2), R=(90, 0), U=(120, 0))

# Enumerate before identifying repeated corner types. All multisets count,
# including ones with repeated occurrences of a single indexed corner.
bins = defaultdict(set)
count = 0
for n in range(2, 6):
    for ids in combinations_with_replacement(range(len(native)), n):
        count += 1
        word = "".join(sorted(native[i][0] for i in ids))
        A = sum(native[i][1] for i in ids)
        D = sum(native[i][2] for i in ids)
        for total in (180, 360):
            if D == 0:
                if A == total:
                    bins[total, "all"].add(word)
            else:
                t = QQ(total - A)/D
                if 60 < t < 90:
                    bins[total, t].add(word)

assert count == 6175
expected = {
    (180, "all"): "BD RR",
    (180, 75): "AD",
    (360, "all"): "AAC AER BBF DEU UUU BBDD BDRR RRRR",
    (360, 66): "AFF ADDF ADDDD",
    (360, QQ(135)/2): "FFR AAAD DDFR DDDDR",
    (360, 70): "AFU BCR AADR ADDU",
    (360, 72): "DFF DDDF DDDDD",
    (360, 75): "AAF ABC ABF BBC BER CRU FRU AADD ABDD ADRR DDRU",
    (360, 80): "AFR BBE BCU CCD DFU ADDR DDDU",
    (360, QQ(165)/2): "ADF CCR ADDD",
    (360, 84): "BCC",
}
assert bins == {key: set(words.split()) for key, words in expected.items()}
print("Symbolic geometry and all 6175 indexed corner multisets verified.")
