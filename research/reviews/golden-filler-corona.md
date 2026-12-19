# Independent review of the golden filler corona exclusion

18 December 2026. **Verdict: valid for the two-side bound and exact
first-corona exclusions.** One extra restriction in the short-carrier review
needs a separate proof or a weaker statement.

I reviewed the [strengthened carrier list](golden-filler-short-carriers.md),
[affine search domain](../searches/golden-filler-affine-corona-domain.md) and
[first-corona exclusion](../searches/golden-filler-corona-replay.md). I checked
the cases of shared lengths, equal prefixes, either hand, a native tip facing
a flat, partly covered sides, and equality of poses due to exact symmetry.

## Carrier bound

If a bank contains QPQ, the middle P either pays at both endpoints, faces
the same opposite P hosting both endpoints, or faces different endpoint
species. In the last case an interior change on the middle side charges
that P in addition to the charge at its Q-hosted endpoint. The original
five-word list permits only one P on the opposite bank, so this covers
all endpoint assignments. For identically ordered double banks, reverse
to PQ/PQ. Their internal endpoints differ by the carrier definition,
and the longer P pays both for hosting and for ending at the other Q.
The opposite orders have exactly the two stated overlap orders, and equal
prefixes split the carrier. Every split-bank Q uses its unique 2 internally.
In a P-hosted partial carrier the exterior split-bank Q cannot end at 3:
the exterior P has already paid for hosting and a 334 with that Q3 gives
it a second charge. Hence it ends at 4.

Each native side has at most one division since the opposite bank has at
most two sides. A PQ interval cannot be partial on both tiles: every
overlap in the opposite double orders either joins the same species or
is adjacent to a simultaneous endpoint and terminates at the first
proper prefix.

There is a gap in the further assertion that a divided Q side cannot
touch P next to its Q2 endpoint. The P already pays at the division.
At Q2 it can contribute its native, cost-free 3 at an F23 hosted by a
third P. The common ray between the two native corners is distinct from
the carrier of this F23, so the disputed PQ contact is whole on P and
partial on Q. The whole-on-one rule cannot exclude it. A necessary
condition follows from the second carrier through the Q2: the adjacent
P and Q are its split bank, with opposite host P. A PP overlap would
charge this adjacent P for hosting another flat, so only PQ/P remains.
In particular the disputed case is excluded for regular P, where
positive q rules out p+q=p. The unrestricted exclusion has unresolved
status. The replay and the affine prescription use the two-side list,
and neither uses this extra assertion.

## Affine domain and replay

Positive closures in the 36-degree direction grid give strictly convex
polygons, since the prescribed exterior turns are strictly between 0 and
180 degrees and make one full turn. Choices of directed slots determine
the two possible hands using the native vertex at each end. Carrier
totals and prefix differences fix placements by finite affine formulas.
Fixed directions are essential to making the separating-axis conditions
affine. Weak separation permits exact point and side contact. Equality
of whole poses at special metrics is checked by matching vertex cycles,
which allows all symmetries compatible with the placement.

The first-corona implementation deliberately relaxes restrictions.
In particular it allows Q slots ending at 3 in P-hosted partial carriers
until the other tests reject a placement, if they do. It relaxes cyclic
order in star tests by asking for multiset containment, and discards
same-bank contributors beyond the root in each carrier. Neither
relaxation removes a real clean corona. A convex neighbor cannot touch
two different sides of the root in positive length without entering the
root interior. Consequently the corner filter legitimately treats those
two neighbors as distinct when matching the central corner. Its only
numerical dependencies are lengths, totals, and strict or weak prefix
comparisons, all captured by the exact cuts. Geometry is run on point
metrics after the length-and-corner partition has already excluded all
open intervals. One must not use a prefix-interval sample to claim
geometric invariance of the overlap test. The code does not do so.

I reran the [replay](../searches/golden_filler_corona.py) with assertions
enabled, using the documented Conda command. The stated region counts
and both nonregular candidate lists reproduced. The clean limit is
adequate to apply the necessary filters to plane tilings, and the bound
on Q abundance follows already from D=9q−5p and D bounded in absolute
value by four per tip. This review does not certify extension of
surviving metrics or claim that the line domain covers all lengths.
