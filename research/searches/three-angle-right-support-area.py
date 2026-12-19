"""Measure closure-space dimensions on the first feasible support per signature."""
import argparse
from itertools import combinations
from ast import literal_eval
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from sage.all import AA, matrix
import z3

BASE = Path(__file__).resolve().parents[1]
spec = spec_from_file_location("u", BASE / "reviews/three-angle-right-univariate.py")
u = module_from_spec(spec)
spec.loader.exec_module(u)
original = u.reduced.reduced_metric
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--area", action="store_true")
args = parser.parse_args()

def area(profile, lengths, base, rows, timeout):
    c,s = z3.Reals("cos_b sin_b")
    a,d = 1-2*c*c,2*c*s
    r = z3.Real("area_ratio")
    # Multiply H by d*s, which is positive in the chart.
    inv_sin = [(0,d*s),(a*s,s),(c*d,d)]
    words = ["01022","01202"]
    def entry(row1,row2):
        terms = []
        for species,p in enumerate(profile):
            word = words[int(p)]
            offset = 5*species
            for i in range(5):
                j = (i-1)%5
                cot,csc = inv_sin[int(word[i])]
                x,y = row1[offset+j],row1[offset+i]
                v,w = row2[offset+j],row2[offset+i]
                terms.append((1 if species==0 else r)*
                             ((x*w+y*v)*csc-(x*v+y*w)*cot))
        return z3.simplify(z3.Sum(*terms))
    solver = z3.SolverFor("QF_NRA")
    solver.set(timeout=timeout)
    solver.add(*base, *u.reduced.continuous.closure_constraints(profile,lengths),
               r>0,s>c,c!=z3.RealVal("1/2"))
    solver.add(*(z3.Sum(*(v*x for v,x in zip(row,lengths)))==0 for row in rows))
    diag = [entry(row,row) for row in rows]
    solver.add(*(x<=0 for x in diag))
    for i,j in combinations(range(len(rows)),2):
        mixed = entry(rows[i],rows[j])
        solver.add(diag[i]*diag[j]>=mixed*mixed)
    result = solver.check()
    reason = solver.reason_unknown() if result==z3.unknown else ""
    print("area",result,reason,flush=True)
    return result,reason

def test(profile, lengths, base, aliases, active, timeout, inspect):
    result = original(profile, lengths, base, aliases, active, timeout, inspect)
    if result[0] == z3.sat:
        rows = [*aliases, *active, *u.closure(profile)]
        m = matrix(u.K, rows)
        minor = m.matrix_from_rows_and_columns(m.transpose().pivots(), m.pivots()).det()
        rank = m.rank()
        exceptions = []
        for point in minor.numerator().roots(AA, multiplicities=False):
            if u.LO < point < u.HI and point != u.EXCLUDED:
                mr = matrix(AA, [[u.K(x)(point) for x in row] for row in rows]).rank()
                if mr < rank:
                    exceptions.append((point,mr))
        print("dimension", 10-rank, "increases", [(p,10-r) for p,r in exceptions], flush=True)
        if args.area and rank == 6 and not exceptions:
            area(profile,lengths,base,[*aliases,*active],timeout)
    return result

u.reduced.reduced_metric = test
for line in (BASE / "certificates/three-angle-right-reduced-sweep.txt").read_text().splitlines():
    profile, tail = line.split(" ",1)
    aliases, status, step = tail.rsplit(" ",2)
    if status != "sat":
        continue
    print(profile, aliases, flush=True)
    print(u.reduced.solve(profile, literal_eval(aliases), 15000, 60), flush=True)
