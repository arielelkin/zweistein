"""Generate two finite degree witnesses. Run flip-dual.py to check them."""
from ortools.sat.python import cp_model
from penrose_vertex_expand import board, rhombs


def witness(n, wanted):
    m = cp_model.CpModel()
    xs = [[m.new_bool_var('') for _ in range(3)] for i in rhombs]
    for x in xs:
        m.add_exactly_one(x)
    ys = {}
    for star in board():
        y = m.new_bool_var('')
        for p in star:
            ys[p] = y
        m.add(sum(xs[i][j % 2] for i, j in star) == 5 - len(star) + (n - 5) * y)
    for i, x in enumerate(xs):
        if any((i, j) not in ys for j in range(4)):
            continue
        row = [ys[i, j] for j in range(4)]
        for k, omit in [(2, None), (0, 1), (0, 3), (1, 0), (1, 2)]:
            region = [y for j, y in enumerate(row) if j != omit]
            for c in range(len(region) + 1):
                if (len(region), c) not in wanted:
                    m.add(sum(region) != c).only_enforce_if(x[k])
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = 0
    assert solver.solve(m) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
    print(n, ''.join(str(next(j for j, v in enumerate(x) if solver.value(v))) for x in xs))


if __name__ == '__main__':
    witness(7, {(3, 0), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2)})
    witness(8, {(3, 0), (3, 1), (3, 2), (4, 0), (4, 1)})
