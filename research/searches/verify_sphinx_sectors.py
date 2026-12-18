"""Reconstruct every signal problem and check periodic arrays and finite contradictions."""

from collections import Counter
import itertools
import json
from pathlib import Path
from ortools.sat.python import cp_model


def flip(k):
    return k if k % 2 == 0 else -k


def normalize(row):
    seen = []
    ans = []
    for x in row:
        if abs(x) not in map(abs, seen):
            seen.append(x)
        i = list(map(abs, seen)).index(abs(x))
        ans.append((2*i+2+x % 2) * (1 if seen[i] == x else -1))
    return tuple(ans)


def labels():
    # Build ordinary partitions, then expand each block by all choices
    # of its fixed-point flag and relative signs.
    def partitions(w):
        if len(w) == 6:
            yield w
        else:
            for i in range(max(w)+2):
                yield from partitions(w+[i])

    for w in partitions([0]):
        options = []
        for i in range(max(w)+1):
            values = [(2*i+2,)*w.count(i)]
            z = 2*i+3
            values.extend((z,)+suffix for suffix in itertools.product((z, -z), repeat=w.count(i)-1))
            options.append(values)
        for choice in itertools.product(*options):
            yield tuple(choice[i][w[:p].count(i)] for p, i in enumerate(w))


def triangles(t):
    # Reindex an abstract triangle by every permutation.
    labels = {(j, (j+1) % 3): t[2*j] for j in range(3)}
    labels.update({(j, (j-1) % 3): t[2*j+1] for j in range(3)})
    for a, b, c in itertools.permutations(range(3)):
        f = (lambda x: x) if (b-a) % 3 == 1 else flip
        yield tuple(f(labels[v, w]) for v, w in [(a, b), (a, c), (b, c), (b, a), (c, a), (c, b)])


def rotations(q):
    for i in range(6):
        yield tuple(q[(i+j) % 6] for j in range(6))
        yield tuple(flip(q[(i-j) % 6]) for j in range(6))


def hubs(poses):
    # Each node contains the two directions of one edge. A valid sector
    # is an arc between nodes. Enumerate closed walks with six steps.
    arcs = {((r[0], r[3]), (r[1], r[4])) for r in poses}
    walks = {p for p in arcs}
    for _ in range(5):
        walks = {p + (b,) for p in walks for a, b in arcs if p[-1] == a}
    return sorted({min(rotations([v[0] for v in p[:-1]])) for p in walks if p[0] == p[-1]})


D = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]


def near(v, d):
    return v[0]+D[d % 6][0], v[1]+D[d % 6][1]


def verify_periodic(form, data, poses, mask, keys):
    w, h, s = form
    assert w*h == len(data) <= 18 and w > 0 and h > 0 and 0 <= s < w
    assert sum(1 << keys.index(q) for q in {min(rotations(r)) for r in data}) == mask

    def get(v):
        x, y = v
        k, j = divmod(y, h)
        return data[j*w+((x-s*k) % w)]

    for u in itertools.product(range(w), range(h)):
        for i in range(6):
            v, z = near(u, i), near(u, i+1)
            t = (get(u)[i], get(u)[(i+1) % 6], get(v)[(i+2) % 6],
                 get(v)[(i+3) % 6], get(z)[(i+4) % 6], get(z)[(i+5) % 6])
            assert t in poses


def no_extension(r, allowed, poses):
    # One variable per directed edge, including exterior contacts of all
    # triangular faces meeting the closed graph ball. No star reductions.
    S = cp_model.CpModel()
    variables = {}
    def edge(v, d):
        k = (v, d % 6)
        if k not in variables:
            variables[k] = S.new_int_var(-13, 13, "")
        return variables[k]
    pts = {(0, 0)}
    for _ in range(r):
        pts |= {near(v, d) for v in pts for d in range(6)}
    faces = set()
    for v in sorted(pts):
        S.add_allowed_assignments([edge(v, d) for d in range(6)], allowed)
        for i in range(6):
            x, y = near(v, i), near(v, i+1)
            f = tuple(sorted([v, x, y]))
            if f not in faces:
                S.add_allowed_assignments([edge(v, i), edge(v, i+1), edge(x, i+2),
                                           edge(x, i+3), edge(y, i+4), edge(y, i+5)], poses)
                faces.add(f)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = 0
    status = solver.solve(S)
    assert status in (cp_model.INFEASIBLE, cp_model.OPTIMAL, cp_model.FEASIBLE)
    return status == cp_model.INFEASIBLE



def exclude_smaller_index(poses, keys, mask):
    """Check all Hermite forms of index < 18 on directed labels."""
    allowed = sorted({q for i, k in enumerate(keys) if mask & (1 << i) for q in rotations(k)})
    tests = 0
    for w in range(1, 18):
        for h in range(1, 18//w+1):
            if w*h >= 18:
                continue
            for s in range(w):
                tests += 1
                S = cp_model.CpModel()
                domains = {(x, y): [S.new_int_var(2, 6, "") for _ in range(6)]
                           for x in range(w) for y in range(h)}

                def read(v, i):
                    x, y = v
                    k, b = divmod(y, h)
                    return domains[(x-k*s) % w, b][i % 6]

                for v, row in domains.items():
                    S.add_allowed_assignments(row, allowed)
                    for i in [0, 3]:
                        a, b = near(v, i), near(v, i+1)
                        S.add_allowed_assignments([read(v, i), read(v, i+1), read(a, i+2),
                                                   read(a, i+3), read(b, i+4), read(b, i+5)], poses)
                solver = cp_model.CpSolver()
                solver.parameters.num_search_workers = 1
                solver.parameters.random_seed = 0
                assert solver.solve(S) == cp_model.INFEASIBLE
    return tests


def main():
    report = json.loads(Path("research/certificates/sphinx-sector-subsets.json").read_text())
    cases = {tuple(c["template"]): c for c in report["cases"]}
    ts = set(labels())
    assert len(ts) == 6841
    reps = {min(normalize(u) for u in triangles(t)) for t in ts}
    assert len(reps) == 1309
    counts = Counter()
    for t in sorted(reps):
        poses = sorted(set(triangles(t)))
        keys = hubs(poses)
        if not keys:
            continue
        row = cases.pop(t)
        assert keys == list(map(tuple, row["hubs"]))
        good, bad = row["yes"], row["no"]
        limit = 1 << len(keys)
        for u, form, data in good:
            assert 0 < u < limit
            verify_periodic(form, data, poses, u, keys)
            counts["witnesses"] += 1
            if u.bit_count() == 1:
                assert len(data) <= 4
                counts[f"one_hub_index_{len(data)}"] += 1
            if t == (2, 4, 2, 6, 4, 6) and u == 1411:
                assert len(data) == 18
                counts["smaller_periods_rejected"] += exclude_smaller_index(poses, keys, u)
        for u, radius in bad:
            assert 0 < u < limit
            allowed = sorted({q for i, k in enumerate(keys) if u & (1 << i) for q in rotations(k)})
            for r in range(max(1, radius), 9):
                if no_extension(r, allowed, poses):
                    counts[f"impossible_radius_{r}"] += 1
                    break
            else:
                raise AssertionError((t, u, radius))
        for u in range(1, limit):
            positive = any(u & a == a for a, *_ in good)
            negative = any(u & b == u for b, _ in bad)
            assert positive != negative
            counts["periodic" if positive else "impossible"] += 1
            if negative and u.bit_count() == 1:
                counts["one_hub_impossible"] += 1
    assert counts["smaller_periods_rejected"] == sum(w*(17//w) for w in range(1, 18))
    assert not cases
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
