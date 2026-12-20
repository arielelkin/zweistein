"""Generate a formal assignment of the exceptional mask, no polygon metric."""
from pathlib import Path
import runpy
import ortools
from ortools.sat.python import cp_model

root = Path(__file__).parent
src = runpy.run_path(str(root / 'rotating-fit.py'))
fans, adj = src['fans'], src['adj']
points = sorted(fans)
model = cp_model.CpModel()
var = {(p, q): model.new_bool_var('') for p in points if len(fans[p]) == 5
       for q in adj[p] if q in fans and len(fans[q]) == 7}
for p in points:
    row = [v for pair, v in var.items() if p in pair]
    if all(q in fans for q in adj[p]):
        model.add_exactly_one(row)
    else:
        model.add_at_most_one(row)
solver = cp_model.CpSolver()
solver.parameters.num_workers = 1
solver.parameters.random_seed = 0
assert solver.solve(model) == cp_model.OPTIMAL
print('OR-Tools', ortools.__version__)
data = root.parent / 'certificates' / 'rotating-fit-matching.txt'
data.write_text(''.join(f'{points.index(p)} {points.index(q)}\n'
                        for (p, q), v in var.items() if solver.value(v)))
src['check_assignment']()
