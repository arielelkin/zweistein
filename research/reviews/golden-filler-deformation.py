"""Fixed-registration linear deformation test for the golden filler cells."""
import contextlib
import io
import json
import sys
from itertools import product
import runpy
from pathlib import Path

from sage.all import AA, PolynomialRing, QuadraticField, matrix

with contextlib.redirect_stdout(io.StringIO()):
    review = runpy.run_path(str(Path(__file__).with_name("golden-filler-realization.py")))
cross = review["cross"]
F = QuadraticField(5, "s")
R = PolynomialRing(F, names=tuple(f"x{i}" for i in range(45)))
variables = R.gens()


def form(x, y):
    return matrix(R, 2, 1, [x, y])


def dot(a, b):
    return (a.transpose()*b)[0, 0]


drawings = []
for j in (2, 3):
    with contextlib.redirect_stdout(io.StringIO()):
        t, u, *vertices = review["cell"](j)
    widths = (7, 7, 5, 5, 5, 5)
    exact, symbolic, equations = [], [], []
    sin36 = vertices[2][1]
    h = vertices[1] - review["vector"](AA, [1, 0])
    cursor = 0
    original_lengths, original_starts = [], []
    native_faces = []
    for i, size in enumerate(widths):
        v = vertices[cursor:cursor+size]
        cursor += size
        original_starts += [F(v[0][0]), F(v[0][1]/sin36)]
        p = [form(*variables[27+2*i:29+2*i])]
        for k in range(size):
            delta = v[(k+1) % size] - v[k]
            direction = delta / delta.norm()
            x, y = F(direction[0]), F(direction[1]/sin36)
            if i != 1:
                original_lengths.append(F(delta.norm()))
            length = variables[k if i < 2 else 7+5*(i-2)+k]
            p.append(p[-1] + length*form(x, y))
        equations.extend((p.pop()-p[0]).list())
        native_faces.append(p[:])
        if i < 2:
            p.insert(1, p[0] + form((-1)**i * variables[43+i], 0))
            v.insert(1, h if i == 0 else 0*h)
        symbolic.extend(review["edges"](p))
        exact.extend(review["edges"](v))
    tb, ub = form(*variables[39:41]), form(*variables[41:43])
    for i, (x, y) in enumerate(exact):
        candidates = []
        for k, (a, b) in enumerate(exact):
            if y-x != a-b:
                continue
            d = x-b
            m = cross(d, u)/cross(t, u)
            n = cross(t, d)/cross(t, u)
            if m == m.floor() and n == n.floor():
                candidates.append((k, m.floor(), n.floor()))
        (k, m, n), = candidates
        px, py = symbolic[i]
        pa, pb = symbolic[k]
        equations.extend((px-pb-m*tb-n*ub).list())
        equations.extend((py-pa-m*tb-n*ub).list())
    coefficients = matrix(F, [[eq.monomial_coefficient(x) for x in variables]
                              for eq in equations])
    kernel = coefficients.right_kernel()
    basis = kernel.basis_matrix()
    slots = [tuple((start+step*k) % 5 for k in range(5))
             for start, step in product(range(5), (1, -1))]
    choices = [[[(basis.column(base+p[k])-basis.column(7+k))
                 for k in range(5)] for p in slots] for base in (12, 17, 22)]
    survivors = []
    perturbation = None
    nullities = set()
    for assignment in product(range(10), repeat=3):
        constraints = matrix(F, [row for group, pick in enumerate(assignment)
                                  for row in choices[group][pick]])
        subspace = constraints.right_kernel().basis_matrix()*basis
        nullities.add(subspace.nrows())
        if any(any(v[k] != v[7] for k in range(8, 12)) for v in subspace.rows()):
            survivors.append(assignment)
            if perturbation is None:
                perturbation = next(v for v in subspace.rows()
                                    if any(v[k] != v[7] for k in range(8, 12)))
    print(j, "free rank", coefficients.rank(), "congruent nullities", sorted(nullities),
          "nonregular registrations", len(survivors), flush=True, file=sys.stderr)
    if perturbation is None:
        continue
    base = original_lengths + original_starts + [
        F(t[0]), F(t[1]/sin36), F(u[0]), F(u[1]/sin36), F(h[0]), F(h[0])
    ]
    assert not any(coefficients*matrix(F, len(base), 1, base))
    epsilon = F(1)/1000
    values = [b + epsilon*d for b, d in zip(base, perturbation)]
    assert min(values[:27]) > 0
    assert 0 < values[43] < values[0] and 0 < values[44] < values[0]

    def evaluate(point):
        x, y = [f(*values) for f in point.list()]
        return review["vector"](AA, [AA(x), AA(y)*sin36])

    new_faces = [[evaluate(p) for p in face] for face in native_faces]
    new_t, new_u = evaluate(tb), evaluate(ub)
    assert cross(new_t, new_u) > 0
    assert sum(cross(a, b) for f in new_faces for a, b in review["edges"](f)) == 2*cross(new_t, new_u)
    all_points = [p for f in new_faces for p in f]
    first = [cross(p, new_u)/cross(new_t, new_u) for p in all_points]
    second = [cross(new_t, p)/cross(new_t, new_u) for p in all_points]
    n, m = [(max(coords)-min(coords)).floor() for coords in (first, second)]
    for i, k, a, b in product(range(6), range(6), range(-n, n+1), range(-m, m+1)):
        if i != k or a or b:
            assert not review["overlaps"](new_faces[i],
                [p+a*new_t+b*new_u for p in new_faces[k]])
    drawings.append(dict(id=f"golden-filler-deformed-{j}", kinds=[1, 1, 0, 0, 0, 0],
                         basis=[list(map(float, p)) for p in (new_t, new_u)],
                         faces=[[list(map(float, p)) for p in f] for f in new_faces],
                         exact_parameters=[str(v) for v in values],
                         registration=list(survivors[0])))

print(json.dumps(drawings, indent=2))
