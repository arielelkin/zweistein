"""Lazy exact packing of the banks around each central pentagon."""
from ast import literal_eval
from collections import defaultdict
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from pathlib import Path
import argparse

import z3

BASE = Path(__file__).resolve().parents[1]


def load(name):
    spec = spec_from_file_location(name, BASE / "searches" / (name + ".py"))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def nxt(i):
    return i - i % 5 + (i + 1) % 5


def prev(i):
    return i - i % 5 + (i - 1) % 5


def far(edge, vertex):
    return edge + nxt(edge) - vertex


def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def sub(p, q):
    return p[0] - q[0], p[1] - q[1]


def scale(x, p):
    return x * p[0], x * p[1]


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]


def perp(p):
    return -p[1], p[0]


def simplify(p):
    return tuple(z3.simplify(x, som=True) if z3.is_expr(x) else x for x in p)


class Packing:
    def __init__(self, solver, lengths, profile, aliases, c, s, fixed=False):
        self.solver = solver
        self.fixed = fixed
        self.profile, self.c, self.s = profile, c, s
        self.pose_arguments = {}
        self.lengths = lengths
        self.angles = "".join(("01022", "01202")[int(word)] for word in profile)
        self.right = {e: v for e in range(10) for v in (e, nxt(e))
                      if self.angles[v] == "0"}
        self.aliases = set(aliases)
        a, d = 1 - 2*c*c, 2*c*s
        self.directions = tuple(
            vector for word in profile for vector in
            ((1, 0), (a, d), (-d, a) if word == "0" else (-c, s), (-s, -c), (0, -1))
        )
        self.vertices = []
        for e, direction in enumerate(self.directions):
            self.vertices.append((0, 0) if e % 5 == 0 else
                                 simplify(add(self.vertices[-1],
                                              scale(lengths[e-1], self.directions[e-1]))))
        self.choices = defaultdict(list)

    def equal(self, i, j):
        return i == j or tuple(sorted((i, j))) in self.aliases

    def mate(self, edge):
        v = self.right[edge]
        return prev(v) + v - edge

    def alpha_pair(self, v, w):
        return self.angles[v] == self.angles[w] == "1"

    @cache
    def pose(self, atom, half, root, offset):
        edge, v = atom
        ray = self.directions[root]
        start = self.vertices[root]
        for i, sign in offset:
            start = add(start, scale(sign*self.lengths[i], ray))
        direction_sign = 1 if edge == v else -1
        walk = scale(direction_sign, self.directions[edge])
        normal = scale(half*direction_sign, perp(ray))
        origin = self.vertices[v]

        def transform(u):
            return add(scale(dot(u, walk), ray), scale(dot(u, perp(walk)), normal))

        first = edge - edge % 5
        vertices = tuple(simplify(add(start, transform(sub(p, origin))))
                         for p in self.vertices[first:first+5])
        axes = tuple(simplify(perp(transform(u))) for u in self.directions[first:first+5])
        self.pose_arguments[vertices, axes] = atom, half, root, offset
        return vertices, axes

    def option(self, root, bank, opposite, index, conditions, labels):
        before = tuple((edge, -1) for edge, _ in bank[:index])
        tiles = []
        for half, side in ((1, bank), (-1, opposite)):
            offset = before
            for j, atom in enumerate(side):
                if half != 1 or j != index:
                    tiles.append(self.pose(atom, half, root, offset))
                offset += ((atom[0], 1),)
        use = z3.FreshBool("packing_bank")
        self.solver.add(z3.Implies(use, z3.And(*conditions)))
        self.choices[root].append((use, tuple(tiles), labels))

    def build(self):
        banks = [((e, v),) for e in range(10) if e not in self.right for v in (e, nxt(e))]
        for i, j in product(self.right, repeat=2):
            k, l = self.mate(i), self.mate(j)
            if self.equal(k, l) and not self.alpha_pair(far(k, self.right[i]), far(l, self.right[j])):
                banks.append(((i, far(i, self.right[i])), (j, self.right[j])))
        for a, b in product(banks, repeat=2):
            start, end = b[0][1], far(*b[-1])
            if self.alpha_pair(a[0][1], start) or self.alpha_pair(far(*a[-1]), end):
                continue
            if len(a) == len(b) == 2 and self.equal(a[0][0], b[0][0]):
                continue
            conditions = [sum(self.lengths[e] for e, _ in a) ==
                          sum(self.lengths[e] for e, _ in b)]
            if len(a) == len(b) == 2:
                conditions.append(self.lengths[a[0][0]] != self.lengths[b[0][0]])
            for j, (e, v) in enumerate(a):
                if e == v:
                    left = ("full", start) if j == 0 else ("join", self.right[a[0][0]])
                    right = ("full", end) if j == len(a)-1 else ("join", self.right[a[-1][0]])
                    self.option(e, a, b, j, conditions, (left, right))
        for i, j in product(self.right, repeat=2):
            if not self.equal(i, j):
                continue
            v, w = self.right[i], self.right[j]
            if self.alpha_pair(far(i, v), far(j, w)):
                continue
            labels = ("across", w), ("full", far(j, w))
            if i != v:
                labels = labels[::-1]
            self.option(i, ((i, i),), ((j, w if i == v else far(j, w)),), 0,
                        [self.lengths[i] == self.lengths[j]], labels)
        for e in range(10):
            choices = [use for use, _, _ in self.choices[e]]
            self.solver.add(z3.Or(*choices))
            selector = z3.FreshReal("bank_index")
            self.solver.add(*(z3.Implies(use, selector == i) for i, use in enumerate(choices)))
            incoming, outgoing = defaultdict(list), defaultdict(list)
            for use, _, labels in self.choices[prev(e)]:
                incoming[labels[1]].append(use)
            for use, _, labels in self.choices[e]:
                outgoing[labels[0]].append(use)
            for x, y in product(incoming, outgoing):
                if self.angles[e] == "0":
                    ok = {x[0], y[0]} == {"join", "across"} and x[1] == y[1]
                else:
                    ok = sorted((self.angles[e], self.angles[x[1]], self.angles[y[1]])) == ["1", "2", "2"]
                if not ok:
                    self.solver.add(z3.Not(z3.And(z3.Or(*incoming[x]), z3.Or(*outgoing[y]))))

    @cache
    def compatible(self, p, q):
        a, a_axes = p
        b, b_axes = q
        if a == b:
            return z3.BoolVal(True)
        if self.fixed:
            same_geometry = set(a) == set(b)
            for axis in (*a_axes, *b_axes):
                first = [dot(axis, u) for u in a]
                second = [dot(axis, u) for u in b]
                if max(first) <= min(second) or max(second) <= min(first):
                    return z3.BoolVal(True)
            return z3.BoolVal(same_geometry)
        same = []
        for sign, start in product((-1, 1), range(5)):
            same.append(z3.And(*(x == y for i in range(5)
                                 for x, y in zip(a[i], b[(start+sign*i) % 5]))))
        separated = []
        for axis in (*a_axes, *b_axes):
            distances = [dot(axis, sub(u, v)) for u, v in product(a, b)]
            separated.extend((z3.And(*(d <= 0 for d in distances)),
                              z3.And(*(d >= 0 for d in distances))))
        return z3.simplify(z3.Or(*same, *separated), som=True)

    def specialize(self, model):
        from sage.all import AA, QQ, PolynomialRing
        ring = PolynomialRing(QQ, "x")

        def convert(symbol):
            value = model.eval(symbol, model_completion=True)
            if z3.is_rational_value(value):
                return QQ(str(value))
            poly = ring([QQ(str(coefficient)) for coefficient in value.poly()])
            return sorted(poly.roots(AA, multiplicities=False))[value.index()-1]

        return Packing(self.solver, [convert(x) for x in self.lengths],
                       self.profile, self.aliases, convert(self.c), convert(self.s),
                       fixed=True)

    def check(self, iterations):
        for iteration in range(iterations+1):
            result = self.solver.check()
            if result != z3.sat:
                return str(result), iteration, self.solver.reason_unknown() if result == z3.unknown else ""
            model = self.solver.model()
            concrete = self if self.fixed else self.specialize(model)

            @cache
            def fits(p, q):
                left = concrete.pose(*self.pose_arguments[p])
                right = concrete.pose(*self.pose_arguments[q])
                return z3.is_true(concrete.compatible(left, right))

            conflicts = {}
            for start in (0, 5):
                selected = [(use, tiles) for e in range(start, start+5)
                            for use, tiles, _ in self.choices[e] if z3.is_true(model.eval(use))]
                for (u, a), (v, b) in combinations(selected, 2):
                    for p, q in product(a, b):
                        if not fits(p, q):
                            conflicts.setdefault((u, v), []).append(self.compatible(p, q))
                for use, tiles in selected:
                    for p, q in combinations(tiles, 2):
                        if not fits(p, q):
                            conflicts.setdefault((use,), []).append(self.compatible(p, q))
            if not conflicts:
                return "sat", iteration, ""
            if iteration == iterations:
                return "iteration limit", iteration, ""
            self.solver.add(*(z3.Implies(z3.And(*uses), z3.And(*predicates))
                              for uses, predicates in conflicts.items()))


def run(profile, aliases, timeout, iterations, fixed=None, angle=None, flow=False, baseline=False):
    continuous = load("three-angle-right-continuous-flow")
    solver = z3.SolverFor("QF_NRA")
    solver.set(timeout=timeout)
    lengths = z3.Reals(" ".join(f"length{i}" for i in range(10)))
    c,s = z3.Reals("cos_b sin_b")
    weighted = []
    if flow:
        flow_solver, lengths = continuous.flow.build(profile, aliases, mixed_required=True)
        weighted = list(flow_solver.assertions())
    closure = continuous.closure_constraints(profile, lengths)
    if fixed is not None:
        c, s, metric = fixed
        symbols = lengths
        lengths = [x/metric[0] for x in metric]
        a, d = 1-2*c*c, 2*c*s
        assert c*c+s*s == 1
        for species, word in enumerate(profile):
            u,v,w,x,y = lengths[5*species:5*species+5]
            assert u+a*v-(d if word == "0" else c)*w-s*x == 0
            assert d*v+(a if word == "0" else s)*w-c*x-y == 0
    else:
        if angle is not None:
            c_fixed, s_fixed = map(z3.RealVal, angle)
            closure = [z3.simplify(z3.substitute(row, (c,c_fixed), (s,s_fixed))) for row in closure]
            c,s = c_fixed,s_fixed
        solver.add(*closure)
    if fixed is not None and flow:
        # Flow coefficients only compare sums of lengths. Replace each
        # exact length equality by its truth value, leaving the rate
        # variables untouched.
        from sage.all import QQ
        reduced = load("three-angle-right-reduced-closure")
        for constraint in weighted:
            if z3.is_implies(constraint):
                used, relation = constraint.children()
                row = reduced.equation_row(relation, symbols)
                if sum(length*QQ(str(coef)) for length, coef in zip(lengths, row)) != 0:
                    solver.add(z3.Not(used))
            elif all(variable in symbols for variable in z3.z3util.get_vars(constraint)):
                continue
            else:
                solver.add(constraint)
    else:
        solver.add(*weighted)
    solver.add(s > c, c != z3.RealVal("1/2") if fixed is None else 2*c != 1)
    solver.add(*(v > 0 for v in lengths))
    packing = Packing(solver, lengths, profile, aliases, c, s, fixed is not None)
    for i, j in combinations(packing.right, 2):
        solver.add(lengths[i] == lengths[j] if packing.equal(i,j) else lengths[i] != lengths[j])
    solver.add(lengths[0] == 1)
    packing.build()
    if baseline:
        result = solver.check()
        return str(result), 0, solver.reason_unknown() if result == z3.unknown else ""
    return packing.check(iterations)


def fixtures(timeout, iterations, flow):
    from sage.all import AA, QQ, PolynomialRing
    ring = PolynomialRing(QQ, "t")
    t = ring.gen()
    (root,) = (x for x in (7*t**6-35*t**4+21*t**2-1).roots(AA, multiplicities=False)
               if QQ(797)/1000 < x < QQ(798)/1000)
    from sage.all import matrix
    c,s = (1-root*root)/(1+root*root), 2*root/(1+root*root)
    a,d = 1-2*c*c, 2*c*s
    rows = []
    terms = ({1:1, 7:-1}, {4:1, 9:-1}, {3:1, 6:-1}, {0:1, 3:-1, 5:1},
             {1:2, 3:-1}, {0:2, 2:-1, 8:-1})
    for row in terms:
        rows.append([row.get(i,0) for i in range(10)])
    rows.extend([[1,a,-d,-s,0,*([0]*5)], [0,d,a,-c,-1,*([0]*5)],
                 [*([0]*5),1,a,-c,-s,0], [*([0]*5),0,d,s,-c,-1]])
    (metric,) = matrix(AA, rows).right_kernel_matrix().rows()
    metrics = [
        ("00", ((0,7),(2,5)), (QQ(3)/5, QQ(4)/5,
                               tuple(map(QQ, (152,92,156,35,111,156,64,152,35,83))))),
        ("01", ((1,7),(4,9)), (c,s,metric)),
    ]
    for profile, aliases, fixed in metrics:
        result = run(profile, aliases, timeout, iterations, fixed, flow=flow)
        print("control", profile, aliases, *result, flush=True)
        assert result[0] == "sat"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", action="store_true")
    parser.add_argument("--survivors", action="store_true")
    parser.add_argument("--flow", action="store_true")
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("--timeout", type=int, default=10000)
    parser.add_argument("--iterations", type=int, default=20)
    parser.add_argument("--profile", choices=["00", "01", "11"])
    parser.add_argument("--aliases", type=literal_eval)
    parser.add_argument("--angle", nargs=2, metavar=("COS", "SIN"))
    args = parser.parse_args()
    if args.fixture:
        fixtures(args.timeout, args.iterations, args.flow)
    elif args.survivors:
        for profile in ("00", "01", "11"):
            if args.profile is not None and args.profile != profile:
                continue
            certificate = BASE / "certificates" / f"three-angle-right-crown-gate-{profile}.txt"
            for line in certificate.read_text().splitlines():
                if not line.startswith(profile + " ("):
                    continue
                aliases = literal_eval(line[3:line.rindex(" [")])
                print(profile, aliases,
                      *run(profile, aliases, args.timeout, args.iterations, angle=args.angle, flow=args.flow, baseline=args.baseline), flush=True)
    else:
        assert args.profile is not None and args.aliases is not None
        print(args.profile, args.aliases,
              *run(args.profile, args.aliases, args.timeout, args.iterations, angle=args.angle, flow=args.flow, baseline=args.baseline), flush=True)


if __name__ == "__main__":
    main()
