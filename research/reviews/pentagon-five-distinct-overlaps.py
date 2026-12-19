"""Enumerate normalized word orbits and check sign and flank data."""
from itertools import permutations

P = "AXBCD"
def forms(w):
    return {s[i:] + s[:i] for s in (w,w[::-1]) for i in range(5)}
for initial in "YX":
    universe = {initial + ''.join(t) for t in permutations("ABCD") if t[0]<t[-1]}
    while universe:
        Q = min(universe)
        orbit = set()
        for perm in permutations(sorted(set(P+Q))):
            table = str.maketrans(''.join(sorted(set(P+Q))), ''.join(perm))
            U, V = P.translate(table), Q.translate(table)
            if P in forms(U):
                orbit.update(forms(V))
            if P in forms(V):
                orbit.update(forms(U))
        print(*sorted(orbit & universe))
        universe -= orbit
for q,u,v in [('YABCD','BCDAX','DCBAY'),('YACDB','AXBCD','BYACD'),('XABCD','BCDAX','DCBAX')]:
    assert u in forms(P) and v in forms(q)
    assert u[0]+u[2]+u[3] == v[2]+v[0]+v[3]
    assert set(u)&set(v) == set(u[0]+u[2]+u[3]+''.join(u[i] for i in (1,4) if u[i]==v[i]))
Q='XCABD'
assert len({frozenset([s[i-1],s[i]]) for s in [P,Q] for i in range(5)})==10
for a,b,d in [('01010','01010','BX'),('01011','01011','BX'),('01011','01001','X')]:
    assert {i for i in P if a[P.index(i)]!=b[Q.index(i)]} == set(d)
    assert all(sum(s[i]!=s[i-1] for i in range(5))==4 for s in (a,b))
