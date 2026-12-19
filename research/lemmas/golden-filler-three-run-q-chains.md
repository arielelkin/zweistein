# Periodic escape through the heptagons in the three-run case

18 December 2026. **Proof awaiting independent review.**

Let P be a convex equiangular pentagon and Q a convex heptagon with
interior angles 2,3,4,4,4,4,4 in units of 36°. A slot of Q is shared
if its length equals that of a native side of P. The following hold
with both hands allowed.

1. If Q has exactly three shared slots and the pair admits a plane
   tiling, the pair admits a tiling with a nonzero translation.
2. If Q has at most five shared slots and the pair admits a wholly
   edge-to-edge plane tiling, the pair admits a tiling with a nonzero
   translation.

There is no bound on the number of shared slots of P in either
statement. These are periodic alternatives for the same shapes.

## Obtaining the three-side arc

In the first case let p and q count P and Q, and let z,f,g count
2233 stars and flat stars hosted by P and Q, respectively, in a square
of side R, allowing O(R) boundary error. The [shared-length gate](golden-filler-shared-length-gate.md)
bounds the whole PQ seam count below by 3q+6z+2f+2g+O(R). Its upper
bound is 3q+O(R). Removing fixed-radius neighborhoods of these
O(R) exceptions and the parity defects gives arbitrarily large clean
edge-to-edge disks with z=0. The finite-contact limit gives a clean
plane realization of this kind.

In either case, in a clean edge-to-edge limit Q has at least two
changes between P and Q as neighbor species around its boundary. Its
3 always gives one change, and every other change occurs at angle 4
in the same kind of 334 star, on the other Q. The total number of
changes at 4 is q+O(R). Thus another clean limit yields one PQ arc
and one QQ arc on every Q. The PQ arc begins at 3 and ends at 4 in
one of the two boundary directions. If n counts its sides, then
sum_Q n = 3q+6z+O(R). In the exactly-three case n≤3 and z=0, so
another clean limit has n=3 on every Q.

For the second case, if both sides incident to Q angle 3 are private,
there can be no PQ arc. If just one is private, it must be the QQ
side at 3 and the QQ side at transition 4 must also be private, since
these sides match at every transition. The PQ arc is the full shared
run proceeding from 3 on the other side. Its common length n is at
most five. If Q2 occurs within that run then every Q2 contributes to
2233, so 2z=q+O(R) and n=6, a contradiction. Otherwise z=0 and n=3.
If both sides incident to Q3 are shared, the first and last sides of
the QQ arc are shared. They are distinct because Q has seven sides
and n≤5. Thus n+2≤5. The count again gives z=O(R) and all but O(R)
of the Q copies have n=3. Take a final clean limit. These counts
and limit operations use the same local defects and fixed-radius
avoidance as the shared-length gate.

## The heptagon chain

A three-side PQ arc starts at Q3 and has three successive native
vertices after its start, counting its terminal vertex. Its terminal
vertex is 4, and Q2 cannot occur inside the arc in the absence of 2233.
The two candidate arcs in opposite directions from Q3 partition the six
other native vertices into disjoint triples. Exactly one triple excludes
Q2. Thus the arc is fixed by the angular word alone, including when all
slots are shared. Every Q copy in this realization uses that single
arc in its own native registration, with either hand.

Call the adjoining QQ slots first and last, with the first at Q3
and the last at Q4. At every transition star, a first slot matches
a last slot with the Q3 endpoint on the former at the Q4 endpoint
on the latter. In a reference Q traverse from the first slot,
through the three PQ sides, to the last slot. The turns are 72° at
Q3 and 36° at each of the other three corners, since Q2 in a clean
edge-to-edge realization lies either in 244 against Q on both sides
or in 2233 against P on both sides, and 2233 is absent. Thus the
first and last sides are parallel and have opposite directed
headings. Their lengths agree by the whole seam. Translating one Q
to match the first side of one with the last of the other sends the
specified transition endpoints to each other, and its interior is
on the opposite side of the seam. This is the unique placement with
those endpoint assignments and that interior half-plane: the other
isometry with the same endpoint assignments reflects in the seam
line and puts the interior on the wrong side. Hence a Q and its
successive mates are exactly its translates by integer multiples
of the nonzero difference between the two side midpoints.

Join these midpoints by a chord of each Q. It runs in the interior
except at its endpoints, and the translates of the chord fill an
entire straight line. Chord lines of different chains cannot cross:
points interior to a chord lie inside a Q, and at its midpoint seam
an open neighborhood lies inside the union of the two incident Q
copies. Those are exactly the two tiles there by disjoint interiors.
The chain lines are therefore parallel. There are infinitely many
chains since a finite number would confine all Q to a finite union
of bounded-width strips, and every P touches Q across a seam.

For a fixed direction of these lines, the reference chord can point
in either axial direction with either hand. Thus the whole chorded
chains belong to finitely many translation classes. Pick two in the
same class and a translation carrying one entire chorded chain to
the other. Cut along their lines and repeat the closed intervening
strip by this translation. The parallel lines have positive spacing,
so the strip translates exhaust the plane. The boundary Q pieces
reassemble into full congruent copies under the translation, and each
other tile lies entirely in one closed strip. This constructs a tiling
with the asserted period.

## Remaining branches

The proof covers every admitted metric with exactly three shared Q
slots and every metric admitting a whole-edge realization with at
most five. For four or five shared Q slots in the unrestricted case,
positive densities of flat events can survive the gate. In particular,
a QQ seam can be partial on a Q-hosted carrier and a Q can have extra
PQ/QQ transitions, so the first-to-last translation construction
requires a new argument. Reopen this branch if an invariant either
removes Q-hosted divisions in a clean limit while preserving the
three-side arc, or forces entire aligned chains across such divisions.
For six or seven shared Q slots even wholly edge-to-edge configurations
can evade the bound forcing n=3. The angular argument above shows that
any alternative reduction to n=3 and no 2233 suffices, without restricting
which slots are shared.

## Partial contacts with no Q hosts and two shared Q3 slots

A third implication covers an essential partial-contact test. Suppose Q
has at most five shared slots and both sides incident to Q3 are shared.
If the pair admits a clean tiling with no Q-hosted flat stars, it admits
a periodic alternative. The conclusion also applies if there are
arbitrarily large clean disks with no Q-hosted flat stars, by the exact
clean-limit argument.

Every Q side in such a tiling sees just one neighboring tile, since
a division of a Q native side would be a Q-hosted flat star. In
particular QQ seams are whole on both sides. A Q2 at a P-hosted flat
star sees P on both incident sides, so it contributes no Q boundary
transition. As in the whole-edge case, there is one transition at Q3
and on average one at Q4. Passing to a clean limit again gives one PQ
arc and one QQ arc per Q. Counting PQ seams by Q sides now gives

    sum_Q n = 3p + O(R) = 3q + 6z + 3f + O(R).

The first and last QQ sides of an arc are shared by the same Q3/Q4
matching argument. If those two sides coincide, then n=6 and Q2 lies
inside the PQ arc, contributing either in 2233 or in an F23 hosted by
P. The number t of such Q copies is thus at most 2z+f+O(R). A private
PQ slot can appear only in a seam partial on its P participant. Each
such seam uses a P-hosted F23 at an endpoint, and each such F23 has
only one PQ seam. Thus there are at most f+O(R) private PQ slots in
use. With s shared Q slots, this gives

    sum_Q n <= (s-2)q + t + f + O(R)
              <= 3q + 2z + 2f + O(R).

Consequently 4z+f=O(R). One more clean limit removes all flat stars
and 2233, and the previous bound with t=0 gives n≤3. The seam count
then forces n=3 in a further clean limit. The Q chain proof applies.

For this branch the outstanding hypothesis is the existence of
arbitrarily large clean disks free of Q-hosted flat stars. The shared
slot bound alone allows them at positive density. The argument uses
both shared Q3 slots when charging the two QQ end slots, so the
one-private Q3 case with P-hosted flat stars requires a different count.

For the remaining one-private Q3 case, the same conclusion follows if
both Q2-adjacent slots are shared. Every PQ slot of Q is then shared:
its side is whole on Q, and if partial on P its Q corner at the
interior division is Q2. A private side at Q3 must be the first QQ
side, and the last is private as well. If instead both Q3 slots were
private, there could be no PQ arc at Q3. The PQ arc in the one-private
case is therefore the fixed maximal shared run from Q3, of length n≤5.
If Q2 is inside this arc on every Q, then 2z+f=q+O(R). The Q side
count gives nq=6q+O(R), a contradiction. Otherwise 2z+f=0 in the
clean realization because Q2 never sees P on both sides. The same count
gives n=3 and the Q chain proof applies.

The absence of Q-hosted F23 is decidable as a sufficient metric test
using the reviewed carrier list. Enumerate PQ/Q and PQ/QP with the
appropriate Q2-adjacent slots on each split bank. The Q-hosted cases
require respectively p+q=q-prime, or p+q=q-prime+p-prime and p<q-prime
with both banks measured in the same direction. If none of these
finite possibilities is feasible, there are no Q hosts in any clean
limit. This condition permits P-hosted flat stars before the counting
step eliminates them under the slot hypotheses above.

## Whole-edge reduction when the angular distance is three

There is a further uniform reduction for cyclic distance three between
Q2 and Q3, even with six or seven shared Q slots. Take the clean
whole-edge limit with one PQ arc per Q as above. Write I=1 at a Q
whose tip lies in 2233 and I=0 otherwise. Its PQ arc length satisfies
n≤3+3I tile by tile. If I=0, the tip must lie strictly outside the
arc including its terminal corner. The two distances from Q3 to
Q2 along the boundary are 3 and 4, so n≤3. If I=1, use n≤6 because
there is a nonempty QQ arc. Now sum_Q I=2z+O(R) and sum_Q n is
3q+6z+O(R), so the total nonnegative slack is O(R). A further clean
limit has only n=3 with I=0 and n=6 with I=1. In particular variable
runs of lengths two and four do not persist in that limit.

An n=6 copy has exactly one QQ side and both endpoints are transition
stars. Across that side its Q neighbor has transitions at the same
points and also has n=6. Their unique relative placement is the
half-turn about the side midpoint: its endpoints switch Q3 and Q4
between the two copies and the interiors are opposite. Thus all n=6
copies occur in half-turn dimers. This reduces the whole-edge
obligation, for distance three and large shared inventories, to
arrangements of the three-side Q chains mixed with these dimers, or
arrangements of dimers alone. The dimer ends at Q2 can couple to
other dimers by 2233, and the argument does not force the resulting
contact chains to be periodic.

More precisely, infinitely many n=3 chains give the strip escape even
in the presence of dimers. Their chords still run through consecutive
n=3 copies: a Q with n=6 has transitions at both endpoints of its
single QQ side and can only meet an n=6 mate there. If there are only
finitely many n=3 chains, arbitrarily large disks avoid the bounded
strips occupied by them, so the exact limit gives an all-dimer tiling.
The unrestricted whole-edge challenge at distance three can thus be
redirected to either eliminating or periodically realizing the
all-dimer regime for the given metrics.

There is a metric test that settles this all-dimer regime. Let x,y be
Q’s two lengths at Q2. Suppose at least one of x,y does not occur as
both lengths of any adjacent native-side pair of P. At a 2233 star
its two Q sectors are opposite. Relative placement of those Q copies
is either a half-turn about the star or that half-turn composed with
reflection in the tip bisector. The reflected option assigns x,x to
the two bounding sides of one intervening P sector and y,y to the
other. This follows by reading the four Q rays cyclically: opposite
sectors have opposite ray order as seen across the intervening P if
and only if the adjacent Q has been reflected. Whole seams require
those adjacent pairs on P, so the metric test forbids that option.

Each dimer is centrally symmetric at its shared side midpoint. The
two Q2 tips are opposite about that center. Joining them gives a chord
whose half on each side lies inside its convex Q except for the two
endpoints of that half; the common midpoint is interior to the dimer
union. A half-turn at a Q2 tip takes its entire dimer to its neighbor
because each Q determines its dimer mate. By central symmetry that
neighbor is also its translate by the tip-to-tip vector. The chord
therefore continues in a straight line, and distinct lines are
disjoint. A line crossing in a dimer interior violates disjointness,
and one at a tip would require at least four Q2 sectors at a 2233
star. Infinitely many such chains are required to cover the Q tiles
within bounded distance of every point. Choose two translation-
equivalent chorded chains from the finitely many orientations and
hands along the common axis and repeat the strip between them. The
cut crosses only the chorded dimers and their tip stars, and the
matching dimers reassemble as whole pairs of Q copies. This gives a
periodic escape for the distance-three whole-edge case under the
metric test, including when Q has six or seven shared slots.

The metric test is automatic when x and y are distinct. An equiangular
pentagon cannot have adjacent equal pairs of two different lengths.
Indeed, let slots 0 and 1 have the same length. Reflection of the
edge-index pentagon swapping 0 and 1 fixes 3 and swaps 2 and 4.
Projecting closure perpendicular to the fixed heading forces slots
2 and 4 to have equal lengths. Any adjacent equal pair at a different
length must then be 2,3 or 3,4, so slots 2,3,4 all have that length.
Since the five unit headings sum to zero and headings 0 and 1 do not
sum to zero, closure forces all five lengths equal. Hence in the
distance-three whole-edge branch the residual metric obstruction
is x=y with that length repeated adjacently on P.

The distance-three run reduction itself also holds in the absence
of Q-hosted flats. Mark I at any Q2 inside the PQ arc, whether it
occurs in 2233 or at a P-hosted flat. Then sum_Q I=2z+f+O(R)
and sum_Q n=3q+6z+3f+O(R). The identical pointwise slack argument
leaves only n=3 and n=6 in a clean limit. QQ sides remain whole,
so the n=6 copies are still half-turn dimers. A P-hosted flat at
their tips can terminate the tip-to-tip dimer chains. This route
therefore requires a separate argument excluding or organizing the
chain terminations in the all-dimer limit.
