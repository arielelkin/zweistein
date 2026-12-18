"""Two hub and two triangle registrations among at most two letter orbits."""
import argparse
from collections import Counter
import json
from pathlib import Path
import itertools as it
from sphinx_sector_subsets import conjugate, orbit
from sphinx_chiral_hubs import assignment, wedge

OUT = Path("research/certificates/sphinx-chiral-hub-pairs.json")


def faces(alphabet):
    for t in it.product(alphabet, repeat=6):
        if t == min(orbit(t, 2)):
            yield t


def possible_collapses(t):
    # A and B have additive complements, which commute with conjugation.
    # A pair may include a conjugate letter when the real part is 1/2.
    edges = [tuple(sorted((t[j], t[(j+3) % 6]))) for j in (0, 2, 4)]
    for i, (a, b) in enumerate(edges):
        if a % 2 != b % 2 or (a == b and a % 2):
            continue
        yield [(a, b), tuple(sorted((conjugate(a), conjugate(b))))], [e for j, e in enumerate(edges) if i != j]


def can_collapse(t, s):
    for (a, n), (b, m) in it.product(possible_collapses(t), possible_collapses(s)):
        if set(a+b) & set(n+m):
            continue
        D = {}
        for u, v in a+b:
            D[u] = v
            D[v] = u
        if all(D[u] == v and D[v] == u for u, v in a+b):
            return True
    return False


def hubs(F):
    arcs = {((r[0], r[3]), (r[1], r[4])) for r in F}
    paths = {(a, b, (a[0],)) for a, b in arcs}
    for _ in range(5):
        paths = {(a, d, p+(b[0],)) for a, b, p in paths for c, d in arcs if b == c}
    return sorted({min(orbit(p, 1)) for a, b, p in paths if a == b})


def incidence(word, d):
    return Counter(wedge((word[i], word[(i+1) % 6])) for i in range(0, 6, d))



def balanced(q, p, a, b):
    if (q.keys() | p.keys()) != (a.keys() | b.keys()):
        return False
    rows = []
    for e in q.keys() | p.keys():
        r = (p[e]-q[e], 2*(a[e]-b[e]), 2*a[e]-q[e])
        x, y, z = r
        low, high = min(x, 0)+min(y, 0), max(x, 0)+max(y, 0)
        if low != high and not low < z < high or low == high and z:
            return False
        for u, v, w in rows:
            D = x*v-y*u
            if D:
                i, j = z*v-w*y, w*x-u*z
                if not (0 < abs(i) < abs(D) and 0 < abs(j) < abs(D) and i*D > 0 and j*D > 0):
                    return False
                if not all(U*i+V*j == W*D for U,V,W in rows):
                    return False
            elif (x*w != u*z or y*w != v*z):
                return False
        rows.append(r)
    return True


def sweep():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    records = []
    args = cli.parse_args()
    for alphabet in [(2, 3, -3), (3, -3, 5, -5)]:
        c = Counter()
        for t, s in it.combinations(faces(alphabet), 2):
            c["face_pairs"] += 1
            if not can_collapse(t, s):
                continue
            c["collapse"] += 1
            F = set(orbit(t, 2)+orbit(s, 2))
            H = hubs(F)
            c["has_pair"] += int(len(H) >= 2)
            c["max"] = max(c["max"], len(H))
            c["pairs"] += len(H)*(len(H)-1)//2
            E = {h: incidence(h, 1) for h in H}
            a, b = incidence(t, 2), incidence(s, 2)
            for q, p in it.combinations(H, 2):
                if not balanced(E[q], E[p], a, b):
                    continue
                c["balanced"] += 1
                ans = assignment(q, t, s, p)
                records.append([alphabet, q, p, t, s, ans])
                if isinstance(ans, int):
                    c[f"radius_{ans}"] += 1
                else:
                    c[f"index_{len(ans[-1])}"] += 1
        print(alphabet, dict(sorted(c.items())), flush=True)
    text = json.dumps(records, separators=(",", ":"))+"\n"
    if args.check:
        assert OUT.read_text() == text
    else:
        OUT.write_text(text)


if __name__ == "__main__":
    sweep()
