"""Direction-preserving movable chords on Penrose point prescriptions."""
from collections import defaultdict
from functools import cache
from itertools import combinations
from math import gcd
from pathlib import Path
import argparse
import json

from penrose_chord_cloud import board, canonical, det, polygons, real, sgn, sq, sub
from penrose_chord_cloud import norm, sign, star
from penrose_chord_shared import interval


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def multiply(a, b):
    x, y = a
    z, w = b
    return (x*z + y*w, x*w + y*z + y*w)


def divide(a, b):
    x, y = b
    num = multiply(a, (x+y, -y))
    den = x*(x+y) - y*y
    common = gcd(*num, den)
    if den < 0:
        common = -common
    return (*[x//common for x in num], den//common)


@cache
def turn(u, v):
    """Sign of physical dot product and exact 4 cos² of a strict turn."""
    a, b = sq(u), sq(v)
    twice_dot = sub(sub(sq(add(u, v)), a), b)
    return (sgn(*twice_dot), *divide(multiply(twice_dot, twice_dot), multiply(a, b)))


@cache
def angle_word(poly):
    vectors = tuple(sub(v, u) for u, v in zip(poly, poly[1:] + poly[:1]))
    values = tuple(turn(u, v) for u, v in zip(vectors, vectors[1:] + vectors[:1]))
    return min(w[i:] + w[:i] for w in (values, values[::-1]) for i in range(len(values)))


def star_rows(rows, n):
    """Exact-cover all gaps, using at least one genuine corner."""
    sectors = [(interval(a, b, n), flat, face) for face, a, b, _, flat in rows]
    def collect(bits, corner, placed):
        if not bits:
            if corner:
                yield frozenset(placed)
            return
        probe = bits & -bits
        for sector, flat, face in sectors:
            if sector & probe and sector & bits == sector:
                yield from collect(bits ^ sector, corner or not flat, (*placed, face))
    return frozenset(collect((1 << n) - 1, False, ()))


def covers(left, right):
    """Shared placements must occur in both stars."""
    ls, rs = left[1], right[1]
    common = left[2] & right[2]
    return frozenset((a, b) for a in ls for b in rs if a & common == b & common)


def placements(coords, weight, diam, origin):
    wedges = defaultdict(list)
    size = 1
    for polygon, a, b, size, flat in polygons(coords, weight, diam):
        word = angle_word(polygon)
        face = tuple(add(origin, p) for p in polygon)
        face = min(face[i:] + face[:i] for i in range(len(face)))
        wedges[word].append((face, a, b, size, flat))
    return size, wedges


def singleton(word):
    if len(word) != 5:
        return False
    return any(s == -t and u == v for (s, *u), (t, *v)
               in zip(word, word[1:] + word[:1]))


def angular_tests(sites, remove_singletons=False):
    masks = defaultdict(int)
    shift = 0
    for _, (size, options) in sites:
        for word, rows in options.items():
            for _, a, b, _, _ in rows:
                masks[word] |= interval(a, b, size) << shift
        shift += size
    full = (1 << shift) - 1
    cover_count = 0
    survivors = []
    order = sorted((w for w in masks if not remove_singletons or not singleton(w)),
                   key=lambda w: (-masks[w].bit_count(), w))
    for i, a in enumerate(order):
        lack = full ^ masks[a]
        count = lack.bit_count()
        for b in order[i:]:
            if masks[b].bit_count() < count:
                break
            if masks[b] & lack != lack:
                continue
            cover_count += 1
            if all(star(n, {(r[1], r[2], r[4])
                            for w in (a, b) for r in options.get(w, ())})
                   for p, (n, options) in sites):
                survivors.append(tuple(sorted((a, b))))
    return len(masks), cover_count, survivors


def full_sites(mask, data):
    _, _, cloud, labels, _ = data
    weight = sum(n for t, n in labels.items() if mask >> t & 1)
    diam = min(3612, 16 * weight)
    marks = [p for p in cloud if mask >> cloud[p] & 1]
    roots = [p for p in marks if sign(norm(p)-25) <= 0]
    for p in sorted(roots, key=real):
        near = []
        for q in marks:
            if q != p:
                z = real(q-p)
                a, b = sq(z)
                if sgn(a*weight - 1024*diam, b*weight) <= 0:
                    near.append(z)
        yield real(p), placements(tuple(near), weight, diam, real(p))


@cache
def overlaps(a, b):
    for polygon, other in ((a, b), (b, a)):
        for u, v in zip(polygon, polygon[1:] + polygon[:1]):
            if all(det(sub(v, u), sub(z, u)) <= 0 for z in other):
                return False
    return True


def share_stars(group, sites):
    stars = []
    a, b = group
    for p, (n, options) in sites:
        rows = list(options.get(a, ()))
        if b != a:
            rows.extend(options.get(b, ()))
        stars.append((p, star_rows(rows, n), {r[0] for r in rows}))
    counts = [len(r[1]) for r in stars]
    out = dict(stars=counts, pairs=0, agreements=0, packings=0)
    adjacent = []
    for i, j in combinations(range(len(stars)), 2):
        u, v = stars[i], stars[j]
        a, b = sq(sub(u[0], v[0]))
        if sgn(a - 1024, b) <= 0:
            adjacent.append((i, j))
    arcs = {}
    for i, j in adjacent:
        u, v = stars[i], stars[j]
        out['pairs'] += 1
        agree = covers(u, v)
        if agree:
            out['agreements'] += 1
        packed = {(x, y) for x, y in agree if not any(
            overlaps(f, g) for f in x - y for g in y - x)}
        if packed:
            out['packings'] += 1
        else:
            out.setdefault('first_failure', dict(roots=[u[0], v[0]],
                           stars=[len(u[1]), len(v[1])], agreed=len(agree)))
        arcs[i, j] = packed
    return out, stars, arcs


def run(mask, data, remove_singletons=False):
    roots, fields, cloud, labels, _ = data
    weight = sum(n for t, n in labels.items() if mask >> t & 1)
    diam = min(3612, 16 * weight)
    sites = []
    seen = set()
    for p in sorted(roots, key=real):
        if not mask >> cloud[p] & 1:
            continue
        near = [z for t, z, a, b in fields[p]
                if mask >> t & 1 and sgn(a*weight - 1024*diam, b*weight) <= 0]
        canonical_cloud = canonical(near)
        if canonical_cloud in seen:
            continue
        seen.add(canonical_cloud)
        sites.append((real(p), placements(tuple(map(real, near)), weight, diam, real(p))))
        if len(sites) == 3 and remove_singletons:
            words, covers_count, survivors = angular_tests(sites, remove_singletons)
            if not survivors:
                break
    else:
        words, covers_count, survivors = angular_tests(sites, remove_singletons)
    return dict(mask=mask, sites=len(sites), words=words, covers=covers_count,
                star_pairs=len(survivors)), survivors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--sweep', action='store_true')
    args = parser.parse_args()
    data = board()
    result, survivors = run(127, data)
    sites = list(full_sites(127, data))
    pairs = []
    for group in survivors:
        statistics, stars, arcs = share_stars(group, sites)
        pairs.append(dict(group=group, periodic_singletons=list(map(singleton, group)),
                          sharing=statistics))
    result['pairs'] = pairs
    print({k: v for k, v in result.items() if k != 'pairs'}, flush=True)
    for pair in pairs:
        print({k: v for k, v in pair['sharing'].items() if k != 'stars'},
              pair['periodic_singletons'], flush=True)
    output = dict(primary=result)
    if args.sweep:
        tests = []
        for mask in range(1, 1024):
            record, survivors = run(mask, data, remove_singletons=True)
            record['survivors'] = survivors
            tests.append(record)
            if mask % 64 == 0 or survivors:
                print(record, flush=True)
        output['sweep'] = tests
    suffix = '-sweep' if args.sweep else ''
    path = Path('research/certificates/penrose-movable-chord-gate' + suffix + '.json')
    encoded = json.dumps(output, separators=(',', ':')) + '\n'
    if args.write:
        path.write_text(encoded)
    else:
        assert path.read_text() == encoded

if __name__ == '__main__':
    main()
