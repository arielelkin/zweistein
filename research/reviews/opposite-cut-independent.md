# Independent audit of opposite rectangle cuts

**18 December 2026. Verdict valid** under the hypotheses of
[Opposite rectangle cuts](../lemmas/opposite-cut-hexagons.md).
The test concerns any plane tiling under the unrestricted rules.
Neither conclusion presumes that both species are present.

I checked the angle deficit sum at a native vertex. One flat host and
at least two native corners contribute at least one-half, and four
native corners without a host contribute one. Each complete hexagon
has zero total. A linear boundary error rules out positive area
density of defects and gives arbitrarily deep patches without them.
Leaving margins of several tile diameters per deletion round permits
all 64 strict rounds without relying on contacts outside these patches.

At a trivalent vertex, slanted incidences pair by length separation.
Three right angles cannot suffice, forcing one right corner. In a common
box frame, at each end of an axial seam the other face must have
the opposite right versus obtuse status. This fixes the handedness
up to a half-turn, including for a reflected starting tile. A slanted
neighbor shares this frame by the intervening right-angle face. The
first draft referred to the wrong corner of the local triple. The author
corrected it to the northwest corner of b. I rechecked the three
equations and the three opposite-end pair reversals in those labels.

I independently generated the seven possible cross-pair equality
relations and used a second witness test. A four-label torus using all
poses exactly once corresponds to a commuting transitive pair of
permutations for the two index increments. Each of the 48 surviving
relations admits such a pair. This avoids dependence on the chosen
subgroup normal form. My check from the repository root was

```sh
mise exec -- conda run --no-capture-output -n arisearch python - <<'PY'
from itertools import product, permutations
R = range(4)
P = {tuple(t.index(i) for i in t) for t in product(R,repeat=4)
     if t[0]!=t[1] and t[2]!=t[3]}
S = list(permutations(R))
def active(X,Y,Z):
    T = [(a,b,c) for a,b,c in product(R,repeat=3)
         if (X[1^a], Y[1^b], Z[1^a]) == (X[b], Y[c], Z[c])]
    for _ in range(64):
        K = [(a,b,c) for a,b,c in T if
             any((b^1,a^1,e) in T for e in R) and
             any((e,c^1,b^1) in T for e in R) and
             any((c^1,e,a^1) in T for e in R)]
        if T==K:
            return bool(K)
        T=K
    return False
def period(X,Y,Z):
    for p,q in product(S,repeat=2):
        if not all(X[i^1]==X[p[i]] and Y[i^1]==Y[q[i]] and
                   p[q[i]]==q[p[i]] and Z[i^1]==Z[q[p[i]]] for i in R):
            continue
        orbit={0}
        for _ in R:
            orbit.update({p[i] for i in orbit}|{q[i] for i in orbit})
        if len(orbit)==4:
            return True
    return False
counts = [(active(*t),period(*t)) for t in product(P,repeat=3)]
assert all(a==b for a,b in counts)
assert (len(counts),sum(a for a,b in counts))==(343,48)
PY
mise exec -- conda run --no-capture-output -n arisearch python -m pytest -q research/discovery/test_clipped_boxes.py
```

All four regression cases passed. Axis normalization uses the same
scale for both boxes. A nonsquare norm product skips the case safely.
The two displacements commute because on a square a→b→c, a→d→c,
the top edge of a has width W_a−u_c and matches the bottom edge of d.
The right edge of a has height H_a−v_c and matches the left edge of b.
The mean displacement determinant is strictly positive by the leg
bounds. A bounded periodic correction to the linear map preserves
properness, and the explicit edge and vertex matches make the
development locally one-to-one. The plane covering argument is valid.
No outstanding issue was found for this scope.
