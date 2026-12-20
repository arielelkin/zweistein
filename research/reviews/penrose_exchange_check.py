"""Rebuild exchange faces from geometric seams and check with Z3."""

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

import z3

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "searches"))
from penrose_spoke_geometry import audit_source, rh, rhombs, unit_angle


KINDS = [int(kind) for kind, _ in rh]
TARGETS = ((5, 5), (5, 6), (6, 5), (7, 5), (6, 6))
PASSES = {
    "0": {(5, 5), (5, 6)},
    "1": {(5, 5), (5, 6), (6, 5)},
    "01": {(5, 5), (5, 6), (6, 5)},
}


def source():
    audit_source()
    corners = defaultdict(list)
    sides = defaultdict(list)
    for i, face in enumerate(rhombs):
        for j, vertex in enumerate(face):
            corners[vertex].append((i, j))
            sides[frozenset((vertex, face[(j + 1) % 4]))].append((i, vertex))

    links = {}
    for vertex, tiles in corners.items():
        if sum(unit_angle(i, j) for i, j in tiles) != 10:
            continue
        # A face departing the vertex has its opposite on its right.
        links[vertex] = []
        for i, j in tiles:
            edge = frozenset((vertex, rhombs[i][(j + 1) % 4]))
            other, = [k for k, start in sides[edge] if start != vertex]
            links[vertex].append((edge, (other, i)))
        assert len({a for _, (a, _) in links[vertex]}) == len(tiles)
        assert {a for _, (a, _) in links[vertex]} == {b for _, (_, b) in links[vertex]}
    return links, sides


def check_parity(links, sides):
    triples = [arcs for arcs in links.values() if len(arcs) == 3]
    all_seams = Counter(edge for arcs in triples for edge, _ in arcs)
    touched = {i for arcs in triples for _, (i, _) in arcs}
    assert (len(rhombs), len(triples), len(touched), max(all_seams.values())) == (430, 215, 420, 1)
    nbrs = [set() for _ in rhombs]
    for contacts in sides.values():
        if len(contacts) == 2:
            (i, _), (j, _) = contacts
            nbrs[i].add(j)
            nbrs[j].add(i)
    assert KINDS[6] == 0 and len(nbrs[6]) == 4 and all(KINDS[j] == 1 for j in nbrs[6])
    cycle = (2, 45, 21, 88, 50)
    for k, i in enumerate(cycle):
        assert KINDS[i] == 1 and len(nbrs[i]) == 4
        assert {j for j in nbrs[i] if KINDS[j] == 1} == {cycle[k - 1], cycle[(k + 1) % 5]}


def merge(links, mode):
    joins = defaultdict(set)
    cut = set()
    suspect = set()
    for vertex, arcs in links.items():
        monochrome = [(edge, a, b) for edge, (a, b) in arcs if KINDS[a] == KINDS[b]]
        if len(arcs) == 3:
            (edge, a, _), = monochrome
            if str(KINDS[a]) in mode:
                other, = edge - {vertex}
                joins[vertex].add(other)
                joins[other].add(vertex)
                cut.add(edge)
        for edge, a, _ in monochrome:
            if str(KINDS[a]) in mode and not edge <= links.keys():
                suspect.add(vertex)

    polys = []
    covered = Counter()
    removed = Counter()
    seen = set()
    for vertex in links:
        if vertex in seen:
            continue
        component = {vertex}
        pending = [vertex]
        while pending:
            adjacent = joins[pending.pop()] - component
            component.update(adjacent)
            pending.extend(adjacent)
        seen.update(component)
        if component & suspect or not component <= links.keys():
            continue
        successor = {}
        for x in component:
            for edge, (a, b) in links[x]:
                covered[a] += 1
                if edge in cut:
                    removed[a] += 1
                else:
                    assert a not in successor
                    successor[a] = b
        first = min(successor)
        poly = [first]
        while successor[poly[-1]] != first:
            nxt = successor[poly[-1]]
            assert nxt not in poly
            poly.append(nxt)
        assert len(poly) == len(successor)
        polys.append(tuple(poly))

    full = {i: 4 - removed[i] for i, n in covered.items() if n == 4}
    assert len(full) == {"0": 330, "1": 270, "01": 260}[mode]
    occurrences = Counter(i for face in polys for i in face)
    assert all(occurrences[i] == degree for i, degree in full.items())
    return polys, full


def transforms(face, word):
    n = len(face)
    for origin in range(n):
        for direction in (1, -1):
            indices = tuple((origin + direction * i) % n for i in range(n))
            if tuple(KINDS[face[i]] for i in indices) == word:
                yield indices


def solve(polys, full, targets, uniform):
    s = z3.Solver()
    incidents = defaultdict(list)
    templates = {}
    for k, face in enumerate(polys):
        n = len(face)
        diagonals = {
            (a, b): z3.Bool(f"d{k}_{a}_{b}")
            for a, b in combinations(range(n), 2)
            if 1 < b - a < n - 1
        }
        for (a, b), diagonal in diagonals.items():
            incidents[face[a]].append(diagonal)
            incidents[face[b]].append(diagonal)
        for a, b, c, d in combinations(range(n), 4):
            s.add(z3.Or(z3.Not(diagonals[a, c]), z3.Not(diagonals[b, d])))
        if uniform:
            word = tuple(KINDS[i] for i in face)
            orbit = [seq[j:] + seq[:j] for seq in (word, word[::-1]) for j in range(n)]
            label = min(orbit)
            word, template = templates.setdefault(label, (word, diagonals))
            options = []
            for mapping in transforms(face, word):
                options.append(z3.And([
                    diagonal == diagonals[tuple(sorted((mapping[a], mapping[b])))]
                    for (a, b), diagonal in template.items()
                ]))
            s.add(z3.And(options) if uniform == "rigid" else z3.Or(options))
    for i, old in full.items():
        gain = targets[KINDS[i]] - old
        terms = [(d, 1) for d in incidents[i]]
        s.add(z3.PbEq(terms, gain) if terms else gain == 0)
    return s.check()


def main():
    links, sides = source()
    check_parity(links, sides)
    for mode in PASSES:
        polys, full = merge(links, mode)
        print(mode, len(full), sorted(Counter(map(len, polys)).items()), flush=True)
        for targets in TARGETS:
            for variant in ("rigid", "uniform", ""):
                result = solve(polys, full, targets, variant)
                print(mode, targets, variant or "degree", result, flush=True)
                expected = z3.sat if not variant and targets in PASSES[mode] else z3.unsat
                assert result == expected


if __name__ == "__main__":
    main()
