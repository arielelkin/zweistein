"""Exact symbolic enumeration for two opposite-cut hexagons."""
from collections import Counter
from itertools import product


def canon(word):
    labels = {}
    return tuple(labels.setdefault(x, len(labels)) for x in word)


def partitions(word=(0,), size=8):
    if len(word) == size:
        yield word
        return
    for label in range(max(word) + 2):
        yield from partitions(word + (label,), size)


def kill(x, z):
    # Bits 0 and 1 encode half-turn and diagonal reflection, respectively.
    y = tuple(x[i ^ 2] for i in range(8))
    tri = {(a, b, c)
           for a, b, c in product(range(8), repeat=3)
           if x[a ^ 1] == x[b] and y[b ^ 1] == y[c] and z[a ^ 1] == z[c]}
    while tri:
        ab = {(b ^ 1, a ^ 1) for a, b, c in tri}
        bc = {(c ^ 1, b ^ 1) for a, b, c in tri}
        ac = {(c ^ 1, a ^ 1) for a, b, c in tri}
        kept = {(a, b, c) for a, b, c in tri
                if (a, b) in ab and (b, c) in bc and (a, c) in ac}
        if kept == tri:
            break
        tri = kept
    return tri


def find_period(tri, max_area=8):
    states = sorted({a for face in tri for a in face})
    for area in range(1, max_area + 1):
        for m in range(1, area + 1):
            if area % m:
                continue
            n = area // m
            for r in range(m):
                def index(i, j):
                    return (i+r*(j//n)) % m + m*(j % n)

                checks = []
                for i, j in product(range(m), range(n)):
                    a, b, c = index(i, j), index(i+1, j), index(i+1, j+1)
                    d = index(i, j+1)
                    checks.append(((a, b, c), 0))
                    checks.append(((c, d, a), 1))
                pending = [[] for _ in range(area)]
                for (a, b, c), flip in checks:
                    pending[max(a, b, c)].append((a, b, c, flip))
                face = []

                def visit(i):
                    if i == area:
                        return tuple(face)
                    for s in states:
                        face.append(s)
                        if all((face[a] ^ flip, face[b] ^ flip, face[c] ^ flip) in tri
                               for a, b, c, flip in pending[i]):
                            found = visit(i + 1)
                            if found:
                                return found
                        face.pop()

                found = visit(0)
                if found:
                    return m, n, r, found


def run():
    pats = tuple(partitions())
    # Independent native-pose relabelings and exchange of species.
    group = [tuple((i ^ (q if i & 4 else p)) ^ swap for i in range(8))
             for p, q, swap in product(range(4), range(4), (0, 4))]
    axial = [x for x in pats if x == min(canon(x[i] for i in g) for g in group)]
    cuts = [z for z in pats if z == canon(z[i ^ 2] for i in range(8))]
    assert (len(pats), len(axial), len(cuts)) == (4140, 268, 164)
    print(len(axial), len(cuts), flush=True)
    stats = Counter()
    for x in axial:
        stabilizer = [g for g in group if x == canon(x[i] for i in g)]
        for z in cuts:
            if z != min(canon(z[i] for i in g) for g in stabilizer):
                continue
            tri = kill(x, z)
            if not tri:
                stats[0] += 1
                continue
            witness = find_period(tri)
            if witness is None:
                print("unresolved", x, z, sorted(tri), flush=True)
                stats[-1] += 1
            else:
                stats[witness[0]*witness[1]] += 1
    print(sorted(stats.items()))
    assert stats == {0: 6206, 1: 1324, 2: 19809, 3: 1, 4: 1243, 6: 17, 8: 24}


if __name__ == "__main__":
    run()
