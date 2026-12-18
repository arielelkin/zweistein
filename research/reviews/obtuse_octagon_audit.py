"""Check the P5/Q8 palette census, quotient links and four exact minima."""

from base64 import b64decode
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import json
import sys

from sage.all import AA, QQ, QQbar, CyclotomicField, matrix, vector

CERT = Path(__file__).resolve().parents[1] / 'certificates'
CORNERS = (tuple(range(5)), tuple(range(5, 13)))
HOST = {i: t for t, corners in enumerate(CORNERS) for i in corners}
NEXT = {j: cycle[(i + 1) % len(cycle)] for cycle in CORNERS for i, j in enumerate(cycle)}
PREV = {j: i for i, j in NEXT.items()}


def load(name):
    return json.loads((CERT / f'{name}.json').read_text(), parse_float=Fraction)


def cycle_types(size, minimum=1):
    if size == 0:
        yield ()
    for k in range(minimum, size + 1):
        for tail in cycle_types(size - k, k):
            yield (k,) + tail


def dihedral_types(size):
    counts = Counter()
    for offset, sense in product(range(size), (1, -1)):
        unseen = set(range(size))
        lengths = []
        while unseen:
            start = i = unseen.pop()
            length = 1
            while (i := (offset + sense * i) % size) != start:
                unseen.remove(i)
                length += 1
            lengths.append(length)
        counts[tuple(sorted(lengths))] += 1
    return counts


def equivariant_onto(source, target):
    # A cycle of length d uses one target cycle of length dividing d.
    multiplicities = Counter(target)
    types = sorted(multiplicities)
    total = 0
    for kept in product(*(range(multiplicities[d] + 1) for d in types)):
        choices = prod(comb(multiplicities[d], m) for d, m in zip(types, kept))
        placements = prod(sum(d * m for d, m in zip(types, kept) if g % d == 0) for g in source)
        total += (-1)**(len(target) - sum(kept)) * choices * placements
    return total


def fixed_partitions(source, blocks):
    return sum(Fraction(equivariant_onto(source, cycle),
                        prod(d**m * factorial(m) for d, m in Counter(cycle).items()))
               for cycle in cycle_types(blocks))


def census():
    p_types, q_types = dihedral_types(5), dihedral_types(8)
    totals = {}
    for k in range(5, 13):
        shared = 0
        for a, b in product(p_types, q_types):
            separate = sum(fixed_partitions(a, i) * fixed_partitions(b, k - i)
                           for i in range(1, 6) if 1 <= k - i <= 8)
            shared += p_types[a] * q_types[b] * (fixed_partitions(a + b, k) - separate)
        value = shared / 160
        assert value.denominator == 1
        totals[k] = int(value)
    return totals


def sides_of(word_pair, hands):
    faces = []
    labels = ''.join(word_pair)
    for f, hand in enumerate(hands):
        t = int(f >= len(hands) * 2 // 3)
        corners = CORNERS[t]
        if hand == -1:
            corners = corners[:1] + corners[:0:-1]
        faces.append([(i, labels[i if hand == 1 else PREV[i]]) for i in corners])
    return faces


def links(words, hands, partners):
    assert len(hands) in (3, 6, 9, 12) and set(hands) <= {1, -1}
    faces = sides_of(words, hands)
    sides = [(f, j) for f, face in enumerate(faces) for j in range(len(face))]
    assert set(partners) == set(sides)
    adjacency = defaultdict(set)
    for f, j in sides:
        g, k = partners[f, j]
        assert (f, j) != (g, k) and partners[g, k] == (f, j)
        assert faces[f][j][1] == faces[g][k][1]
        adjacency[f].add(g)
    connected = {0}
    for _ in faces:
        connected |= set().union(*(adjacency[f] for f in connected))
    assert len(connected) == len(faces)

    triples = set()
    unseen = set(sides)
    while unseen:
        a = b = next(iter(unseen))
        corners = []
        for _ in range(3):
            unseen.remove(b)
            f, j = b
            corners.append(faces[f][j][0])
            b = partners[f, (j - 1) % len(faces[f])]
        assert a == b
        triples.add(tuple(sorted(corners)))
    return triples


def explicit_links(rows):
    return {(f, j): tuple(mate) for f, row in enumerate(rows) for j, mate in enumerate(row)}


def angle_row(corners, total):
    return [corners.count(i) for i in range(13)] + [-total]


def check_links(high, five):
    high_sizes, five_sizes = Counter(), Counter()
    for row in high['records']:
        found = links(row['words'], row['hands'], explicit_links(row['partners']))
        rows = [angle_row(CORNERS[0], 540), angle_row(CORNERS[1], 1080)]
        rows += [angle_row(tuple(int(i, 16) for i in s), 360) for s in row['stars']]
        space = matrix(QQ, rows).row_space()
        assert 13 - space.dimension() == row['angle_dimension']
        assert all(vector(QQ, angle_row(s, 360)) in space for s in found)
        high_sizes[len(row['hands'])] += 1
    for p, q, codes in five['solutions']:
        for code in codes:
            signs, data = code.split('.')
            assert set(signs) <= {'+', '-'}
            hands = [1 if sign == '+' else -1 for sign in signs]
            faces = sides_of((p, q), hands)
            sides = [(f, j) for f, face in enumerate(faces) for j in range(len(face))]
            mates = dict(zip(sides, (sides[i] for i in b64decode(data, validate=True)), strict=True))
            links((p, q), hands, mates)
            five_sizes[len(hands)] += 1
    return high_sizes, five_sizes


def next_to(anchor, star):
    """View a clockwise signed sector triple from its anchor in positive hand."""
    star = star[anchor:] + star[:anchor]
    if star[0][1] == 1:
        return star
    return tuple((corner, -hand) for corner, hand in star[:1] + star[:0:-1])


@cache
def all_sector_windows():
    windows = set()
    for corners in product(HOST, repeat=3):
        for hands in product((1, -1), repeat=3):
            star = tuple(zip(corners, hands))
            native = set()
            for i in range(3):
                (j, _), (r, h), (l, k) = next_to(i, star)
                incoming_neighbor = l if k == 1 else PREV[l]
                outgoing_neighbor = PREV[r] if h == 1 else r
                native.add((j, (HOST[l], incoming_neighbor - 5 * HOST[l], -k),
                            (HOST[r], outgoing_neighbor - 5 * HOST[r], -h)))
            windows.add((tuple(sorted(native)), tuple(sorted(corners))))
    return windows


def local_crowns(words, angles=None):
    labels = ''.join(words)
    choices = defaultdict(lambda: defaultdict(set))
    stars = {}
    for window, corners in all_sector_windows():
        if angles is not None and sum(angles[i] for i in corners) != 360:
            continue
        def signed_record(record, incoming):
            t, j, sign = record
            side = CORNERS[t][j]
            corner = NEXT[side] if (sign == -1) == incoming else side
            return corner, -sign
        for i, a, b in window:
            if labels[PREV[i]] != words[a[0]][a[1]] or labels[i] != words[b[0]][b[1]]:
                break
        else:
            for i, a, b in window:
                choices[i][a].add(b)
                stars[i, a, b] = ((i, 1), signed_record(b, True), signed_record(a, False))

    results = {}
    for h, cycle in enumerate(CORNERS):
        for start in choices[cycle[0]]:
            paths = [()]
            for i in cycle:
                paths = [path + (b,) for path in paths for b in choices[i][path[-1] if path else start]]
            for crown in paths:
                if crown[-1] == start:
                    results[h, crown] = [stars[i, crown[j-1], crown[j]] for j, i in enumerate(cycle)]
    return results


def reciprocal(crowns):
    while True:
        available = set()
        required = defaultdict(set)
        for (h, crown), stars in crowns.items():
            for i, (t, j, sign) in enumerate(crown):
                a, b = stars[i], stars[(i + 1) % len(stars)]
                available.add((h, i, a, b))
                a, b = next_to(1, a), next_to(2, b)
                if sign == -1:
                    a, b = b, a
                required[h, crown].add((t, j, a, b))
        keep = {key: star for key, star in crowns.items() if required[key] <= available}
        if keep.keys() == crowns.keys():
            return keep
        crowns = keep


def metric(row, order):
    angles = sum(row['angles'], [])
    angles = [QQ(a.numerator) / a.denominator for a in angles]
    assert all(90 < a < 180 for a in angles)
    field = CyclotomicField(order)
    z = field.gen()
    real_lift = field.hom([QQbar.zeta(order)])
    lengths = [field([QQ(x) for x in coefficients])
               for coefficients in row[f'length_zeta{order}_coefficients']]
    assert len(set(lengths)) == len(lengths)
    assert all(AA(real_lift(x)) > 0 for x in lengths)
    i_unit = z**(order // 4)

    for word, cycle in zip(row['words'], CORNERS, strict=True):
        exponent = turn = QQ.zero()
        vertex = field.zero()
        verts, edges = [], []
        for j, length in zip(cycle, word, strict=True):
            assert exponent.denominator() == 1
            edge = lengths[int(length)] * z**int(exponent)
            verts.append(vertex)
            edges.append(edge)
            vertex += edge
            turn += 180 - angles[NEXT[j]]
            exponent = turn * order / 360
        assert vertex == 0 and exponent == order and len(set(verts)) == len(cycle)
        for j, (base, edge) in enumerate(zip(verts, edges)):
            for k, point in enumerate(verts):
                if k not in (j, (j + 1) % len(cycle)):
                    cross = edge.conjugate() * (point - base)
                    height = (cross - cross.conjugate()) / (2 * i_unit)
                    assert AA(real_lift(height)) > 0

    triples = links(row['words'], row['hands'], explicit_links(row['partners']))
    assert all(sum(angles[i] for i in s) == 360 for s in triples)
    return angles


def minima():
    draws = load('obtuse-octagon-motifs')['drawings'] + load('obtuse-octagon-nine')['drawings']
    for row in draws:
        size = len(row['hands'])
        angles = metric(row, 72 if size == 9 else 48)
        if size == 3:
            continue
        if size == 9:
            q, = [crown for h, crown in local_crowns(row['words'], angles) if h == 1]
            assert q[3:5] == ((1, 4, -1), (1, 3, -1))
            continue
        states = reciprocal(local_crowns(row['words']))
        q, = [crown for h, crown in states if h == 1]
        if size == 6:
            assert q[3] == (1, 3, -1)
        else:
            assert size == 12 and q[2] == (1, 2, -1)
            p = [crown for h, crown in states if h == 0]
            assert len(p) == 2
            by_first = {r for r in p if r[1] == (1, 1, 1)}
            by_last = {r for r in p if r[4] == (1, 5, -1)}
            assert len(by_first) == 1 and by_first == by_last
            assert q[1] == (0, 1, 1) and q[5] == (0, 4, -1)

    words = ('00123', '13134255')
    states = reciprocal(local_crowns(words))
    a, b = sorted(crown for h, crown in states if h == 0)
    assert a == ((0, 1, -1), (0, 0, -1), (1, 0, -1), (1, 5, -1), (1, 3, -1))
    assert b == ((0, 1, -1), (0, 0, -1), (1, 2, -1), (0, 3, -1), (1, 1, -1))


def run():
    high = load('obtuse-octagon')
    five = load('obtuse-octagon-five')
    counts = census()
    assert counts == {5: 58460, **{int(k): x['palettes'] for k, x in high['counts'].items()}}
    sizes_high, sizes_five = check_links(high, five)
    assert sizes_high == {3: 1, 6: 128, 12: 10}
    assert sizes_five == {3: 14, 6: 923, 9: 1, 12: 146}
    assert not five['pending']
    windows = all_sector_windows()
    assert len(windows) == len(dict(windows))
    minima()
    print(counts)
    print(len(windows), 'signed sector configurations')
    print('Quotients for six or more lengths:', dict(sorted(sizes_high.items())))
    print('Quotients for five lengths:', dict(sorted(sizes_five.items())))
    print('Four exact metrics and local minima checks, plus exceptional odd-cycle crowns')


if __name__ == '__main__':
    run()
    if '--compare-signed-stars' in sys.argv:
        sys.path.insert(0, str(CERT.parent / 'searches'))
        from obtuse_octagon_five import all_stars

        assert all_sector_windows() == set(all_stars())
        print('The producer has exactly the same signed configurations and angular triples')
