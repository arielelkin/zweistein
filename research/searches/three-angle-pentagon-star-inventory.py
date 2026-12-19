"""Enumerate the equal- and unequal-inventory angular reduction with exact rationals."""

import argparse
from fractions import Fraction as Q
from itertools import combinations, permutations


def counts(n):
    for i in range(n + 1):
        for j in range(n - i + 1):
            yield i, j, n - i - j


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def intersection(a, b, c, u, v, w):
    bc, ca, ab = cross(b, c), cross(c, a), cross(a, b)
    determinant = dot(a, bc)
    if determinant:
        return tuple(Q(u*x + v*y + w*z, determinant)
                     for x, y, z in zip(bc, ca, ab))


def ordered(x):
    return x and 0 < x[0] < x[1] < x[2] < 1


def segment(c, s, h):
    walls = [((1, 0, 0), 0), ((1, -1, 0), 0),
             ((0, 1, -1), 0), ((0, 0, 1), 1)]
    points = set()
    for wall, value in walls:
        x = intersection(c, s, wall, 3, h, value)
        if x and 0 <= x[0] <= x[1] <= x[2] <= 1:
            points.add(x)
    if len(points) == 2:
        left, right = sorted(points)
        if ordered(interpolate(left, right, Q(1, 2))):
            return left, right


def interpolate(a, b, t):
    return tuple((1-t)*x + t*y for x, y in zip(a, b))


def bounded_rows(x, h):
    rows = set()
    for i in range(h // x[0] + 1):
        for j in range((h-i*x[0]) // x[1] + 1):
            for k in range((h-i*x[0]-j*x[1]) // x[2] + 1):
                rows.add((i, j, k))
    return rows


def line_stars(line):
    a, b = line
    mid = interpolate(a, b, Q(1, 2))
    persistent = set()
    events = set()
    for h in (1, 2):
        for y in bounded_rows(mid, h):
            if sum(y) < h+1:
                continue
            base = dot(y, a)
            direction = dot(y, b) - base
            if direction:
                t = (h-base) / direction
                if 0 < t < 1:
                    events.add(interpolate(a, b, t))
            elif base == h:
                persistent.add(tuple(Q(i, h) for i in y))

    two_sided = set()
    for x in events:
        signs = set()
        for h in (1, 2):
            for y in bounded_rows(x, h):
                if sum(y) < h+1 or dot(y, x) != h:
                    continue
                slope = dot(y, b) - dot(y, a)
                if slope:
                    signs.add(slope > 0)
        if len(signs) == 2:
            two_sided.add(x)
    return persistent, events, two_sided, 2 // min(mid)


def half_fans_at(x):
    return {row for row in bounded_rows(x, 1) if dot(row, x) == 1}


def short_bank_bound(c, fans):
    if not fans:
        return 1
    if len(fans) != 1:
        return None
    fan = next(iter(fans))
    if sum(fan) != 2:
        return None
    if max(fan) == 2:
        return 2
    if min(c[i] for i, count in enumerate(fan) if count) == 1:
        return 3
    return None


def supplement_free_words(c, *parameters):
    words = set()
    for word in permutations(i for i, count in enumerate(c) for _ in range(count)):
        if any(all(x[word[j-1]] + x[word[j]] == 1 for x in parameters)
               for j in range(5)):
            continue
        rotations = [w[j:] + w[:j] for w in (word, word[::-1]) for j in range(5)]
        words.add(min(rotations))
    return words


def format_triple(row):
    return "(" + ", ".join(map(str, row)) + ")"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()

    short = [(y, 2) for y in counts(3)]
    unequal = set()
    for c, e in combinations(counts(5), 2):
        if not all(x+y for x, y in zip(c, e)):
            continue
        for y, h in short:
            x = intersection(c, e, y, 3, 3, h)
            if ordered(x):
                unequal.add(x)
    lines = set()
    for c in counts(5):
        if min(c) == 0:
            continue
        for y, h in short:
            endpoints = segment(c, y, h)
            if endpoints:
                lines.add((c, endpoints))

    events = set()
    two_sided = set()
    bound = 0
    feasible = 0
    exceptional_entries = 0
    clean_lines = 0
    clean_exceptions = set()
    continuous_bounds = []
    for c, endpoints in sorted(lines):
        persistent, exceptional, mixed, local_bound = line_stars(endpoints)
        events.update(exceptional)
        two_sided.update(mixed)
        exceptional_entries += len(mixed)
        clean_exceptions.update((c, x) for x in mixed if supplement_free_words(c, x))
        bound = max(bound, local_bound)
        # On the line, all normalized persistent rows belong to an affine
        # line, so lexicographic interval membership is convex membership.
        normalized = tuple(Q(i, 3) for i in c)
        if persistent and min(persistent) <= normalized <= max(persistent):
            feasible += 1
            words = supplement_free_words(c, *endpoints)
            if words:
                clean_lines += 1
                fans = {y for y in half_fans_at(interpolate(*endpoints, Q(1, 2)))
                        if dot(y, endpoints[0]) == dot(y, endpoints[1]) == 1}
                continuous_bounds.append(short_bank_bound(c, fans))
            if args.details:
                print("Persistent candidate", c, *(format_triple(x) for x in endpoints),
                      "normalized stars:", ", ".join(map(format_triple, sorted(persistent))),
                      "supplement-free words:", sorted(words))
        if args.details and mixed:
            print("Exceptional entry", c, *(format_triple(x) for x in endpoints),
                  "crossings:", ", ".join(map(format_triple, sorted(mixed))))
    print("Unequal-inventory angle triples:", len(unequal))
    print("Largest individual unequal angle denominator:",
          max(x.denominator for triple in unequal for x in triple))
    print("Equal-inventory (multiplicity, line) entries:", len(lines))
    print("Entries passing persistent-star density test:", feasible)
    print("Equal-inventory exceptional angle triples before pruning:", len(events))
    print("Equal-inventory exceptional angles with both slope signs:", len(two_sided))
    print("Equal-inventory (entry, exceptional angle) pairs:", exceptional_entries)
    print("Entries admitting supplement-free words:", clean_lines)
    print("Exceptional (inventory, angle) pairs admitting supplement-free words:",
          len(clean_exceptions))
    print("Persistent bank bounds:", sorted(continuous_bounds))
    for c, x in sorted(clean_exceptions):
        fans = half_fans_at(x)
        print("Exceptional bank bound", c, format_triple(x),
              short_bank_bound(c, fans), "half-fans:", sorted(fans))
    print("Largest midpoint valence cutoff:", bound)
    if args.details:
        print("Unequal-inventory triples:", ", ".join(map(format_triple, sorted(unequal))))


if __name__ == "__main__":
    main()
