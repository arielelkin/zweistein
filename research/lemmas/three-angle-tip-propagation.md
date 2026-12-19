# A fixed pentagon shape forced by tip propagation in cases 0 and 2

18 December 2026. **Internal proof awaiting review.** No novelty claim.
Use the [unequal three-angle inventory](three-angle-whole.md). Cases
0 and 2 respectively have angles and words

    (1,4,5) π/7     P = 02222    Q = 11112
    (1,3,4) π/5     P = 01221    Q = 11111.

The only tips (letter 0) belong to P. Write its sides in the displayed
cyclic order a,c,d,e,b, so a,b are legs and c,d,e the body. If the
pair tiles the plane and any straight fan has a P corner at the
nontip end of a leg, with that leg continuing along the line of
the flat sector, then up to scale and reversal

    c = d = 1,      e = 1 + 1/(λ−1),

where λ = 2cos(π/7) in case 0 and 2cos(π/5) in case 2.
This fixes the entire shape of P. Outside this exception every
straight block cut at simultaneous endpoints has at most three sides
per bank. Hence the complement reduces to a finite effective list
of algebraic samples by the [short signature argument](three-angle-unequal-banks.md),
with cutoff three. We do not decide those samples.

## Lengths

Headings of P are (0,2,4,6,8) in π/7 units or (0,2,3,4,6) in π/5
units. Projecting closure perpendicular to the first and last
directions gives

    b = λc + μd + e,       a = c + μd + λe,

where μ = sin(3π/7)/sin(π/7) or μ = λ respectively. Thus every
body side is strictly shorter than either leg and

    Δ = |a−b| = (λ−1)|e−c| < max(c,e).

## Propagation

Call a P active if a leg ends away from its tip at a straight fan
with that leg on the line. In case 0 all straight fans consist of
two tips and a 2, three tips and a 1, or seven tips. In case 2 they
consist of one tip and a 2, two tips and a 1, or five tips. These
are direct partitions of the half-turn. Thus the active corner's
inward body side faces a tip leg starting on its same ray. The leg
extends strictly beyond the body side. Consequently the next body
corner lies at another straight fan, with the body side along the
line and the next side pointing inward. This repeats for all three
body sides. In particular at the final nontip corner the other leg
points inward, so no P is active at both legs.

Consider any body side of an active P, of length h. On the opposing
bank a neighboring leg starts at its initial vertex and extends
past the final vertex. At that final vertex our P presents a nontip
corner on the line. The other extreme corner of the fan must be a
tip, with one leg continuing collinearly beyond the body side.
Measure both leg endpoints from the initial vertex. Their distances
are i and h+j with i,j in {a,b}. Unless h=Δ these distances differ,
so the earlier endpoint is strictly inside the other leg. This
forces a new active P, namely the one owning the earlier endpoint.
The two leg owners have tips at the two different body vertices
and are distinct.

Each forced active tile can be charged by at most one such body side
across the entire tiling. Indeed it has only one active leg. Its tip
is at the initial or final vertex of the charging body side, where
the unique nontip native corner in the straight fan identifies the
charging tile. Of the sides of this tile incident at that vertex,
only one can be collinear with the active leg. This argument also
covers a fan with just two native corners, where one tip could face
different sides along its two legs.

If two or more of the three indexed body lengths differ from Δ,
each active tile therefore forces at least two active tiles with
indegree at most one. Iterating n times from a single active tile
gives at least 2^n distinct active tiles at depth n, by induction
using the indegree bound, even if tiles recur at different depths.
All lie in a disk of radius O(n+1) since successive tiles touch.
Their positive common area contradicts disjoint interiors. Thus at
least two indexed body lengths equal Δ. Since max(c,e)>Δ, the
asserted normalization follows.

Finally every join of internal sides on a bank is at a straight fan.
Every side has at most one tip, and any internal side with a tip
has its other endpoint active. In the absence of active tiles all
internal sides have two nontip endpoints. No two such sides can
join since every straight fan has at most one nontip. Thus each bank
has at most one internal side as claimed.

## Eliminating the exception for finite signatures

In fact both cases have **cutoff three without exception**. Use only
charges from the larger of c,e (choose c in a tie). Its length h
strictly exceeds Δ, so i < h+j always. Each active tile sends exactly
one charge and each receives at most one. A receiving tile's tip must
be at the initial vertex of the charging body side, and its active
leg lies along the inward ray there. In particular its active leg
cannot lie along the straight line of the fan at its tip.

In any square of side R count active tiles by centroids. Active tiles
receiving no charge number O(R) because all outgoing charges remain
in the square except those originating within bounded distance of
the boundary, and incoming charges have distinct recipients.
In a doubly periodic witness there are no uncharged active tiles
by counting modulo the period lattice. For a general witness take
arbitrarily large disks free of uncharged active tiles by packing
disjoint disks of each fixed radius into large squares. Translate
and take a centered placement limit as in the
[whole-edge argument](three-angle-whole.md).

In either resulting witness no internal side of a bank can be a
tip leg. Indeed both its endpoints would have straight fans with
the leg on the line. The tile would be active yet could receive no
charge by the inward-ray requirement. In the limit argument this
forbidden configuration persists backwards as follows. Around either
endpoint all limiting native corners have total angle π. By local
finiteness and convergence of placements, all native corners tending
to this point are exactly those of this fan. In the approximants
each vertex grouping these corners has native mass at least π,
and cannot include other corners for sufficiently large indices.
Thus there is exactly one vertex grouping them all, with a flat
sector. The tile providing the flat must limit to the unique host
there, since the incident native tiles cannot also provide the flat.
The boundary order of rays persists by convergence and positive
angle separation. Hence the leg lies on the straight line at both
endpoints already in the approximating disks, a contradiction.

With no internal tip leg the last argument of the preceding section
bounds bank sizes by three. A nonzero translation can first be
upgraded to a rank-two witness by the
[strip theorem](unrestricted-one-to-two-periods.md). Applying the
[bank transfer theorem](bank-length-deformation.md) in both directions
now gives cutoff three for all metrics in these two cases. This
argument does not bound bank sizes in every nonperiodic witness.
