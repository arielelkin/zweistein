"""Reconstruct the Sphinx, rotor cells and the rotating fan obstruction."""

from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path


CERTIFICATES = Path(__file__).resolve().parents[1] / "certificates"


def load(name):
    return json.loads((CERTIFICATES / name).read_text())


def polygon(points):
    return tuple(map(tuple, points))


def sides(points):
    return zip(points, points[1:] + points[:1])


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def times(k, a):
    return k * a[0], k * a[1]


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def turn(a, b, p):
    return cross(sub(b, a), sub(p, a))


def area2(points):
    return sum(cross(a, b) for a, b in sides(points))


def ccw(points):
    return points if area2(points) > 0 else points[::-1]


def same_vertices(a, b):
    return frozenset(a) == frozenset(b)


def sphinx_linear(k, hand, p):
    x, y = p if not hand else p[::-1]
    for _ in range(k):
        x, y = -y, x + y
    return x, y


def lattice_faces(points):
    """Get open lattice triangles by horizontal-ray containment of centroids."""
    xs, ys = zip(*points)
    contained = set()
    for x, y, down in product(range(min(xs), max(xs)), range(min(ys), max(ys)), range(2)):
        px = x + Fraction(1 + down, 3)
        py = y + Fraction(1 + down, 3)
        hits = 0
        for (ax, ay), (bx, by) in sides(points):
            if (ay > py) != (by > py):
                hits += ax + (bx - ax) * (py - ay) / (by - ay) > px
        if hits % 2:
            contained.add((x, y, down))
    return contained


def verify_sphinx():
    cert = load("sphinx-plane-examples-2026-12-18.json")
    sphinx = ((0, 0), (3, 0), (2, 1), (1, 1), (0, 2))
    trapezoid = ((0, 0), (3, 0), (2, 1), (0, 1))
    triangle = ((0, 1), (1, 1), (0, 2))
    rule = ((2, 1, (3, 0)), (4, 0, (0, 4)), (5, 1, (1, 2)), (2, 1, (6, 0)))

    def children(shape, factor=1):
        return [
            tuple(add(sphinx_linear(k, hand, p), times(factor, offset)) for p in shape)
            for k, hand, offset in rule
        ]

    def disjoint_faces(shapes):
        counts = Counter(face for shape in shapes for face in lattice_faces(shape))
        assert counts and max(counts.values()) == 1
        return set(counts)

    assert disjoint_faces([trapezoid, triangle]) == lattice_faces(sphinx)
    assert disjoint_faces(children(sphinx)) == lattice_faces(tuple(times(2, p) for p in sphinx))
    c = Fraction(4, 7), Fraction(8, 7)
    assert times(Fraction(1, 2), add(sphinx_linear(4, 0, c), (0, 4))) == c
    assert all(turn(a, b, c) > 0 for a, b in sides(triangle))

    # Track linear transforms by their ordered column vectors.
    orientations = {((1, 0), (0, 1))}
    for count in (3, 7, 11, 12):
        orientations = {
            tuple(add(times(i, a), times(j, b))
                  for i, j in [sphinx_linear(k, hand, (1, 0)), sphinx_linear(k, hand, (0, 1))])
            for a, b in orientations for k, hand, _ in rule
        }
        assert len(orientations) == count

    for prototiles, expected, key in [
        ([sphinx], (24, 24), "source_parser"),
        ([trapezoid, triangle], (20, 240), "split_y_parser"),
    ]:
        parsers = defaultdict(set)
        for a, b in orientations:
            positioned = [
                (species, tuple(add(times(x, a), times(y, b)) for x, y in child))
                for species, prototile in enumerate(prototiles) for child in children(prototile)
            ]
            for species, child in positioned:
                v = min(child)
                residue = v[0] % 2, v[1] % 2
                state = (species, frozenset(sub(p, v) for p in child), residue)
                parsers[state].add(frozenset(
                    (j, frozenset(add(sub(p, v), residue) for p in points))
                    for j, points in positioned
                ))
        for shift in product(range(2), repeat=2):
            fixes_states = all(
                (j, points, tuple(v % 2 for v in add(residue, shift))) in parsers
                for j, points, residue in parsers
            )
            assert fixes_states == (shift == (0, 0))
        clashes = Counter()
        for assemblies in parsers.values():
            for a, b in combinations(assemblies, 2):
                # The child vertex order is reconstructed by finding one
                # realizing cyclic order, including for the concave Sphinx.
                def uncovered_faces(difference):
                    return {
                        atom for j, child in difference
                        for k, hand in product(range(6), range(2))
                        for pose in [tuple(sphinx_linear(k, hand, p) for p in prototiles[j])]
                        for delta in [sub(min(child), min(pose))]
                        for placed in [tuple(add(p, delta) for p in pose)]
                        if same_vertices(placed, child)
                        for atom in lattice_faces(placed)
                    }

                overlap = uncovered_faces(a - b) & uncovered_faces(b - a)
                assert overlap
                clashes[len(overlap)] += 1
        assert (len(parsers), sum(clashes.values())) == expected
        assert {str(k): v for k, v in clashes.items()} == cert[key]["competing_parser_pairs_by_overlapping_atoms"]

    # Compare each stored singleton cell and its periods with a direct lattice box.
    for kind, native, offset, width, floor in [
        ("A", trapezoid, (5, 1), 5, 0), ("B", triangle, (1, 3), 1, 1)
    ]:
        cells = cert["singleton_periods"][kind]
        partner = tuple(sub(offset, p) for p in native)
        assert list(map(polygon, cells["faces"])) == [native, partner]
        assert disjoint_faces([native, partner]) == set(product(range(width), [floor], range(2)))
        assert list(map(tuple, cells["periods"])) == [(width, 0), (0, 1)]

    # Construct the same draw by adding hierarchy levels outside an existing patch.
    def nest_once(points):
        return tuple(add(times(2, sphinx_linear(2, 0, p)), (4, 0)) for p in points)

    def descend(shape, depth):
        if not depth:
            return [shape]
        return [tuple(add(sphinx_linear(k, hand, p), times(2 ** (depth - 1), offset)) for p in row)
                for k, hand, offset in rule for row in descend(shape, depth - 1)]

    def draw(shape):
        rows = [tuple(times(Fraction(1, 16), p) for p in row) for row in descend(shape, 4)]
        for _ in range(4):
            rows = [nest_once(row) for row in rows]
        return {frozenset(row) for row in rows}

    drawing = cert["drawing"]
    assert draw(sphinx) == {frozenset(map(tuple, p)) for p in drawing["source_sphinxes"]}
    for kind, shape in [("A", trapezoid), ("B", triangle)]:
        assert draw(shape) == {frozenset(map(tuple, p["polygon"]))
                               for p in drawing["triangle_trapezoid_faces"] if p["species"] == kind}
    print("Sphinx substitutions, both parent tables, drawing and singleton cells verified")


def rotor(s):
    a = ((0, 0), (-3, 4), (-3-s, 4), (-6-s, 0), (-6-s, -3), (-4, -3))
    b = ((0, 0), (-3, 4), (-5-s, 4), (-8-s, 0), (-4-s, -3), (-4, -3))
    return (
        (a, b),
        (a, tuple(sub((-3, 4), p) for p in a), tuple(add((1, 7), p) for p in b),
         tuple(sub((-2, 11), p) for p in b)),
        (9+2*s, 7),
        (2, 14),
    )


def verify_rotor():
    def endpoints(s):
        _, placed, u, v = rotor(s)
        for i, j, k, l, shift in [
            (0, 0, 1, 0, (0, 0)), (1, 1, 3, 4, times(-1, v)),
            (0, 1, 2, 4, (0, 0)), (1, 2, 2, 2, sub(u, v)),
            (0, 2, 3, 2, times(-1, u)), (1, 4, 3, 1, (0, 0)),
            (0, 3, 1, 3, times(-1, u)), (1, 5, 2, 5, (0, 0)),
            (0, 4, 2, 1, times(-1, v)), (2, 0, 3, 0, (0, 0)),
            (0, 5, 3, 5, times(-1, v)), (2, 3, 3, 3, times(-1, u)),
        ]:
            assert placed[i][j] == add(placed[k][(l+1) % 6], shift)
            assert placed[i][(j+1) % 6] == add(placed[k][l], shift)
            yield (i, j)
            yield (k, l)

    # All endpoint equalities are affine in s. Areas and turns are at most quadratic.
    for s in (0, 1):
        assert sorted(endpoints(s)) == list(product(range(4), range(6)))
    for s in (0, 1, 2):
        (a, b), placed, u, v = rotor(s)
        assert (area2(a), area2(b)) == (48+14*s, 64+14*s)
        assert cross(u, v) * 2 == sum(map(area2, placed))
    for shape in range(2):
        for i in range(6):
            for j in range(6):
                if j in (i, (i+1) % 6):
                    continue
                values = [
                    turn(points[i], points[(i+1) % 6], points[j])
                    for s in (0, 1, 2) for points in [rotor(s)[0][shape]]
                ]
                a, b, c = values
                quadratic = Fraction(c - 2*b + a, 2)
                linear = b - a - quadratic
                assert min(a, linear, quadratic) >= 0 and b > 0

    for s, suffix, row in zip((1, 2, 4), ("1562-1733", "1563-1734", "1565-1736"),
                              load("irrational-period.json"), strict=True):
        native, placed, u, v = rotor(s)
        assert row["id"] == "rotor-" + suffix
        assert list(map(polygon, row["polygons"])) == [tuple(times(5, p) for p in q) for q in native]
        witness = row["witness"]
        assert list(map(tuple, witness["period_vectors"])) == [times(5, u), times(5, v)]
        for species, expected, recorded in zip((0, 0, 1, 1), placed, witness["placements"], strict=True):
            assert recorded["species"] == species
            assert same_vertices(map(tuple, recorded["polygon"]), [times(5, p) for p in expected])
    print("Rotor edge cancellation, positive-s convexity and all three cells verified")


def right_order(points):
    a, b = max(combinations(points, 2), key=lambda ab: dot(sub(*ab), sub(*ab)))
    right, = set(points) - {a, b}
    long, short = sorted((a, b), key=lambda p: -dot(sub(p, right), sub(p, right)))
    return right, long, short


def pinwheel_rule(spin):
    fixed = (
        ((0, 0), (2, 0), (2, 1)), ((4, 0), (5, 0), (4, 2)),
        ((2, 1), (4, 1), (4, 2)),
    )
    center = (
        (((2, 0), (4, 0), (2, 1)), ((4, 1), (4, 0), (2, 1))) if spin else
        (((2, 0), (4, 0), (4, 1)), ((2, 0), (4, 1), (2, 1)))
    )
    big = (fixed[0], center[0], fixed[1], fixed[2], center[1])
    return tuple(tuple((Fraction(10-2*x-y, 5), Fraction(x-2*y, 5)) for x, y in p) for p in big)


def separated(a, b):
    return (any(all(turn(p, q, v) <= 0 for v in b) for p, q in sides(ccw(a)))
            or any(all(turn(p, q, v) <= 0 for v in a) for p, q in sides(ccw(b))))


def fan_patch():
    base = ((0, 0), (2, 0), (0, 1))
    for spin in (False, True):
        rule = pinwheel_rule(spin)
        assert all(turn(a, b, p) >= 0 for a, b in sides(base) for face in rule for p in face)
        assert all(abs(area2(face)) == Fraction(2, 5) for face in rule)
        assert all(separated(a, b) for a, b in combinations(rule, 2))
        handedness = Counter()
        for face in rule:
            right, long, short = right_order(face)
            a, b = sub(long, right), sub(short, right)
            assert dot(a, a) == Fraction(4, 5) and dot(b, b) == Fraction(1, 5)
            assert dot(a, b) == 0
            assert any(cross(v, a) == 0 for v in [(2, -1), (1, 2)])
            handedness[cross(a, b) > 0] += 1
        assert handedness[True] == (2 if spin else 0)

    rotating_rule = pinwheel_rule(True)

    def expand(face):
        right, long, short = right_order(face)
        return [
            tuple(add(right, add(times(x/2, sub(long, right)), times(y, sub(short, right))))
                  for x, y in child)
            for child in rotating_rule
        ]

    triangles = [base]
    for _ in range(4):
        triangles = [child for face in triangles for child in expand(face)]
    unit = 1875
    atoms = []
    for face in triangles:
        center = times(Fraction(1, 3), add(add(face[0], face[1]), face[2]))
        for a, b in sides(face):
            points = tuple(times(unit, p) for p in (a, b, center))
            assert all(x.denominator == y.denominator == 1 for x, y in points)
            atoms.append(tuple((int(x), int(y)) for x, y in ccw(points)))
    return atoms, tuple(times(unit, p) for p in base)


def fan_layers(atoms, outer):
    along_lines = defaultdict(list)
    graph = [set() for _ in atoms]
    distances = {}
    for i, face in enumerate(atoms):
        for a, b in sides(face):
            if any(turn(p, q, a) == turn(p, q, b) == 0 for p, q in sides(outer)):
                distances[i] = 0
            x, y = sub(b, a)
            if x:
                slope = Fraction(y, x)
                key, positions = (slope, a[1] - slope*a[0]), (a[0], b[0])
            else:
                key, positions = (None, a[0]), (a[1], b[1])
            along_lines[key].append((*sorted(positions), i))
    for intervals in along_lines.values():
        intervals.sort()
        for j, (_, high, i) in enumerate(intervals):
            for low, _, k in intervals[j+1:]:
                if low >= high:
                    break
                graph[i].add(k)
                graph[k].add(i)
    frontier = deque(distances)
    while frontier:
        i = frontier.popleft()
        for j in graph[i] - distances.keys():
            distances[j] = distances[i] + 1
            frontier.append(j)
    assert len(distances) == len(atoms)
    return distances


def fan_placements(native, required, atoms, outer, cap):
    """Map the first side to vertex pairs and certify convex atom unions by area."""
    diameter2 = max(dot(sub(a, b), sub(a, b)) for a, b in combinations(native, 2))
    anchor = required[0]
    near = {p for face in atoms for p in face if dot(sub(p, anchor), sub(p, anchor)) <= diameter2}
    nearby_atoms = [face for face in atoms if set(face) <= near]
    direction = sub(native[1], native[0])
    length2 = dot(direction, direction)
    coordinates = [
        (dot(direction, sub(p, native[0])), cross(direction, sub(p, native[0])))
        for p in native
    ]
    assert all(area2(face) == area2(atoms[0]) for face in atoms)
    answer = set()
    for a, b in product(near, repeat=2):
        u, v = sub(b, a)
        if u*u + v*v != length2:
            continue
        for hand in (1, -1):
            pts = [
                (a[0] * length2 + x*u - hand*y*v, a[1] * length2 + x*v + hand*y*u)
                for x, y in coordinates
            ]
            if any(x % length2 or y % length2 for x, y in pts):
                continue
            placed = ccw(tuple((x // length2, y // length2) for x, y in pts))
            if not set(placed) <= near or any(turn(c, d, p) < 0 for c, d in sides(outer) for p in placed):
                continue
            if any(turn(c, d, p) < 0 for c, d in sides(placed) for p in required):
                continue
            group = [face for face in nearby_atoms
                     if all(turn(c, d, p) >= 0 for c, d in sides(placed) for p in face)]
            if len(group) <= cap and len(group) * area2(atoms[0]) == area2(placed):
                answer.add(frozenset(placed))
    return answer


def verify_pinwheel():
    record = load("pinwheel-spin.json")["results"][4]
    diagnostic = record["diagnostic"]
    atoms, outer = fan_patch()
    assert (record["depth"], record["cut"], record["limit"], record["unit"]) == (4, "fan111", 12, 1875)
    assert len(atoms) == record["atoms"]
    layers = fan_layers(atoms, outer)
    assert sum(d >= 11 for d in layers.values()) == record["result"]["need"]
    assert diagnostic["indices"] == [1865, 1871] and diagnostic["classes"] == [13, 67]
    for i, expected in zip(diagnostic["indices"], diagnostic["required"], strict=True):
        assert layers[i] >= 11 and same_vertices(atoms[i], map(tuple, expected))
        for row in diagnostic["choices"]:
            species = row["shape"]
            native = polygon(record["shapes"][species]["polygon"])
            placed = frozenset(map(tuple, row["polygon"]))
            assert fan_placements(native, atoms[i], atoms, outer, 12) == ({placed} if i in row["covers"] else set())
    pin = (920, 900)
    assert [
        [turn(a, b, pin) for a, b in sides(polygon(row["polygon"]))]
        for row in diagnostic["choices"]
    ] == [[10050, 2020, 2420, 3285, 19725], [10050, 13140, 5880, 3520, 4910]]
    print("Both pinwheel rules and the rotating fan's unique incompatible placements verified")


if __name__ == "__main__":
    verify_sphinx()
    verify_rotor()
    verify_pinwheel()
