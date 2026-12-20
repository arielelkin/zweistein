"""Independent exact checks for §§2–3 and §§7–8 of the family proof."""

from fractions import Fraction as F
from itertools import combinations, product
from collections import defaultdict

# Coordinates represent (u, sqrt(3) v) / 12.
hat = [(0, 0), (-1, -1), (0, -2), (2, -2), (2, -1), (4, -2),
       (5, -1), (4, 0), (3, 0), (2, 2), (0, 3), (0, 2), (-1, 2)]
pentagons = [(15, 0, 1, 2, 13), (4, 5, 6, 7, 14),
             (8, 9, 10, 11, 16), (15, 0, 12, 11, 16)]
heptagon = (15, 13, 3, 4, 14, 8, 16)


def turn(z, n, reflect=False):
    """Optionally reflect across horizontal, then rotate n sixth-turns."""
    u, v = z
    if reflect:
        v = -v
    for _ in range(n % 6):
        u, v = F(u - 3*v, 2), F(u + v, 2)
    return u, v


def diff(a, b):
    return b[0] - a[0], b[1] - a[1]


def edges(seq):
    return zip(seq, seq[1:] + seq[:1])


def geometry(x, c):
    d = F(1, 2) + x + c  # sqrt(3) b
    points = [(0, 0)]
    for (a, b), (u, v) in edges(hat):
        h = (6*(2*(u-a)+v-b), 6*(v-b))
        length = h[0]**2 + 3*h[1]**2
        scale = {144: 1, 576: 1, 432: d/3}[length]
        i, j = points[-1]
        points.append((i+scale*h[0], j+scale*h[1]))
    assert points.pop() == points[0]
    points.extend([(points[2][0]+12*x, points[2][1]),
                   (points[8][0]+12*(1-x), points[8][1]),
                   (6*d, -2*d), (12+6*x, 4*d-6*x)])

    def step(i, j):
        return diff(points[i], points[j])

    # The defining edges, in positive order.
    w = 12*c, 6
    assert [step(*e) for e in edges(pentagons[1])] == [
        (6*d, -2*d), (6*d, 2*d), (-6, 6), (-12*x, 0), turn(w, 3)]
    assert [step(*e) for e in edges(heptagon)] == [
        turn(w, 3), (12*(2-x), 0), (6, 6), w, (-12*(1-x), 0),
        turn(w, 2), turn(w, -1, True)]
    for face, n, flipped in zip(pentagons, (3, 0, 2, 2),
                                (False, False, False, True), strict=True):
        for i, j in zip(face, pentagons[1], strict=True):
            assert step(face[0], i) == turn(step(4, j), n, flipped)
    # Bayly §2. The bisector at 11 has direction -60 degrees.
    assert step(7, 14) == (-12*x, 0)
    assert step(11, 16) == turn((12*x, 0), -1)
    assert step(11, 15) == turn(step(11, 8), -2, True)
    assert step(0, 13) == turn(step(0, 16), -1, True)
    return points


def parent():
    # Coordinates are affine in (x,c). A nonnegative scalar affine at all
    # four corners and positive at some corner is positive in the open box.
    box = [geometry(x, c) for x, c in product((0, 1), (0, F(1, 2)))]

    def strictly_left(i, j, normal):
        u, v = normal
        values = [u*a + v*b for a, b in (diff(p[i], p[j]) for p in box)]
        return min(values) >= 0 and max(values) > 0

    normals = [(u, v) for u, v in product((-1, 0, 1), (-3, -1, 0, 1, 3))
               if u or v]
    count = 0
    for e, f in combinations(edges(tuple(range(13))), 2):
        if set(e) & set(f):
            continue
        assert any(all(strictly_left(i, j, w) for i, j in product(e, f))
                   for w in normals), (e, f)
        count += 1
    assert count == 65
    print("Affine identities and 65 nonadjacent pairs of parent sides verified")


def angles():
    # Lift headings in sixth-of-a-straight-angle units, allowing offsets
    # of +/- t. Interior angles are computed from the clockwise turns
    # between reversed incoming and outgoing vectors.
    p = [(-1, 0), (1, 0), (4, 0), (6, 0), (6, 1)]
    q = [(6, 1), (12, 0), (14, 0), (12, 1), (18, 0), (16, 1), (22, -1)]
    # At t=60 and t=90 the lifted headings still increase weakly.
    # An angle attaining a boundary at both ends would be degenerate.
    raw = []
    for face in (p, q):
        for i, (h, k) in enumerate(face):
            u, v = face[i-1]
            a, b = 30*(6+u-h-(12 if i == 0 else 0)), v-k
            lo, hi = sorted((a+60*b, a+90*b))
            assert 60 <= lo <= hi <= 180 and lo < 180 and hi > 60
            raw.append((a, b))
    labels = "AURUBCDUEDEF"
    assert len(set(zip(labels, raw, strict=True))) == 8

    # Every ordered list of actual corners is tried, with repetition.
    hits = defaultdict(set)
    trials = 0
    for n in range(2, 6):
        for seq in product(range(12), repeat=n):
            trials += 1
            a = sum(raw[i][0] for i in seq)
            b = sum(raw[i][1] for i in seq)
            for total in (180, 360):
                if b:
                    left, right = sorted((a+60*b, a+90*b))
                    if not left < total < right:
                        continue
                    t = F(total-a, b)
                elif a == total:
                    t = None
                else:
                    continue
                hits[t, total].add("".join(sorted(labels[i] for i in seq)))
    expected = {(None, 180): "BD RR", (75, 180): "AD",
                (None, 360): "AAC AER BBF DEU UUU BBDD BDRR RRRR",
                (66, 360): "AFF ADDF ADDDD",
                (F(135, 2), 360): "FFR AAAD DDFR DDDDR",
                (70, 360): "AFU BCR AADR ADDU",
                (72, 360): "DFF DDDF DDDDD",
                (75, 360): "AAF ABC ABF BBC BER CRU FRU AADD ABDD ADRR DDRU",
                (80, 360): "AFR BBE BCU CCD DFU ADDR DDDU",
                (F(165, 2), 360): "ADF CCR ADDD", (84, 360): "BCC"}
    assert hits == {k: set(v.split()) for k, v in expected.items()}

    def merged(word):
        return "".join(sorted(word.translate(str.maketrans("ABCF", "ZZKK"))))

    for total, text in [(180, "DZ RR"),
                        (360, "DUE RZE RUK ZZK UUU DDRU DDZZ DRRZ RRRR")]:
        assert {merged(w) for w in hits[None, total] | hits[75, total]} == {
            merged(w) for w in text.split()}
    print(trials, "ordered corner lists verified, including the 75 degree mergers")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parent()
    angles()
