"""Exact continuous closure for the independently replayed rank-two survivors."""

from ast import literal_eval
from collections import defaultdict
import argparse
import subprocess
import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import z3

BASE = Path(__file__).resolve().parents[1]
spec = spec_from_file_location(
    "independent_flow", BASE / "reviews/three-angle-right-oriented-flow.py"
)
flow = module_from_spec(spec)
spec.loader.exec_module(flow)


def closure_constraints(profile, lengths):
    c, s = z3.Reals("cos_b sin_b")
    constraints = [c > 0, s > 0, c*c + s*s == 1]
    # Convexity, with both beta and the alpha=2b strictly between 0 and pi.
    a = 1 - 2*c*c
    d = 2*c*s
    for species, word in enumerate(profile):
        u, v, w, x, y = lengths[5*species:5*species+5]
        if word == "0":
            constraints.extend([u + a*v - d*w - s*x == 0,
                                d*v + a*w - c*x - y == 0])
        else:
            constraints.extend([u + a*v - c*w - s*x == 0,
                                d*v + s*w - c*x - y == 0])
    return constraints


def continuous(profile, aliases, timeout, iterations, cores=False, inspect=False, mixed=False):
    linear, lengths = flow.build(profile, aliases, mixed_required=mixed)
    linear.set(timeout=timeout)
    metric = z3.SolverFor("QF_NRA")
    metric.set(timeout=timeout)
    metric.add(*closure_constraints(profile, lengths))
    guards = defaultdict(list)
    block_implications = []
    for constraint in linear.assertions():
        if z3.is_implies(constraint):
            used, relation = constraint.children()
            block_implications.append((used, relation))
            relation = z3.simplify(relation, arith_lhs=True, sort_sums=True)
            if not z3.is_true(relation):
                guards[relation].append(used)
        elif all(variable in lengths for variable in
                 z3.z3util.get_vars(constraint)):
            metric.add(constraint)
    if cores:
        flags = {relation: z3.FreshBool() for relation in guards}
        metric.add(*(z3.Implies(flag, relation) for relation, flag in flags.items()))
    for index in range(iterations):
        result = linear.check()
        if result != z3.sat:
            if inspect and result == z3.unknown:
                print('linear:', linear.reason_unknown(), file=sys.stderr)
            return str(result), index
        witness = linear.model()
        if cores:
            active = [relation for relation, uses in guards.items()
                      if any(z3.is_true(witness.eval(used)) for used in uses)]
            result = metric.check(*(flags[relation] for relation in active))
            if result != z3.unsat:
                return str(result), index
            core = set(metric.unsat_core())
            # Exclude every support using the core relations, regardless
            # of which indexed blocks supply those relations.
            blocker = [z3.Or(*guards[relation]) for relation in active
                       if flags[relation] in core]
        else:
            active = [(used, relation) for used, relation in block_implications
                      if z3.is_true(witness.eval(used))]
            metric.push()
            metric.add(*(relation for _, relation in active))
            result = metric.check()
            if inspect and result == z3.sat:
                model = metric.model()
                print('metric:', [model.eval(x) for x in
                      [*lengths, *z3.Reals('cos_b sin_b')]], file=sys.stderr)
                print('positive blocks:', [relation for _, relation in active], file=sys.stderr)
            if inspect and result == z3.unknown:
                print('metric:', metric.reason_unknown(), file=sys.stderr)
            metric.pop()
            if result != z3.unsat:
                return str(result), index
            blocker = [used for used, _ in active]
        linear.add(z3.Not(z3.And(*blocker)))
    return "iteration limit", iterations


def fixed_sample(profile, aliases, timeout, sine, cosine):
    records = {}
    linear, lengths = flow.build(profile, aliases, mixed_required=True, records=records)
    linear.set(timeout=timeout)
    c, s = z3.Reals("cos_b sin_b")
    closure = [z3.simplify(z3.substitute(row, (s, sine), (c, cosine)))
               for row in closure_constraints(profile, lengths)]
    linear.add(*closure)
    result = linear.check()
    if result == z3.sat:
        model = linear.model()
        active = [relation for constraint in linear.assertions()
                  if z3.is_implies(constraint)
                  for used, relation in [constraint.children()]
                  if z3.is_true(model.eval(used))]
        print("lengths:", *(model.eval(length) for length in lengths))
        print("bank equations:", *(z3.simplify(row) for row in active), sep="\n")
        for weight, record in records.items():
            value = model.eval(weight)
            if z3.is_true(model.eval(weight > 0)):
                print(value, record)
    return str(result), 0


def survivors(profile):
    certificate = BASE / "certificates/three-angle-right-flow-review.txt"
    for line in certificate.read_text().splitlines():
        rank, word, tail = line.split(" ", 2)
        signature, status = tail.rsplit(" ", 1)
        if rank == "2" and word == profile and status == "sat":
            yield literal_eval(signature)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=["00", "01", "11"])
    parser.add_argument("--timeout", type=int, default=3000)
    parser.add_argument("--iterations", type=int, default=10)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--cores", action="store_true")
    parser.add_argument("--mixed", action="store_true")
    parser.add_argument("--fixed", nargs=2, metavar=("SIN", "COS"), type=z3.RealVal)
    parser.add_argument("--inspect", action="store_true")
    parser.add_argument("--single", type=int, help=argparse.SUPPRESS)
    args = parser.parse_args()
    signatures = list(survivors(args.profile))
    if args.single is not None:
        aliases = signatures[args.single]
        if args.fixed:
            result, steps = fixed_sample(args.profile, aliases, args.timeout, *args.fixed)
        else:
            result, steps = continuous(
                args.profile, aliases, args.timeout, args.iterations,
                args.cores, args.inspect, args.mixed
            )
        print(args.profile, aliases, result, steps, flush=True)
    else:
        script = [sys.executable, __file__, *sys.argv[1:]]
        for i in range(args.start, min(args.limit or len(signatures), len(signatures))):
            # A native solver error must not discard the remainder of the sweep.
            child = subprocess.run([*script, "--single", str(i)], check=False)
            if child.returncode:
                print(args.profile, signatures[i], "solver error", child.returncode,
                      flush=True)
