"""One-parameter exact closure decisions for the three timeout signatures."""

import argparse
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path

from sage.all import AA, QQ, PolynomialRing, matrix, vector
import z3

BASE = Path(__file__).resolve().parents[1]
spec = spec_from_file_location("reduced", BASE / "searches/three-angle-right-reduced-closure.py")
reduced = module_from_spec(spec)
spec.loader.exec_module(reduced)
R = PolynomialRing(QQ, "t")
K = R.fraction_field()
t = K.gen()
c = (1-t*t)/(1+t*t)
s = 2*t/(1+t*t)
a, d = 1-2*c*c, 2*c*s
LO, HI = AA(2).sqrt()-1, AA(1)
EXCLUDED = 1/AA(3).sqrt()
CASES = [("00", 14), ("00", 37), ("01", 38)]


def closure(profile):
    rows = []
    for i, word in enumerate(profile):
        u, v = ((1, a, -d, -s, 0), (0, d, a, -c, -1)) if word == "0" else (
            (1, a, -c, -s, 0), (0, d, s, -c, -1))
        rows.extend([[0]*(5*i) + list(row) + [0]*(5*(1-i)) for row in (u, v)])
    return rows


def strict_feasible(rows):
    """Fourier–Motzkin for forms that must all be strictly positive."""
    rows = [tuple(row) for row in rows]
    while rows and rows[0]:
        if any(not any(row) for row in rows):
            return False
        plus = [row for row in rows if row[-1] > 0]
        minus = [row for row in rows if row[-1] < 0]
        rows = [row[:-1] for row in rows if row[-1] == 0] + [
            tuple(p[-1]*y - m[-1]*x for x, y in zip(p[:-1], m[:-1]))
            for p in plus for m in minus]
    return not rows


def rational_between(lo, hi):
    denominator = 1
    while True:
        value = QQ((lo*denominator).floor()+1)/denominator
        if value < hi:
            return value
        denominator *= 2


def point(profile, equations, unequal, value):
    exact = [[K(x)(value) for x in row] for row in closure(profile)]
    kernel = matrix(AA, [*[list(map(QQ, row)) for row in equations], *exact]).right_kernel_matrix().transpose()
    if any(not any(vector(AA, list(map(QQ, diff)))*kernel) for diff in unequal):
        return False
    return strict_feasible(kernel.rows())


def decide(profile, equations, unequal):
    symbolic = matrix(K, [*equations, *closure(profile)])
    kernel = symbolic.right_kernel_matrix().transpose()
    if kernel.ncols() > 2:
        print("unhandled generic dimension", kernel.ncols(), flush=True)
        return z3.unknown
    if kernel.ncols() == 0:
        forms = []
    else:
        forms = list(kernel.rows())
        forms.extend(vector(K, diff)*kernel for diff in unequal)
    rank = symbolic.rank()
    cols = symbolic.pivots()
    rows = symbolic.transpose().pivots()
    minor = symbolic.matrix_from_rows_and_columns(rows, cols).det()
    polys = {minor.numerator().monic(), minor.denominator().monic()}
    for form in forms:
        for x in form:
            if x:
                polys.update((x.numerator().monic(), x.denominator().monic()))
    if kernel.ncols() == 2:
        for (u, v), (x, y) in combinations(forms, 2):
            determinant = u*y-v*x
            if determinant:
                polys.update((determinant.numerator().monic(), determinant.denominator().monic()))
    roots = {z for p in polys if p.degree() > 0 for z in p.roots(AA, multiplicities=False)
             if LO < z < HI}
    cuts = sorted({LO, HI, EXCLUDED, *roots})
    print("generic dimension", kernel.ncols(), "polynomials", len(polys),
          "interior breakpoints", len(cuts)-2, flush=True)
    for value in [*(rational_between(x, y) for x, y in zip(cuts, cuts[1:])),
                  *(x for x in cuts[1:-1] if x != EXCLUDED)]:
        if point(profile, equations, unequal, value):
            print("feasible t", value, "minpoly", value.minpoly(), flush=True)
            if value.minpoly().degree() > 1:
                exact = matrix(AA, [*[list(map(QQ, row)) for row in equations],
                                    *[[K(x)(value) for x in row] for row in closure(profile)]])
                basis = exact.right_kernel_matrix()
                if basis.nrows() == 1:
                    print("normalized lengths", basis[0], flush=True)
            return z3.sat
    return z3.unsat


def run(profile, index):
    def metric(profile, lengths, base, base_rows, active, timeout, inspect):
        unequal = []
        for assertion in base:
            if z3.is_distinct(assertion):
                unequal.append(reduced.equation_row(assertion, lengths))
        assert len(base_rows) == 2
        assert len(unequal) == 26
        print("active", active, flush=True)
        return decide(profile, [*base_rows, *active], unequal), ""
    reduced.reduced_metric = metric
    aliases = list(reduced.continuous.survivors(profile))[index]
    print(profile, aliases, reduced.solve(profile, aliases, 15000, 60), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=range(len(CASES)), type=int)
    args = parser.parse_args()
    run(*CASES[args.case])
