"""Weighted torus star/bank census at a fixed exact chart point."""
from ast import literal_eval
from collections import defaultdict
from fractions import Fraction
from itertools import product
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import z3

BASE = Path(__file__).resolve().parents[1]
EXPONENTS = {"0": (0, -2, -2, -1, 0), "1": (0, -2, -1, -1, 0)}
ANGLE = {"0": 0, "1": 2, "2": -1}

def load(path):
    spec = spec_from_file_location(path.stem, path)
    result = module_from_spec(spec)
    spec.loader.exec_module(result)
    return result

def solve(profile, aliases, weight, timeout=3000, metric=None):
    continuous = load(BASE / "searches/three-angle-right-continuous-flow.py")
    records = {}
    ordinary, lengths = continuous.flow.build(profile, aliases, mixed_required=True, records=records)
    constraints = continuous.closure_constraints(profile, lengths)
    c, s = z3.Reals("cos_b sin_b")
    solver = z3.SolverFor("QF_LRA")
    solver.set(timeout=timeout)
    solver.add(*ordinary.assertions(), *[z3.substitute(row, (c, z3.RealVal("3/5")),
                      (s, z3.RealVal("4/5"))) for row in constraints])
    if metric is not None:
        solver.add(*(length == value for length, value in zip(lengths, metric)))
    powers = EXPONENTS[profile[0]] + EXPONENTS[profile[1]]
    labels = "".join(("01022", "01202")[int(word)] for word in profile)

    def next_vertex(v):
        return v-v%5+(v+1)%5

    def previous_vertex(v):
        return v-v%5+(v-1)%5

    def monomial(exponent):
        return z3.RealVal(str(weight**exponent))

    def ray(a, b):
        return tuple(sorted((a, b)))

    rows = defaultdict(list)
    for species in range(2):
        for hand in (-1, 1):
            count = z3.FreshReal()
            solver.add(count >= 0)
            for vertex in range(5*species, 5*species+5):
                rows[vertex, hand].append(-count)

    incident = {edge: vertex for edge in range(10)
                for vertex in (edge, next_vertex(edge)) if labels[vertex] == "0"}

    def equal(first, second):
        return first == second or tuple(sorted((first, second))) in aliases

    def other(edge, vertex):
        return edge+next_vertex(edge)-vertex

    banks = [((vertex, edge), (other(edge, vertex), edge), None)
             for edge in range(10) if edge not in incident
             for vertex in (edge, next_vertex(edge))]
    for i, j in product(incident, repeat=2):
        vi, vj = incident[i], incident[j]
        u, v = vi+previous_vertex(vi)-i, vj+previous_vertex(vj)-j
        join = ray((other(u, vi), u), (other(v, vj), v))
        if equal(u, v) and not all(labels[corner] == "1" for corner, _ in join):
            banks.append(((other(i, vi), i), (other(j, vj), j), join))

    blocks = []
    for first, second in product(banks, repeat=2):
        if any(labels[a[0]] == labels[b[0]] == "1" for a, b in zip(first[:2], second[:2])):
            continue
        if first[2] and second[2] and equal(first[0][1], second[0][1]):
            continue
        blocks.append(("block", first, second))

    for record in [r for r in records.values() if r[0] == "triple"] + blocks:
        if record[0] == "triple":
            _, vertices, edges = record
            # The oriented flow lists lower i against upper i+1, in
            # clockwise cyclic order. Traverse in counterclockwise order.
            fan = list(zip(vertices, edges))[::-1]
            reflected = [(vertex, vertex+previous_vertex(vertex)-lower)
                         for vertex, lower in reversed(fan)]
            for fan in (fan, reflected):
                count = z3.FreshReal()
                solver.add(count >= 0)
                height = 0
                for index, (vertex, lower) in enumerate(fan):
                    upper = vertex+previous_vertex(vertex)-lower
                    hand = 1 if lower == vertex else -1
                    rows[vertex, hand].append(monomial(height-hand*powers[lower])*count)
                    height += ANGLE[labels[vertex]]
                    rows[ray((vertex, upper), fan[(index+1)%3])].append(monomial(height)*count)
                assert height == 0
            continue
        _, first, second = record
        for mirror in (-1, 1):
            count = z3.FreshReal()
            solver.add(count >= 0)
            a, b = first[:2]
            c, d = second[:2]
            solver.add(z3.Implies(count > 0, lengths[a[1]] + (lengths[b[1]] if first[2] else 0)
                                              == lengths[c[1]] + (lengths[d[1]] if second[2] else 0)))
            rows[ray(a, c)].append(-count)
            rows[ray(b, d)].append(-count)
            for side, (left, right, join) in ((mirror, first), (-mirror, second)):
                if join:
                    rows[join].append(-count)
                    for (endpoint, edge), direction in ((left, 1), (right, -1)):
                        vertex = edge+next_vertex(edge)-endpoint
                        hand = side*direction*(1 if edge == endpoint else -1)
                        rows[vertex, hand].append(monomial(-hand*powers[edge])*count)

    solver.add(*(z3.Sum(terms) == 0 for terms in rows.values()))
    # Normalize weighted tile counts independently of the unweighted census.
    for species in range(2):
        counts = [-rows[5*species, hand][0] for hand in (-1, 1)]
        solver.add(z3.Sum(counts) > 0)
    return solver.check()

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--control"]:
        metric = (152,92,156,35,111,156,64,152,35,83)
        result = solve("00", ((0,7),(2,5)), Fraction(2), timeout=10000, metric=metric)
        print("crossed annulus", result)
        assert result == z3.sat
        sys.exit()
    if len(sys.argv) == 4 and sys.argv[1] == "--case":
        print(solve(sys.argv[2], literal_eval(sys.argv[3]), Fraction(2)))
        sys.exit()
    assert not sys.argv[1:]
    import subprocess
    for profile in ("00", "01", "11"):
        for line in (BASE / f"certificates/three-angle-right-crown-gate-{profile}.txt").read_text().splitlines():
            if line.startswith(profile+" ("):
                aliases = literal_eval(line[3:line.rindex(" [")])
                try:
                    status = subprocess.check_output(
                        [sys.executable, __file__, "--case", profile, repr(aliases)],
                        timeout=12, text=True,
                    ).strip()
                except subprocess.TimeoutExpired:
                    status = "unknown"
                print(profile, aliases, status, flush=True)
