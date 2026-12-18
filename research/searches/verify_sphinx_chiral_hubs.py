"""Independently reconstruct the signed cases and check all finite witnesses."""
from collections import Counter
import itertools as it
import json
from pathlib import Path

from ortools.sat.python import cp_model
from verify_sphinx_sectors import labels, normalize, triangles, rotations, near, flip


def sets_of_faces(q):
    def reverse(z):
        return flip(z[1]), flip(z[0])

    edges = Counter(min((q[i-1], q[i]), reverse((q[i-1], q[i]))) for i in range(6))
    # Uniformly try every necessary denominator from 2 through 6.  If the
    # incidence vectors differ, at least one coordinate determines a ratio.
    all_faces = {}
    for triple in it.combinations_with_replacement(edges, 3):
        counts = tuple(2*triple.count(e) for e in edges)
        faces = set()
        for blocks in set(it.permutations(triple)):
            for a, b, c in it.product(*[{u, reverse(u)} for u in blocks]):
                faces.add(min(triangles(a+b+c)))
        all_faces[counts] = faces
    pairs = set()
    for a in all_faces:
        for d in range(2, 7):
            for h in range(1, d):
                num = tuple(d*y-(d-h)*x for x, y in zip(a, edges.values()))
                if any(c % h for c in num):
                    continue
                b = tuple(c//h for c in num)
                if b in all_faces:
                    pairs.add(tuple(sorted((a, b))))
    for a, b in pairs:
        for t, s in it.product(all_faces[a], all_faces[b]):
            if t < s or (a != b and t != s):
                yield tuple(sorted((t, s)))


def spoke(q, faces):
    # Enumerate directly from all sector poses, retaining a whole
    # ordered six-sector list only if every return label agrees.
    arcs = [{(a[3], a[4]) for a in faces if a[:2] == (q[i-1], q[i])} for i in range(6)]
    return any(all(c[i-1][1] == c[i][0] for i in range(6)) for c in it.product(*arcs))


def infeasible(q, faces, r, p=None):
    # Directed-edge variables on enclosed triangles only.  Do not pin
    # the center or rely on the solver used by the search.
    P = {(0, 0)}
    for _ in range(r):
        P |= {near(v, i) for v in P for i in range(6)}
    M = cp_model.CpModel()
    rows = {p: [M.new_int_var(-13, 13, "") for _ in range(6)] for p in sorted(P)}
    for u, t in rows.items():
        H = set(rotations(q))
        if p is not None:
            H.update(rotations(p))
        M.add_allowed_assignments(t, sorted(H))
        for i in (0, 3):
            v, w = near(u, i), near(u, i+1)
            if v in P and w in P:
                fv = [t[i], t[i+1], rows[v][(i+2) % 6], rows[v][(i+3) % 6],
                      rows[w][(i+4) % 6], rows[w][(i+5) % 6]]
                M.add_allowed_assignments(fv, sorted(faces))
    S = cp_model.CpSolver()
    S.parameters.num_search_workers = 1
    S.parameters.random_seed = 0
    return S.solve(M) == cp_model.INFEASIBLE


def check_array(q, faces, result, p=None):
    w, h, k, array = result
    assert 0 < w and 0 < h and w*h == len(array) <= (8 if p is None else 12) and 0 <= k < w
    H = set(rotations(q))
    if p is not None:
        H.update(rotations(p))
    assert all(tuple(x) in H for x in array)

    def label(v, i):
        b, y = divmod(v[1], h)
        return array[w*y + (v[0]-k*b) % w][i % 6]
    for v in it.product(range(w), range(h)):
        for i in range(6):
            a, b = near(v, i), near(v, i+1)
            assert (label(v, i), label(v, i+1), label(a, i+2), label(a, i+3),
                    label(b, i+4), label(b, i+5)) in faces


def main():
    data = json.loads(Path("research/certificates/sphinx-chiral-hubs.json").read_text())
    answers = {(tuple(q), *sorted((tuple(t), tuple(s)))): r for q, t, s, r in data}
    assert len(answers) == len(data)
    Q = {min(map(normalize, rotations(t))) for t in labels() if any(a % 2 for a in t)}
    counts = Counter(hubs=len(Q))
    for q in sorted(Q):
        for t, s in sets_of_faces(q):
            F = set(triangles(t)) | set(triangles(s))
            if not spoke(q, F):
                counts["no_spoke"] += 1
                continue
            r = answers.pop((q, t, s))
            if isinstance(r, int):
                assert r in (1, 2) and infeasible(q, F, r)
                counts[f"radius_{r}"] += 1
            else:
                check_array(q, F, r)
                counts[f"index_{len(r[-1])}"] += 1
    assert not answers
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
