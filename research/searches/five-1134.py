"""Periodic alternatives for whole-edge pentagons 00123, 01134."""
import json
from pathlib import Path
import sys

import z3

from pentagon_six_lengths import amount, check, model, search

WORD = tuple(map(int, "0012301134"))
GOOD = "0055 028 111 1111 126 337 4444 4499".split()
DUAL = (8, 7, 6, 5, 9, 3, 2, 1, 0, 4)
CERTIFICATE = Path(__file__).parent.parent / "certificates" / "five-1134.json"


def constraints():
    solver, angles, weights = model(WORD)
    for indices in (tuple(range(10)), DUAL):
        def link(name):
            return tuple(sorted(indices[int(i)] for i in name))

        good = {link(name) for name in GOOD}
        ends = {indices[i] for i in (0, 1, 2, 4)}
        high = [z3.Real(f"h{i}") for i in indices]
        pairs = sum(v for t, v in weights.items() if amount(t) == link("337"))
        loss = sum(v * sum(i in ends for i, d in t)
                   for t, v in weights.items() if amount(t) not in good)
        solver.add(pairs <= loss + 2*high[0] + 2*high[2] + high[6] + high[9])
    return solver, angles, weights


def exclude(solver, angles, cell):
    links = check(WORD, *cell)
    solver.add(z3.Or([sum(angles[i] for i in u) != 2 for u in links]))


def generate():
    solver, angles, weights = constraints()
    cells = []
    while True:
        status = solver.check()
        if status == z3.unsat:
            return cells
        assert status == z3.sat
        solution = solver.model()
        support = {amount(t) for t, v in weights.items()
                   if solution.eval(v).as_fraction()}
        cell = search(WORD, support, 8, 4000) or search(WORD, support, 16, 90000)
        assert cell and set(check(WORD, *cell)) <= support
        cells.append(cell)
        exclude(solver, angles, cell)


if __name__ == "__main__":
    assert __debug__
    if sys.argv[1:] == ["--generate"]:
        print(json.dumps(generate(), indent=1))
    else:
        assert not sys.argv[1:]
        solver, angles, _ = constraints()
        cells = json.loads(CERTIFICATE.read_text())
        for cell in cells:
            exclude(solver, angles, cell)
        assert solver.check() == z3.unsat
        print("Cell sizes", [len(faces) for faces, _ in cells])
        print("Remaining system UNSAT")
