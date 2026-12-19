"""Find an A2 incidence with a coincident cut incident to a degree-six face."""
import argparse
import json
from pathlib import Path

from ortools.sat.python import cp_model

from a2_coincident import routes, board, closed


ARC_CODES = {"": 0, "+": 1, "-": 2, "+-": 3, "-+": 4, "c": 5}
ARC_MATES = [(0, 0), (1, 2), (2, 1), (3, 3), (4, 4), (5, 5)]


def incidence_row(word):
    arcs = word.replace("*", ".").split(".")[1:]
    hits = tuple(int(mark == "*") for mark in word if mark in ".*")
    return tuple(ARC_CODES[arc] for arc in arcs) + hits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, default=9)
    depth = parser.parse_args().depth
    cells = board(depth)
    model = cp_model.CpModel()
    arcs = {}
    hits = {}
    for i, (valences, neighbors) in cells.items():
        degree = len(valences)
        arcs[i] = [model.new_int_var(0, 5, "") for _ in valences]
        hits[i] = [model.new_bool_var("") for _ in valences]
        possible = sorted({
            incidence_row(word)
            for n, m in ((5, 5), (5, 6), (6, 6))
            for word, _ in routes(degree, n, m)
        })
        model.add_allowed_assignments(arcs[i] + hits[i], possible)
    for star in closed(depth):
        model.add(sum(hits[i][k] for i, k in star) <= 5 - len(star))
    choices = []
    for i, (valences, neighbors) in cells.items():
        for k, j in enumerate(neighbors):
            if j not in cells or j <= i:
                continue
            mate_valences, mate_neighbors = cells[j]
            model.add_allowed_assignments(
                [arcs[i][k], arcs[j][mate_neighbors.index(i)]], ARC_MATES)
            if max(len(valences), len(mate_valences)) == 6:
                selected = model.new_bool_var("")
                model.add(arcs[i][k] == ARC_CODES["c"]).only_enforce_if(selected)
                choices.append(selected)
    model.add_bool_or(choices)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = 0
    solver.parameters.max_deterministic_time = 5
    status = solver.solve(model)
    print(len(choices), solver.status_name(status))
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out = {i: [list(map(solver.value, arcs[i])), list(map(solver.value, hits[i]))]
               for i in cells}
        path = Path(__file__).resolve().parents[1] / "certificates" / "a2-coincident-incidence.json"
        path.write_text(json.dumps({"depth":depth,"faces":out}, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
