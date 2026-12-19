"""Search A2 incidence before fitting real angles, learning infeasible subpatches."""
import argparse
import json
from fractions import Fraction
from functools import lru_cache
from math import ceil
from pathlib import Path

import z3
from ortools.sat.python import cp_model

from a2_coincident import routes, board, closed
from a2_coincident_incidence import ARC_CODES, ARC_MATES, incidence_row
from a2_coincident_rational import layouts

ANGLE_COUNTS = (0, 1, 1, 2, 2, 1)
SPECIES = ((5, 5), (5, 6), (6, 6))


def edges(cells):
    for i, (_, neighbors) in cells.items():
        for k, j in enumerate(neighbors):
            if j in cells and j > i:
                yield i, k, j, cells[j][1].index(i)


def fit(cells, stars, rows, limit, minimum, allow_supplements):
    solver = z3.SolverFor("QF_LRA")
    solver.set(rlimit=limit)
    p = tuple(z3.Real(f"p{k}") for k in range(5))
    q = tuple(z3.Real(f"q{k}") for k in range(6))
    lower = z3.Q(minimum.numerator, minimum.denominator)
    solver.add(*(z3.And(angle > lower, angle < 1) for angle in p + q))
    solver.add(sum(p) == 3, sum(q) == 4)
    if not allow_supplements:
        for k in range(5):
            solver.add(p[k] + p[k - 1] != 1)
    guard = {i: z3.Bool(f"face_{i}") for i in cells}
    junctions = {}
    arcs = {}
    for i, (valences, _) in cells.items():
        degree = len(valences)
        junctions[i] = [z3.Real(f"j{i}_{k}") for k in range(degree)]
        codes = rows[i][:degree]
        arcs[i] = [[z3.Real(f"a{i}_{k}_{r}") for r in range(ANGLE_COUNTS[code])]
                   for k, code in enumerate(codes)]
        choices = set()
        for sectors, marks in layouts(degree, rows[i], p, q):
            equations = [x == y for x, y in zip(junctions[i], sectors, strict=True)]
            for actual, expected in zip(arcs[i], marks, strict=True):
                equations.extend(x == y for x, y in zip(actual, expected, strict=True))
            choices.add(z3.And(equations))
        solver.add(z3.Implies(guard[i], z3.Or(sorted(choices, key=str))))
    for i, k, j, l in edges(cells):
        pairs = zip(arcs[i][k], reversed(arcs[j][l]), strict=True)
        same = [x + y == 2 if rows[i][k] == ARC_CODES["c"] else x == y
                for x, y in pairs]
        solver.add(z3.Implies(z3.And(guard[i], guard[j]), z3.And(same)))
    for star in stars:
        solver.add(z3.Implies(z3.And([guard[i] for i, _ in star]),
                              sum(junctions[i][k] for i, k in star) == 2))
    result = solver.check(*guard.values())
    if result == z3.sat:
        model = solver.model()
        return "sat", [str(model.eval(angle)) for angle in p + q]
    if result == z3.unsat:
        learned = sorted(int(str(value).split("_")[1]) for value in solver.unsat_core())
        assert solver.check(*(guard[i] for i in learned)) == z3.unsat
        return "unsat", learned
    return "unknown", solver.reason_unknown()


@lru_cache(None)
def projection(degree, row, edge_ports, vertex_ports):
    """Keep only sector assignments seen by a retained core."""
    p = tuple(z3.Real(f"p{k}") for k in range(5))
    q = tuple(z3.Real(f"q{k}") for k in range(6))
    def canonical(angle):
        return z3.simplify(angle, sort_sums=True).sexpr()

    options = set()
    for sectors, marks in layouts(degree, row, p, q):
        options.add((
            tuple(canonical(sectors[k]) for k in vertex_ports),
            tuple(tuple(canonical(angle) for angle in marks[k]) for k in edge_ports)
        ))
    return tuple(row[k] for k in edge_ports), frozenset(options)


def broaden_core(cells, stars, evidence, candidates, incidence):
    core = set(evidence)
    live_stars = [star for star in stars if all(i in core for i, _ in star)]
    groups = {}
    for i in evidence:
        neighbors = cells[i][1]
        degree = len(neighbors)
        edge_ports = tuple(k for k, j in enumerate(neighbors) if j in core)
        vertex_ports = tuple(sorted(k for star in live_stars for j, k in star if i == j))
        target = projection(degree, incidence[i], edge_ports, vertex_ports)
        groups[i] = [index for index, row in enumerate(candidates[i])
                     if projection(degree, row, edge_ports, vertex_ports) == target]
        assert groups[i]
    return groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minimum", type=Fraction, default=Fraction(1, 3))
    parser.add_argument("--allow-supplements", action="store_true")
    parser.add_argument("--depth", type=int, default=7)
    parser.add_argument("--steps", type=int, default=100)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--project", action="store_true")
    parser.add_argument("--coincidence", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not 0 < args.minimum < 1:
        parser.error("--minimum must be between zero and one")
    cells = board(args.depth)
    stars = closed(args.depth)
    model = cp_model.CpModel()
    arcs, hits, row_ids, rows = {}, {}, {}, {}
    for i, (valences, _) in cells.items():
        degree = len(valences)
        arcs[i] = [model.new_int_var(0, 5, "") for _ in valences]
        hits[i] = [model.new_bool_var("") for _ in valences]
        rows[i] = sorted({incidence_row(word) for n, m in SPECIES
                          for word, _ in routes(degree, n, m)})
        row_ids[i] = model.new_int_var(0, len(rows[i]) - 1, f"row_{i}")
        model.add_allowed_assignments(
            [row_ids[i]] + arcs[i] + hits[i],
            [(k,) + row for k, row in enumerate(rows[i])])
    for star in stars:
        model.add(sum(hits[i][k] for i, k in star) <= ceil(2 / args.minimum) - 1 - len(star))
    choices = []
    for i, k, j, l in edges(cells):
        model.add_allowed_assignments([arcs[i][k], arcs[j][l]], ARC_MATES)
        if max(len(arcs[i]), len(arcs[j])) == 6:
            selected = model.new_bool_var("")
            model.add(arcs[i][k] == ARC_CODES["c"]).only_enforce_if(selected)
            choices.append(selected)
    if args.coincidence:
        model.add_bool_or(choices)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = args.seed
    solver.parameters.max_deterministic_time = 5
    output = args.output.open("x") if args.output else None
    try:
        for step in range(args.steps):
            status = solver.solve(model)
            if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                print(step, solver.status_name(status), flush=True)
                break
            indices = {i: solver.value(row_ids[i]) for i in cells}
            incidence = {i: rows[i][index] for i, index in indices.items()}
            result, evidence = fit(cells, stars, incidence, 10_000_000, args.minimum, args.allow_supplements)
            print(step, result, evidence, flush=True)
            record = {"step": step, "incidence": incidence, "result": result,
                      "evidence": evidence}
            if result == "unsat" and args.project:
                groups = broaden_core(cells, stars, evidence, rows, incidence)
                record["projection_sizes"] = {i: len(group) for i, group in groups.items()}
                print("projection", record["projection_sizes"], flush=True)
                belongs = []
                for i, group in groups.items():
                    literal = model.new_bool_var("")
                    domain = cp_model.Domain.from_values(group)
                    model.add_linear_expression_in_domain(row_ids[i], domain).only_enforce_if(literal)
                    model.add_linear_expression_in_domain(row_ids[i], domain.complement()).only_enforce_if(~literal)
                    belongs.append(literal)
                model.add_bool_or([~literal for literal in belongs])
            if output:
                output.write(json.dumps(record) + "\n")
                output.flush()
            if result != "unsat":
                break
            if not args.project:
                model.add_forbidden_assignments([row_ids[i] for i in evidence],
                                                [[indices[i] for i in evidence]])
    finally:
        if output:
            output.close()


if __name__ == "__main__":
    main()
