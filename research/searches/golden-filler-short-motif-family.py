"""Exact straight-line contact metric space of a six-face torus."""

from pathlib import Path
from runpy import run_path
from sage.all import PolynomialRing, matrix, vector

review = run_path(str(Path(__file__).parent.parent / "reviews/golden-filler-corona-extension.py"))
K, det, edges = (review[name] for name in ("K", "det", "edges"))


def family():
    faces, kinds, (u,v), registrations, directions, contacts = review["check"]()
    names = [f"p{i}" for i in range(5)] + [f"q{i}" for i in range(7)]
    names += [f"{axis}{i}" for i in range(8) for axis in ("x", "y")]
    ring = PolynomialRing(K, names)
    data = ring.gens()
    moves = [vector(ring, data[i:i+2]) for i in range(12,28,2)]
    base_u, base_v = moves[-2:]
    equations = list(moves[0])
    symbolic = []
    for i, (face, kind, (slots, lengths)) in enumerate(zip(faces,kinds,registrations)):
        start = moves[i]
        points = []
        for (a,b), slot, length in zip(edges(face), slots, lengths):
            heading = (b-a)/length
            assert heading in directions
            points.append(start)
            start += vector(ring, heading)*data[slot + 5*kind]
        equations.extend(start-moves[i])
        symbolic.append(points)
    subdivisions = {}
    for j, face in enumerate(faces):
        for b, (x, y) in enumerate(edges(face)):
            subdivisions[j,b] = {
                K(0): symbolic[j][b],
                K(1): symbolic[j][(b+1)%len(face)],
            }
    incidences = 0
    for i,j,m,n in contacts:
        exact_shift = m*u+n*v
        shift = m*base_u+n*base_v
        exact_edges = edges(faces[j])
        for a, point in enumerate(faces[i]):
            for b, (x,y) in enumerate(exact_edges):
                x,y = x+exact_shift,y+exact_shift
                direction = y-x
                if det(direction,point-x) != 0 or (point-x).dot_product(point-y) > 0:
                    continue
                incidences += 1
                coordinate = (point-x).dot_product(direction)/direction.dot_product(direction)
                subdivisions[j,b].setdefault(coordinate, symbolic[i][a]-shift)
                offset = symbolic[i][a]-symbolic[j][b]-shift
                if point == x:
                    equations.extend(offset)
                elif point == y:
                    equations.extend(offset-(symbolic[j][(b+1)%len(faces[j])]-symbolic[j][b]))
                else:
                    equations.append(det(direction,offset))
    constraints = matrix(K, [[f.monomial_coefficient(x) for x in data] for f in equations])
    kernel = constraints.right_kernel().basis_matrix()
    metric = kernel[:, :12].row_space()
    r = K.gen()
    phi = (1+r)/2
    expected = matrix(K, [
        [1,1,0,phi,0, -phi,phi,1,-r,1,1,0],
        [0,0,1,1-phi,1, 1+phi,1-phi,0,r,0,0,1],
    ])
    assert kernel.nrows() == 2 and metric.basis_matrix() == expected
    assert incidences == 132
    print(incidences, "vertex-to-side incidences;", kernel.nrows(), "pose dimensions")
    print("metric dimension", metric.dimension())
    print(metric.basis_matrix())
    chart = kernel[:, [0,2]].inverse() * kernel
    assert chart[:, :12] == metric.basis_matrix()
    ray_left, ray_right = chart[0]+chart[1], chart[0]+phi**2*chart[1]
    subsegment_count = 0
    for (j,b), partition in subdivisions.items():
        direction = faces[j][(b+1)%len(faces[j])]-faces[j][b]
        ordered = [point for _,point in sorted(partition.items())]
        for x,y in zip(ordered, ordered[1:]):
            form = vector(ring, direction).dot_product(y-x)
            row = vector(K, [form.monomial_coefficient(x) for x in data])
            ends = [row.dot_product(ray) for ray in (ray_left, ray_right)]
            assert min(ends) >= 0 and max(ends) > 0
            subsegment_count += 1
    assert subsegment_count == 36
    print(subsegment_count, "oriented subsegments retain strict order in the full positive cone")
    return constraints, metric


if __name__ == "__main__":
    family()
