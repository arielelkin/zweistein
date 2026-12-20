"""Independent exact check of the local implications in heptagon-75.md.

Corner numbers 20..24 follow P in order from A. A fan starts with
the fixed positive Q and proceeds out of its outgoing ray. Every
other sector may independently use either hand. Outputs describe
necessary conditions only.
"""
from functools import cache
from itertools import combinations_with_replacement, product
from platform import python_version

from sage.all import AA
from sage.version import version

assert __debug__
P = (20, 21, 22, 23, 24)
Q = (15, 13, 3, 4, 14, 8, 16)
kind = dict(zip(P + Q, "ZURUZKDUEDEK"))
value = dict(zip("DRZUKE", (5, 6, 7, 8, 10, 11)))
stars = {12: set(), 24: set()}
for n in range(2, 5):
    for w in combinations_with_replacement(value, n):
        total = sum(map(value.get, w))
        if total in stars:
            stars[total].add("".join(w))
assert stars[12] == {"DZ", "RR"}
assert stars[24] == set("DUE RZE RUK ZZK UUU DDRU DDZZ DRRZ RRRR".split())


def compatible(*vertices):
    # Known native sectors are a submultiset of a star.
    letters = [kind[v] for v in vertices]
    return any(all(w.count(k) >= letters.count(k) for k in letters)
               for w in stars[12] | stars[24])


sectors = []
side = {}
for cycle, names in [(P, "bb1xr"), (Q, "rl1rsrr")]:
    for j, v in enumerate(cycle):
        i, k = cycle[j-1], cycle[(j+1) % len(cycle)]
        sectors += [(i, v, k), (k, v, i)]
        side[v, k] = side[k, v] = names[j]


def fans(v):
    start = next(o for o in sectors if o[1] == v)
    for a, b in product(sectors, repeat=2):
        f = (start, a, b)
        if sum(value[kind[o[1]]] for o in f) == 24:
            yield f


# These central sectors are full. Only triples contain K or E.
assert all(len(w) == 3 for w in stars[24] if "K" in w or "E" in w)
candidates = {v: list(fans(v)) for v in (4, 8, 15, 16)}


def lengths(x):
    return {"r": (6 - 3 * AA(3).sqrt()).sqrt(), "b": 1-(1-x)/AA(3).sqrt(),
            "x": x, "s": 1-x, "l": 2-x, "1": AA(1)}


def strata():
    # Order one side vs a side or sum of two, including all equalities.
    # Each difference is affine and is either identically zero or has
    # at most one zero. Evaluate every open cell and every inner cut.
    a, b = lengths(AA(0)), lengths(AA(1))
    cuts = [AA(0), AA(1)]
    for lhs in a:
        for n in (1, 2):
            for rhs in combinations_with_replacement(a, n):
                u, v = (s[lhs] - sum(s[k] for k in rhs) for s in (a, b))
                if u*v < 0:
                    t = u/(u-v)
                    if t not in cuts:
                        cuts.append(t)
    cuts.sort()
    for lo, hi in zip(cuts, cuts[1:]):
        if lo > 0:
            yield lo
        yield (lo+hi)/2


def check(x):
    L = lengths(x)
    r, b = L["r"], L["b"]

    @cache
    def facing(l, u, m, v):
        # Opposite lengths l,m ending in u,v. A shortened bank must
        # continue from a native straight-sector partner. If the far
        # end is full no continuation may pass it. Otherwise discard
        # the remaining constraints, allowing arbitrary extensions.
        if L[l] > L[m]:
            return facing(m, v, l, u)
        if L[l] == L[m]:
            return compatible(u, v)
        partner = {"R": "R", "Z": "D", "D": "Z"}.get(kind[u])
        return partner is not None and (
            kind[v] in "DRZ" or
            any(L[l] + L[side[i, j]] <= L[m]
                for i, j, _ in sectors if kind[j] == partner))

    def local(v):
        for f in candidates[v]:
            if all(facing(side[p, u], u, side[q, w], w)
                   for (_, p, u), (w, q, _) in zip(f, f[1:] + f[:1])):
                yield f[1:]

    if b != r:
        # At F the neighbor toward 8 starts at Z and reaches 8.
        ff = list(local(16))
        assert ff and all(kind[h] == "Z" and L[side[i, h]] == r
                          for _, (_, h, i) in ff)
        # Reuse the same tile in the fan of E at 8.
        possible = {(h, i) for _, (_, h, i) in ff}
        ee = [(a, d) for a, d in local(8) if a[:2] in possible]
        assert ee and all(a == (24, 20, 21) and d == (21, 22, 23)
                          for a, d in ee)
        # At 14 the unit edge from 8 supplies a straight sector.
        # i points to 4, k toward the endpoint 7 of the unit edge.
        choices = [(i, j, k) for i, j, k in sectors if kind[j] == "Z"
                   and facing(side[i, j], i, "r", 4)
                   and facing(side[j, k], k, "x", 23)]
        assert choices == [(20, 24, 23)]
    else:
        ee = list(local(4))
        assert ee and all(a == (24, 20, 21) for a, _ in ee)
        # With P2 already fixed, an edge running to or through 14
        # must accommodate the B at 14 and the side from 14 to 7.
        def allowed(d):
            _, j, k = d
            m = L[side[j, k]]
            if m < L["s"]:
                return True
            if m == L["s"]:
                return compatible(k, 14, 24)
            return m == 1 or (m < 1 and kind[k] in "DRZ")

        ee = [(a, d) for a, d in local(8) if allowed(d)]
        assert ee and all(a == (24, 20, 21) and d == (21, 22, 23)
                          for a, d in ee)

    # P3 now present at F, then P4 at C. Check both hands of the
    # remaining pentagon independently of the first case split.
    ff = [a for a, d in local(16) if d == (23, 24, 20)]
    assert ff == [(20, 24, 23)]
    cc = [a for a, d in local(15) if d == (21, 20, 24)]
    assert cc == [(24, 20, 21)]


if __name__ == "__main__":
    tests = list(strata())
    for x in tests:
        check(x)
    print("Sage", version, "Python", python_version())
    print(len(tests)//2, "inner cuts and", len(tests)//2 + 1,
          "open intervals passed")
