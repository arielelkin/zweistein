"""Enumerate convex partitions of source trimers by the alternative reflex chords."""
from collections import Counter
from itertools import combinations, product

import golden_half_phase_transfer as half
import golden_stripe_hexagons as source

DIRECTIONS = ((1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1))


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def boundary(faces):
    edges = set()
    for face in faces:
        for a, b in zip(face, face[1:] + face[:1]):
            if (b, a) in edges:
                edges.remove((b, a))
            else:
                edges.add((a, b))
    successors = dict(edges)
    assert len(successors) == len(edges) == 14
    first = min(successors)
    points = [first]
    while successors[points[-1]] != first:
        points.append(successors[points[-1]])
        assert len(points) <= len(edges)
    assert len(points) == len(edges)
    return points


def area2(poly):
    return sum(a[0] * b[1] - a[1] * b[0]
               for a, b in zip(poly, poly[1:] + poly[:1]))


def convex(poly):
    return area2(poly) > 0 and all(
        cross(a, b, c) >= 0
        for a, b in zip(poly, poly[1:] + poly[:1]) for c in poly
    )


def alternate(faces):
    poly = boundary(faces)
    ends = [i for i in range(len(poly))
            if cross(poly[i-1], poly[i], poly[(i+1) % len(poly)]) < 0]
    assert len(ends) == 4
    vertices = [poly[i] for i in ends]
    old = set.intersection(set(faces[0]), set(faces[1]))
    assert len(old) == 2
    if old in (set(vertices[:2]), set(vertices[2:])):
        poly = poly[ends[1]:] + poly[:ends[1]]
        a, b, c, d = (0, ends[2]-ends[1], ends[3]-ends[1],
                      len(poly)+ends[0]-ends[1])
    else:
        assert old in (set(vertices[1:3]), {vertices[3], vertices[0]})
        a, b, c, d = ends
    pieces = (poly[a:b+1], poly[c:d+1], poly[b:c+1] + poly[d:] + poly[:a+1])
    return all(map(convex, pieces))


def run():
    for name, f, g in (("original", source.f, source.g), ("half", half.f, half.g)):
        stats = Counter()
        for i, j in product(range(-32, 33), repeat=2):
            for (dx, dy), (ex, ey) in combinations(DIRECTIONS, 2):
                if (dx-ex, dy-ey) in DIRECTIONS:
                    continue
                def face(i, j):
                    def x(i, j):
                        return 10*i - source.p(i) - 3*j + f(i, j)

                    def y(i, j):
                        return 10*j - 3*i + g(i, j)

                    return [(x(i,j-1), y(i,j)), (x(i+1,j), y(i,j)),
                            (x(i+1,j), y(i+1,j+1)), (x(i+1,j+1), y(i,j+1)),
                            (x(i,j), y(i,j+1)), (x(i,j), y(i-1,j))]

                stats[alternate([face(i, j), face(i+dx, j+dy),
                                 face(i+ex, j+ey)])] += 1
        print(name, sorted(stats.items()))


if __name__ == "__main__":
    run()
