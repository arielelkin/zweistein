"""Replay the continuous flow using exact Gaussian elimination before metric checks."""

import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

import sympy as sp
import z3

BASE = Path(__file__).resolve().parents[1]
spec = spec_from_file_location(
    "continuous_flow", BASE / "searches/three-angle-right-continuous-flow.py"
)
continuous = module_from_spec(spec)
spec.loader.exec_module(continuous)


def coefficients(expression, lengths):
    entries = [0] * len(lengths)
    index = {x: i for i, x in enumerate(lengths)}
    for term in expression.children() if z3.is_add(expression) else [expression]:
        if z3.is_rational_value(term):
            assert term.as_fraction() == 0
            continue
        if z3.is_mul(term):
            scalar, variable = term.children()
            assert z3.is_rational_value(scalar)
            entries[index[variable]] += scalar.as_fraction()
        else:
            entries[index[term]] += 1
    return tuple(entries)


def equation_row(relation, lengths):
    left, right = relation.children()
    return coefficients(z3.simplify(left-right, som=True), lengths)


def reduced_metric(profile, lengths, base, base_rows, active_rows, timeout, inspect=False):
    matrix = sp.Matrix([*base_rows, *active_rows])
    reduced, pivots = matrix.rref()
    free = [i for i in range(len(lengths)) if i not in pivots]
    values = list(lengths)
    for i, pivot in enumerate(pivots):
        values[pivot] = -z3.Sum(*(z3.RealVal(str(reduced[i, j])) * lengths[j]
                                 for j in free if reduced[i, j]))
    metric = z3.SolverFor("QF_NRA")
    metric.set(timeout=timeout)
    c, s = z3.Reals("cos_b sin_b")
    # Distinct obtuse alpha and beta. Positive c,s and unit norm are
    # already imposed by closure_constraints.
    metric.add(s > c, c != z3.RealVal("1/2"))
    substitute = list(zip(lengths, values))
    metric.add(*(z3.simplify(z3.substitute(row, *substitute))
                 for row in [*base, *continuous.closure_constraints(profile, lengths)]))
    result = metric.check()
    if inspect and result == z3.sat:
        model = metric.model()
        print("active rows:", active_rows, file=sys.stderr)
        print("metric:", [model.eval(x) for x in [*values, c, s]], file=sys.stderr)
    return result, metric.reason_unknown() if result == z3.unknown else ""


def solve(profile, aliases, timeout, iterations, inspect=False):
    linear, lengths = continuous.flow.build(profile, aliases, mixed_required=True)
    linear.set(timeout=timeout)
    base = []
    bank_uses = {}
    for constraint in linear.assertions():
        if z3.is_implies(constraint):
            used, relation = constraint.children()
            row = equation_row(relation, lengths)
            if any(row):
                # Rows differing only by sign define the same equality.
                if next(x for x in row if x) < 0:
                    row = tuple(-x for x in row)
                bank_uses.setdefault(row, []).append(used)
        elif all(variable in lengths for variable in z3.z3util.get_vars(constraint)):
            base.append(constraint)
    base_rows = [equation_row(row, lengths) for row in base if z3.is_eq(row)]
    for iteration in range(iterations):
        result = linear.check()
        if result != z3.sat:
            return str(result), iteration, linear.reason_unknown() if result == z3.unknown else ""
        model = linear.model()
        active = [row for row, uses in bank_uses.items()
                  if any(z3.is_true(model.eval(used)) for used in uses)]
        result, reason = reduced_metric(profile, lengths, base, base_rows, active, timeout, inspect)
        if result != z3.unsat:
            return str(result), iteration, reason
        linear.add(z3.Not(z3.And(*(z3.Or(*bank_uses[row]) for row in active))))
    return "iteration limit", iterations, ""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=["00", "01", "11"])
    parser.add_argument("--timeout", type=int, default=3000)
    parser.add_argument("--iterations", type=int, default=10)
    parser.add_argument("--single", type=int, required=True)
    parser.add_argument("--inspect", action="store_true")
    args = parser.parse_args()
    aliases = list(continuous.survivors(args.profile))[args.single]
    print(args.profile, aliases, *solve(args.profile, aliases, args.timeout, args.iterations, args.inspect),
          flush=True)


if __name__ == "__main__":
    main()
