"""Necessary five-side crown compatibility in the continuous right profiles."""
from ast import literal_eval
from collections import defaultdict
from itertools import product
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import argparse

import z3

BASE = Path(__file__).resolve().parents[1]


def add_crowns(solver, L, profile, aliases):
    angles = "".join(("01022", "01202")[int(word)] for word in profile)

    def nxt(vertex):
        return vertex - vertex % 5 + (vertex + 1) % 5

    def prev(vertex):
        return vertex - vertex % 5 + (vertex - 1) % 5

    ends = {edge: (edge, nxt(edge)) for edge in range(10)}
    right = {edge: v for edge, vertices in ends.items() for v in vertices if angles[v] == "0"}

    def equal(i, j):
        return i == j or tuple(sorted((i, j))) in aliases

    def far(edge, vertex):
        return sum(ends[edge]) - vertex

    def mate(edge):
        vertex = right[edge]
        return prev(vertex) + vertex - edge

    # Bank atoms are oriented along the common tangent.
    banks = [((edge, v),) for edge in ends if edge not in right for v in ends[edge]]
    for i, j in product(right, repeat=2):
        k, l = mate(i), mate(j)
        if equal(k, l) and (angles[far(k, right[i])], angles[far(l, right[j])]) != ("1", "1"):
            banks.append(((i, far(i, right[i])), (j, right[j])))

    options = defaultdict(dict)
    rays = defaultdict(set)

    def add(edge, descriptors, row):
        options[edge].setdefault(descriptors, set()).add(row)

    for A, B in product(banks, repeat=2):
        u, v = B[0][1], far(*B[-1])
        if angles[A[0][1]] == angles[u] == "1" or angles[far(*A[-1])] == angles[v] == "1":
            continue
        if len(A) == len(B) == 2 and equal(A[0][0], B[0][0]):
            continue
        row = tuple(edge for edge, _ in A), tuple(edge for edge, _ in B)
        rays[(A[0], B[0])].add(row)
        for i, (edge, initial) in enumerate(A):
            if edge != initial:
                continue
            start = ("full", u, B[0][0]) if i == 0 else ("join", right[A[0][0]], mate(A[0][0]))
            finish = ("full", v, B[-1][0]) if i == len(A) - 1 else ("join", right[A[-1][0]], mate(A[-1][0]))
            add(edge, (start, finish), row)

    for i, j in product(right, repeat=2):
        if not equal(i, j):
            continue
        v, w = right[i], right[j]
        b, e = far(i, v), far(j, w)
        if angles[b] == angles[e] == "1":
            continue
        D = (("across", w, j), ("full", e, j))
        row = ((i,), (j,))
        add(i, D if i == v else D[::-1], row)
        rays[((i, b), (j, e))].add(row)

    flags = {}

    def equations(rows):
        choices = []
        for left, right in sorted(rows):
            key = tuple(sorted(left)), tuple(sorted(right))
            if key[0] == key[1]:
                return z3.BoolVal(True)
            key = tuple(sorted(key))
            if key not in flags:
                flags[key] = flag = z3.FreshBool("crown_bank")
                solver.add(z3.Implies(flag, z3.Sum(*(L[k] for k in key[0])) ==
                                           z3.Sum(*(L[k] for k in key[1]))))
            choices.append(flags[key])
        return z3.Or(*choices)

    choice = {}
    counts = []
    for edge in range(10):
        choice[edge] = variable = z3.Real(f"side{edge}")
        possibilities = []
        for i, rows in enumerate(options[edge].values()):
            possibilities.append(z3.And(variable == i, equations(rows)))
        solver.add(z3.Or(*possibilities))
        counts.append(len(possibilities))

    def compatible(previous, following, vertex):
        if angles[vertex] == "0":
            return {previous[0], following[0]} == {"join", "across"} and previous[1:] == following[1:]
        if sorted([angles[vertex], angles[previous[1]], angles[following[1]]]) != ["1", "2", "2"]:
            return False
        _, u, e = previous
        _, w, f = following
        return equations(rays[((prev(u) + u - e, u), (prev(w) + w - f, w))])

    for v in range(10):
        p = prev(v)
        solver.add(z3.Or(*(z3.And(choice[p] == i, choice[v] == j, compatible(x, y, v))
                          for i, (_, x) in enumerate(options[p])
                          for j, (y, _) in enumerate(options[v]))))
    return counts


def check_isolated_fixture(build, reduced, timeout):
    """Check all activated rows at the previously certified algebraic metric."""
    from sage.all import AA, PolynomialRing, QQ, matrix

    p = "01"
    aliases = ((1, 7), (4, 9))
    ring = PolynomialRing(QQ, "t")
    t = ring.gen()
    low, high = QQ(797)/1000, QQ(798)/1000
    (root,) = (x for x in (7*t**6-35*t**4+21*t**2-1).roots(AA, multiplicities=False)
               if low < x < high)
    c, s = (1-root*root)/(1+root*root), 2*root/(1+root*root)
    a, d = 1-2*c*c, 2*c*s
    rows = []
    for terms in ({1:1, 7:-1}, {4:1, 9:-1}, {3:1, 6:-1}, {0:1, 3:-1, 5:1},
                  {1:2, 3:-1}, {0:2, 2:-1, 8:-1}):
        rows.append([terms.get(i, 0) for i in range(10)])
    rows.extend([[1,a,-d,-s,0,*([0]*5)], [0,d,a,-c,-1,*([0]*5)],
                 [*([0]*5),1,a,-c,-s,0], [*([0]*5),0,d,s,-c,-1]])
    (lengths,) = matrix(AA, rows).right_kernel_matrix().rows()
    lengths /= lengths[0]
    assert all(x > 0 for x in lengths)
    fixtures = [
        ("isolated 01", p, aliases, lengths),
        ("crossed annulus 00", "00", ((0, 7), (2, 5)),
         tuple(QQ(x)/64 for x in (152,92,156,35,111,156,64,152,35,83))),
    ]
    for name, profile, alias_set, metric in fixtures:
        solver, symbols = build(profile, alias_set, mixed_required=True)
        solver.set(timeout=timeout)
        for constraint in solver.assertions():
            if z3.is_implies(constraint):
                used, relation = constraint.children()
                row = reduced.equation_row(relation, symbols)
                if sum(QQ(y)*x for y, x in zip(row, metric)):
                    solver.add(z3.Not(used))
        result = solver.check()
        print(name, "periodic fixture", result, flush=True)
        assert result == z3.sat


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=int, default=3000)
    parser.add_argument("--iterations", type=int, default=25)
    parser.add_argument("--profile", choices=["00", "01", "11"])
    parser.add_argument("--isolated", action="store_true")
    parser.add_argument("--fixture", action="store_true")
    args = parser.parse_args()
    spec = spec_from_file_location("reduced", BASE / "searches/three-angle-right-reduced-closure.py")
    reduced = module_from_spec(spec)
    spec.loader.exec_module(reduced)
    base_build = reduced.continuous.flow.build

    def build(profile, aliases, **kwargs):
        solver, lengths = base_build(profile, aliases, **kwargs)
        print(profile, aliases, add_crowns(solver, lengths, profile, aliases), flush=True)
        return solver, lengths

    reduced.continuous.flow.build = build
    if args.fixture:
        check_isolated_fixture(build, reduced, args.timeout)
        return
    cases = []
    for record in (BASE / "certificates/three-angle-right-reduced-sweep.txt").read_text().splitlines():
        p, rest = record.split(" ", 1)
        a, status, _ = rest.rsplit(" ", 2)
        if status == "sat":
            cases.append((p, literal_eval(a)))
    cases.append(("01", ((1, 7), (4, 9))))
    if args.isolated:
        cases = cases[-1:]
    for p, a in cases:
        if args.profile is None or p == args.profile:
            print(*reduced.solve(p, a, args.timeout, args.iterations), flush=True)


if __name__ == "__main__":
    main()
