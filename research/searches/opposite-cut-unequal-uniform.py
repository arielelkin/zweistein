"""Exact symbolic test for uniform rows with unequal uncut angles."""
from collections import Counter
from itertools import product


from importlib import import_module

axes = import_module("opposite-cut-axis-swap")


def kill(x, z):
    # Bits 0 and 1 encode half-turn and diagonal reflection, respectively.
    y = tuple(x[i ^ 2] for i in range(8))
    tri = {(a, b, c)
           for a, b, c in product(range(8), repeat=3)
           if a // 4 == b // 4 and x[a ^ 1] == x[b] and y[b ^ 1] == y[c] and z[a ^ 1] == z[c]}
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


def run():
    pats = tuple(axes.partitions())
    # Independent native-pose relabelings and exchange of species.
    group = [tuple((i ^ (q if i & 4 else p)) ^ swap for i in range(8))
             for p, q, swap in product(range(4), range(4), (0, 4))]
    axial = [x for x in pats if x == min(axes.canon(x[i] for i in g) for g in group)]
    cuts = pats
    assert (len(pats), len(axial), len(cuts)) == (4140, 268, 4140)
    print(len(axial), len(cuts), flush=True)
    stats = Counter()
    for x in axial:
        stabilizer = [g for g in group if x == axes.canon(x[i] for i in g)]
        for z in cuts:
            if z != min(axes.canon(z[i] for i in g) for g in stabilizer):
                continue
            tri = kill(x, z)
            if not tri:
                stats[0] += 1
                continue
            witness = axes.find_period(tri)
            if witness is None:
                print("unresolved", x, z, sorted(tri), flush=True)
                stats[-1] += 1
            else:
                stats[witness[0]*witness[1]] += 1
    print(sorted(stats.items()))
    assert stats == {0: 86367, 1: 25510, 2: 451938, 4: 5952, 6: 89, 8: 11}


if __name__ == "__main__":
    run()
