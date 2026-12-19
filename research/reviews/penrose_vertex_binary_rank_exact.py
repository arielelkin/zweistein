"""Exact Python-integer rank-three replay using the reviewed local inventories."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "searches"))
import penrose_vertex_binary_rank as rank
from penrose_vertex_lines import thin, rel, isolated, trips, propagate


def ring(w, v, points):
    if not points:
        return []
    columns = list(zip(*points))
    totals = [2*h for h in columns[10]]

    @cache
    def mask(s):
        a, b, c = (columns[i] for i in s[:3])
        if len(s) == 3:
            data = bytes(x+y+z == h for x, y, z, h in zip(a, b, c, totals))
        else:
            data = bytes(x+y+z+t == h for x, y, z, t, h in zip(a, b, c, columns[s[-1]], totals))
        return int.from_bytes(data, "little")

    def support(*corners):
        return mask(tuple(sorted(corners)))

    # Record the outer endpoint corner and free side at both seams.
    # A gained face has an extra central edge between its two seams.
    def face(k, d, gain):
        def label(j):
            return w[(k + d*j - (d < 0)) % 5]
        before = (label(-1), (k-d)%5, label(-2))
        after = (label(gain), (k+d*(gain+1))%5, label(gain+1))
        return before, after, k, (k+d*gain)%5, label(0)

    @cache
    def seam(a, b):
        if a[0] != b[0]:
            return 0
        out = 0
        for i in range(5):
            if sorted([a[2], b[2]]) == sorted([v[i-1], v[i]]):
                out |= support(a[1], b[1], i+5)
        return out

    plain, gained = [[face(i, d, g) for i in range(5) for d in (-1, 1)] for g in (0, 1)]
    # For each ordered chord compute its two sides independently.
    result = 0
    for a, b in product(gained, repeat=2):
        if a[4] != b[4]:
            continue
        left = 0
        for c in plain:
            m = seam(a[1], c[0]) & seam(c[1], b[0])
            if m:
                left |= m & support(a[3], c[2], b[2])
        if not left:
            continue
        for c, d in product(plain, repeat=2):
            m = left & seam(b[1], c[0]) & seam(c[1], d[0]) & seam(d[1], a[0])
            if m:
                result |= m & support(a[2], b[3], c[2], d[2])
    return [z for z, keep in zip(points, result.to_bytes(len(points), "little")) if keep]


def project(rows):
    assert max(abs(x) for r in rows for x in r)*8 < 10000
    return tuple(sum(x * 10000**j for j, x in enumerate(column)) for column in zip(*rows))


def cases(w, v):
    mixed = [trips(w, v, s) for s in [(0,0,1), (0,1,1)]]
    rows = defaultdict(list)
    for corona in set(isolated(w, v)):
        flat = sum(corona, ())
        rows[tuple(flat.count(i) for i in range(5))].append(corona)
    for basis in rank.spaces(w):
        if len(basis) == 3:
            assert max(abs(x) for r in basis for x in r) <= 125
            t = project(basis)
            for multiplicities, coronas in rows.items():
                if sum(x*y for x, y in zip(multiplicities, t)) != 7*t[-1]:
                    continue
                for c in coronas:
                    z = thin(t, c)
                    if not rank.invalid((z[5:],), v):
                        yield z
            continue
        assert len(basis) == 4
        events = mixed[1] + trips(w, v, (1,1,1)) + trips(w, v, (1,1,1,1))
        for coronas in rows.values():
            for c in coronas:
                A = [thin(r, c) for r in basis]
                f = tuple(sum(r[5:10])-3*r[-1] for r in A)
                if any(f):
                    cuts = {f}
                else:
                    assert not ring(w, v, [project(A)])
                    cuts = {tuple(rel(r,s) for r in A) for s in events}
                for cut in cuts:
                    if not any(cut[:-1]):
                        continue
                    p = next(i for i, x in enumerate(cut) if x)
                    Y = [tuple(cut[p]*x-cut[i]*y for x,y in zip(r,A[p]))
                         for i,r in enumerate(A) if i != p]
                    if not rank.invalid(Y, w) and not rank.invalid([r[5:] for r in Y], v):
                        yield project(Y)


def main():
    for w, choices in rank.pairs.items():
        count = 0
        for v in choices:
            mixed = [trips(w, v, s) for s in [(0,0,1), (0,1,1)]]
            points = sorted(z for z in set(cases(w,v))
                            if all(any(not rel(z,s) for s in group) for group in mixed))
            kept = ring(w, v, points)
            print(w, v, len(points), len(kept), flush=True)
            count += len(kept)
            failures = Counter(propagate(w,v,z[:5],z[5:10],z[-1]) for z in kept)
            print(failures, flush=True)
            assert not failures[0]
        assert count == {"00001":360, "00011":284, "00101":36}[w]


if __name__ == "__main__":
    main()
