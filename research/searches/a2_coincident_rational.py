"""Fit rational angle words to one frozen coincident A2 incidence."""
import argparse
import json
from pathlib import Path

import z3

from a2_coincident import routes, board, closed
from a2_coincident_incidence import incidence_row


def layouts(degree, incidence, p, q):
    for a,b in ((p,p),(p,q),(q,q)):
        for first in (a,a[::-1]):
            for second in (b,b[::-1]):
                seq = ((first[0] + second[0],) + first[1:-1] +
                       (first[-1] + second[-1],) + second[-2:0:-1])
                for word, order in routes(degree,len(a),len(b)):
                    if incidence_row(word) != incidence:
                        continue
                    junctions = []
                    arcs = []
                    for mark,index in zip(word,order):
                        angle = seq[index]
                        if mark in ".*":
                            junctions.append(angle)
                            arcs.append([])
                        elif mark == "+":
                            arcs[-1].append(2-angle)
                        else:
                            arcs[-1].append(angle)
                    yield junctions, arcs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", action="store_true")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parents[1] / "certificates"
    data = json.loads((directory / "a2-coincident-incidence.json").read_text())
    depth = data["depth"]
    cells = board(depth)
    stars = closed(depth)
    if args.core:
        faces = (1,2,4,13,14,18)
        cells = {i:cells[i] for i in faces}
        stars = [stars[3]]
    p = tuple(z3.Real(f"p{k}") for k in range(5))
    q = tuple(z3.Real(f"q{k}") for k in range(6))
    solver = z3.SolverFor("QF_LRA")
    solver.set(rlimit=1_000_000)
    for angle in p+q:
        solver.add(angle > z3.Q(1,3), angle < 1)
    solver.add(sum(p)==3, sum(q)==4)
    junctions = {}
    arcs = {}
    for i, (valences, neighbors) in cells.items():
        degree = len(valences)
        codes, hits = data["faces"][str(i)]
        junctions[i] = [z3.Real(f"j{i}_{k}") for k in range(degree)]
        arcs[i] = [[z3.Real(f"a{i}_{k}_{r}") for r in range((0,1,1,2,2,1)[code])]
                   for k,code in enumerate(codes)]
        choices = []
        for sectors, marks in layouts(degree,tuple(codes+hits),p,q):
            equalities = [x==y for x,y in zip(junctions[i],sectors,strict=True)]
            for actual, expected in zip(arcs[i],marks,strict=True):
                equalities.extend(x==y for x,y in zip(actual,expected,strict=True))
            choices.append(z3.And(equalities))
        solver.assert_and_track(z3.Or(choices), f"face_{i}")
        for k, j in enumerate(neighbors):
            if j not in arcs:
                continue
            other = arcs[j][cells[j][1].index(i)]
            for x,y in zip(arcs[i][k],reversed(other),strict=True):
                solver.add(x+y==2 if codes[k]==5 else x==y)
    for index, star in enumerate(stars):
        solver.assert_and_track(sum(junctions[i][k] for i,k in star)==2, f"star_{index}")
    result = solver.check()
    print(result)
    if result == z3.unsat:
        print(sorted(map(str, solver.unsat_core())))
    if result == z3.sat:
        model = solver.model()
        print([str(model.eval(angle)) for angle in p+q])


if __name__ == "__main__":
    main()
