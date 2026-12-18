"""Two triangle registrations and one hub, with arbitrary conjugation.

Use the producer's first-use alphabet convention. See sphinx-chiral-hubs.md.
"""

import argparse
import json
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from pathlib import Path

from sphinx_sector_subsets import conjugate, orbit, rename, words, ball, torus, bits

OUT = Path("research/certificates/sphinx-chiral-hubs.json")


def wedge(row):
    return min(row, tuple(map(conjugate, row[::-1])))


def mixed(A, E, B):
    # Some 0 < p < 1 gives E = (1-p)*A + p*B.
    section = [(e-a, b-a) for a, e, b in zip(A, E, B)]
    for x, y in section:
        if y:
            return (0 < abs(x) < abs(y) and x*y > 0
                    and all(u*y == v*x for u, v in section))
    return A == E


def pairs(q):
    # Enumerate even if the stabilizer of q identifies some outcomes.
    wedges = [wedge(q[i-1:i+1] if i else (q[-1], q[0])) for i in range(6)]
    E = tuple(wedges.count(w) for w in sorted(set(wedges)))
    pool = sorted({t for a in set(wedges) for t in (a, tuple(map(conjugate, a[::-1])))})
    groups = defaultdict(list)
    for x, y, z in product(pool, repeat=3):
        t = x+y+z
        if t != min(orbit(t, 2)):
            continue
        c = list(map(wedge, (x, y, z)))
        F = tuple(2*c.count(w) for w in sorted(set(wedges)))
        groups[F].append(t)
    for a, b in combinations_with_replacement(groups, 2):
        if mixed(a, E, b):
            for t, s in product(groups[a], groups[b]):
                if t != s and (a != b or t < s):
                    yield t, s


def assignment(q, t, s, extra=None):
    H = orbit(q, 1)
    if extra is not None:
        H = sorted(set(H + orbit(extra, 1)))
    F = set(orbit(t, 2) + orbit(s, 2))
    link = {i: {(r[3], r[4]) for r in F if (r[0], r[1]) == (q[i], q[(i+1) % 6])}
            for i in range(6)}
    reach = link[0]
    for i in range(1, 6):
        reach = {(a, d) for a, b in reach for c, d in link[i] if b == c}
    if extra is None and not any(x == y for x, y in reach):
        return 0
    opts = [defaultdict(list) for _ in range(6)]
    for i in range(6):
        for j, r in enumerate(H):
            opts[i][r[i], r[(i+1) % 6]].append(j)
    tables = [[(1 << a, 1 << b, 1 << c)
               for x, u, y, v, z, w in sorted(F)
               for a, b, c in product(opts[d][x, u], opts[(d+2) % 6][y, v],
                                      opts[(d+4) % 6][z, w])]
              for d in (0, 3)]

    def solve(graph, pin):
        rows = [(i, u[d], u[d+1], tab) for i, u in enumerate(graph)
                for d, tab in zip((0, 3), tables) if u[d] >= 0 and u[d+1] >= 0]

        def search(M):
            changed = True
            while changed:
                changed = False
                for a, b, c, T in rows:
                    x = y = z = 0
                    for i, j, k in T:
                        if not (M[a] & i and M[b] & j and M[c] & k):
                            continue
                        if a == b and i != j or a == c and i != k or b == c and j != k:
                            continue
                        x, y, z = x | i, y | j, z | k
                    if not x:
                        return
                    if (x, y, z) != (M[a], M[b], M[c]):
                        M[a], M[b], M[c] = x, y, z
                        changed = True
            if all(x.bit_count() == 1 for x in M):
                return [H[x.bit_length()-1] for x in M]
            i = min((i for i in range(len(M)) if M[i].bit_count() > 1),
                    key=lambda j: M[j].bit_count())
            for j in bits(M[i]):
                R = M.copy()
                R[i] = 1 << j
                ans = search(R)
                if ans:
                    return ans
        initial = [(1 << len(H))-1]*len(graph)
        if pin and extra is None:
            initial[len(graph)//2] = 1 << H.index(q)
        return search(initial)

    for n in range(1, 19):
        for w in range(1, n+1):
            if n % w:
                continue
            for b in range(w):
                form = (w, n//w, b)
                result = solve(torus(*form), False)
                if result:
                    return [*form, result]
        r = {2: 1, 3: 2, 4: 3, 6: 4, 8: 5, 10: 6}.get(n)
        if r and not solve(ball(r), True):
            return r
    raise AssertionError(("unresolved", q, t, s))


def run():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    stats = Counter()
    results = []
    for q in words():
        if not any(x % 2 for x in q) or q != min(map(rename, orbit(q, 1))):
            continue
        stats["hubs"] += 1
        for t, s in pairs(q):
            ans = assignment(q, t, s)
            if isinstance(ans, int):
                stats[f"reject_{ans}"] += 1
            else:
                stats[f"period_{len(ans[-1])}"] += 1
            if ans != 0:
                results.append([q, t, s, ans])
    print(dict(sorted(stats.items())), len(results))
    text = json.dumps(results, separators=(",", ":"))+"\n"
    if args.check:
        assert OUT.read_text() == text
    else:
        OUT.write_text(text)


if __name__ == "__main__":
    run()
