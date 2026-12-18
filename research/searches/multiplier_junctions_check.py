"""Cross-check the junction obstruction by SMT over the observed block language."""
from itertools import product
from z3 import Int, Or, Solver, unsat


def verify(k):
    # alpha = a / b, not necessarily reduced.
    a, b = 12, 11
    rows = []
    for _ in range(70):
        p,q = (2,1) if k*a < 3*b else (k,3)
        row = []
        for i in range(-40,40):
            left = (i*a) // b
            bot = ((i+1)*a) // b - left
            top = ((i+1)*a*p) // (b*q) - (i*a*p) // (b*q)
            c = p*left - q*((i*a*p) // (b*q))
            # The right carry follows from these four fields.
            row.append(((p,q),bot,top,c))
        rows.append(row)
        a,b = a*p,b*q
    keys = sorted(set(sum(rows, [])))
    ids = {w:Int(f'site_{j}') for j,w in enumerate(keys)}
    solver = Solver()
    for x in ids.values():
        solver.add(Or(x == 1, x == -1, x == 0))
    # Forbid both directions of each two-cycle being present. Use a Boolean
    # orientation for each unordered pair of signs, even absent ones.
    from z3 import Bool, Not
    order = {(u,v):Bool(f'{u}_before_{v}') for u,v in product((-1,0,1), repeat=2) if u<v}
    seen = set()
    for lower,upper in zip(rows, rows[1:]):
        for key in zip(lower, lower[1:], upper, upper[1:]):
            if key in seen:
                continue
            seen.add(key)
            sw,se,nw,ne = (ids[w] for w in key)
            solver.add(Or(sw==1, ne==1, se==-1, nw==-1))
            for u,v in product((-1,0,1),repeat=2):
                allowed = order[u,v] if u<v else Not(order[v,u]) if u>v else False
                solver.add(Or(sw!=u, se!=u, nw!=v, ne!=v, allowed))
    answer = solver.check()
    print(len(keys), len(seen), answer)
    assert answer == unsat


if __name__ == '__main__':
    verify(2)
    verify(1)
