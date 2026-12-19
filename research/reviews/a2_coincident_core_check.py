"""Check the six-face coincidence obstruction by exact polyhedra."""
from collections import Counter
import json
from pathlib import Path
import sys

from sage.all import Polyhedron, PolynomialRing, QQ

sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "searches"))
from a2_coincident import board, closed
from a2_coincident_rational import layouts


def main():
    directory = Path(__file__).resolve().parents[1] / "certificates"
    data = json.loads((directory / "a2-coincident-incidence.json").read_text())
    cells = board(data["depth"])
    star = closed(data["depth"])[3]
    face_order = (2,1,4,14,18,13)
    ring = PolynomialRing(QQ,12,"x")
    *angles, margin = ring.gens()
    p,q = tuple(angles[:5]), tuple(angles[5:])

    def coefficients(expr):
        expr = ring(expr)
        return tuple(expr.monomial_coefficient(term) for term in (ring.one(),*ring.gens()))

    bounds = [coefficients(margin)]
    for angle in angles:
        bounds.extend((coefficients(angle-QQ(1)/3-margin), coefficients(1-angle-margin)))
    polygon_sums = [coefficients(sum(p)-3),coefficients(sum(q)-4)]
    options = {}
    codes = {}
    for i in face_order:
        codes[i], hits = data["faces"][str(i)]
        options[i] = list({
            (tuple(sectors),tuple(map(tuple,arcs)))
            for sectors,arcs in layouts(len(codes[i]),tuple(codes[i]+hits),p,q)
        })
    counts = Counter()

    def visit(selected, equations):
        if len(selected)==len(face_order):
            sectors = sum(selected[i][0][k] for i,k in star)
            equations = equations + [coefficients(sectors-2)]
        polytope = Polyhedron(ieqs=bounds,eqns=equations,base_ring=QQ,backend="ppl")
        if not any(vertex[-1] > 0 for vertex in polytope.vertices()):
            counts[len(selected),"infeasible"] += 1
            return
        assert len(selected)<len(face_order), "Compatible core angles found"
        counts[len(selected),"feasible"] += 1
        i = face_order[len(selected)]
        for sectors,arcs in options[i]:
            matches = []
            for k,j in enumerate(cells[i][1]):
                if j not in selected:
                    continue
                mate = selected[j][1][cells[j][1].index(i)]
                for x,y in zip(arcs[k],reversed(mate),strict=True):
                    matches.append(coefficients(x+y-2 if codes[i][k]==5 else x-y))
            visit(selected | {i:(sectors,arcs)}, equations + matches)

    visit({}, polygon_sums)
    print(sorted(counts.items()))


if __name__ == "__main__":
    main()
