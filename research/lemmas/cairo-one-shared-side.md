# One shared length cannot extend the Cairo switching banks

18 December 2026. **[Reviewed with a correction](../reviews/cairo-one-shared-side-independent.md).
[Fresh review accepts the corrected payment](../reviews/cairo-one-shared-side-fresh.md).**

## Statement

Let A be a strictly convex pentagon with consecutive corners a,b,c,d,e
of angles 120,120,90,120,90 degrees. Its outgoing side lengths at those
corners are x,y,w,z,x respectively. Let B be any convex n-gon with
n≥6 genuine sides of distinct lengths, sharing just one length s
with A. Suppose the n+3 different lengths are rationally independent.
Then the pair cannot tile the plane. Both hands and all partial contacts
are permitted. This includes the smallest case of rank nine.

The [bank construction](../searches/fault-bank-words.md) uses the two
A bases x and y to make different spacings. The proof here allows
all ways of choosing the contact bases, with no specified bank pattern.
It will be useful that the four sides joining a right corner of A to a
120 corner of A have distinct lengths.

## Costs

Use the [pentagon fault budget](pentagon-fault-budget.md), including
its decomposition at simultaneous endpoints and its convention for
mismatches. To avoid a clash with corner d, write m for the number
of mismatched comparisons at a vertex. Full stars have cost
m+3k−10, T stars m+3(k−2), where k counts native corners. A finite
mismatched block with t interior T's contributes t−2. This means
one unit per T, less one per mismatched end ray, also on unbounded
blocks. The two bank multisets in any finite block coincide by rational
independence. Thus t is even and at least two for a mismatch, and
t=2 means two distinct labels exchanged between banks.

The total over a square of side R, allowing O(R) boundary error, is
now −2(n−5) times the B count. Indeed each polygon with j sides
contributes 3j−5(j−2) via incidence and angle sums. Deduct weights
in units of 1/3 per native corner. On a,b,c,d,e use respectively

    −1, −1, 0, 2, 0.

On B use −1 at each corner, with the following adjustment only for
s=w or z. Lower any 60-degree endpoint of s to −2. For n≥7 this
already has B sum at least −6(n−5). For n=6, raise an equal number
of other B weights to zero. Choose corners away from s of angle
different from 120, excluding also any corner immediately adjacent
to an endpoint of s whose angle together with that endpoint sums
to 240.

This choice exists. If only one endpoint is 60, at least one of
the remaining four corners away from s differs from 120, since
otherwise the other endpoint would be 180. If there is exactly
one such corner, its angle and the other endpoint sum to 300,
so it qualifies. If there are more, at most one is excluded by
the 240 condition. If both endpoints are 60, the other four angles
sum to 600 and at least three differ from 120. Neither endpoint
can exclude a corner by the 240 condition.

The resulting total cost is bounded above by O(R). We prove that
every local deficit is paid and that sufficiently long blocks have
surplus, as in the pentagon proof.

## Checking stars

All T's have nonnegative residual cost. With k≥3 at most one d
is possible, so at least two units remain. With k=2 and a d,
its partner must be a B corner of 60. An equal spoke then requires
the shared label w or z and the B corner has weight −2/3.
Without a d no positive weight occurs.

Full stars with k≥4 have at most two d's and cover their own
weights. Trivalent stars with m≥2 also suffice. Two d's force
a third angle of 120, whose weight is −1/3 unless it too is d.
Three d's have an odd number of mismatches, by comparing the
three occurrences of each of w and z, so in the present case m=3.

View each corner as an edge between its two labels. This graph is
a four-cycle x,y,w,z with a loop at x, and an n-cycle meeting it
only at s. A trivalent zero-mismatch star gives a closed walk
of length three. It must use the loop and is either aaa or one a
with two copies of a neighboring corner of 120. Each of these has
weight −1 in ordinary units and pays.

A trivalent star with m=1 gives a three-step walk with distinct
endpoint labels on its mismatched ray. It needs payment only if
it includes d. The following list bounds every demand, in ordinary
units.

1. Three d's require 2 on w against z. Call this the large demand.
2. Two d's with a B corner q of 120 require one unit, since
   2/3+2/3−1/3=1 and m−1=0. Here s must be w or z. Write u for the other B label at q. The mismatch is
   s against u, starting at d and q.
3. One d, one right A corner r, and a B corner q of 150 require
   1/3. The path is d,r,q or its reverse, or r,d,q or its reverse.
   Write u for the B label at q other than s. If s=x or y the
   mismatch is the other label of d against u, starting at d and q.
   If s=w or z the mismatch is the other label of r against u,
   starting at r and q.

Indeed a pure A star including d needs all corners 120, and d
is isolated from a,b among such steps. In a mixed walk with two
A steps, d cannot connect to a or b, nor can a B step connect
two A steps since it has only one shared endpoint. This leaves
only the listed arrangements. A walk with one d and two B steps
starts or ends at d. The two B angles must sum to 240. Their
weights together are at most −2/3 by the exclusion when raising
weights, including the case of retracing the same B step.

## Funding the ends

For t≥6 the block alone supplies two units per end. For t=4 the
block alone supplies two units in total, so only a large demand
needs further attention.

Consider a t=4 block starting at a large demand. The banks have
three sides each and both contain w,z. The first T on each bank
includes an A right corner c or e. A T with k≥3 pays at least
two units, and a two-corner T with unequal spoke pays at least
one since both corners are right. For an equal spoke there are two
possibilities.

* A second A corner repeats the very same right corner, since
  the two right corners have disjoint incident labels. The second
  side then repeats the first and ends at d. The third side must
  be the other of w,z. It cannot be an A side, since no A corner
  fits together with d at a T. Thus this can happen only if the
  third side has the shared label and is a B side.
* A B corner requires s=x or y, since the incoming A right corner
  has its spoke on x or y. This T pays at least 1/3, using the
  weight at an endpoint of s.

For s=w,z the bank starting at the shared label cannot use either
exception. Therefore one extra unit is available. If both ends demand
two, neither bank can use the first exception since the third sides
must be A, so two extra units are available. For s=x,y the first
exception never occurs, and at most one first T can use the second
since the A spokes are different. This covers any single large demand
and the other ordinary demand. With two large demands, the four T's
are precisely the two first T's from either end. At least one from
each end pays one unit.

For t=2 the banks exchange labels. Consider first a demand of the
second or third kind above. Both banks start on opposite sides of
its mismatch. If either middle T has k≥3 it can supply two units.
Otherwise examine the two T's.

* For the second kind the first side s from d ends at an A right
  corner. The next side u is private to B and must start at the
  far endpoint of u opposite q, necessarily right. The spoke there
  is private to B, so the two spokes differ and this T pays at
  least one unit. The reverse bank reaches the same right B corner
  and starts s at a right endpoint. Its spoke cannot match the
  private B spoke at the far end of u, since B labels are distinct
  and n≥6. This also pays at least one unit.
* For the third kind with s=x,y, the first A side from d ends
  at an A right corner. The next side u must again use its far
  endpoint opposite q, necessarily right. On the other bank u
  reaches that right corner and the next A side is private and
  must start right. Each T has unequal spokes since the B spoke
  is private. Both pay at least one unit.
* For the third kind with s=w,z, the first A side from r is x
  or y and ends at 120. The next side u must start at its far
  endpoint opposite q, necessarily 60. The other bank uses that
  60 corner together with a 120 endpoint of x or y. Neither T
  includes d, and each has unequal spokes by the same privacy.
  Both pay at least one unit.

This covers both ordinary ends. None of these swaps can have a large
demand on its far end because each contains a private B label u.

It remains to pay for a swap w,z with a large demand. At both first
T's the A corner is right. If both second sides are A they must
start at the other right corner, so both T's pay one unit each
with spokes x against y. If one second side is B it must use the
shared w or z and there can only be one such side. If that T has
k≥3 it already supplies two units and the far end cannot be large.
Otherwise its B corner is right with private spoke, so the T pays
at least one unit. The other T is still an A pair with x,y spokes.

For each x,y spoke of such an A pair the remote first endpoints
are a,b, both 120. A swap on x,y is impossible. At least one of
x,y is private to A and no endpoint of that label fits at a T
with either a or b, even if extra corners intervene. Therefore
the block on this spoke has t≥4 or is unbounded, and can supply
one additional unit at this end. Indeed if t=4 it cannot have a
large demand at the other end since three labels per bank cannot
include all of x,y,w,z. It may have a second such spoke claim
or an ordinary demand, each at most one. For longer blocks even
two units per end are available. Each draw is at a T where there
is no ordinary or large demand in competition. Hence a swap with
two large ends has four units, and all swaps with one large end
are covered as well.

## Conclusion

The transfers have bounded range. On long blocks reserve the first
three T increments at each finite end, leaving all deeper increments
unused. By the same averaging and compactness argument as in
[the pentagon budget](pentagon-fault-budget.md), there exists a
tiling in which all blocks have bounded length. Neither species
can tile alone. For A this is the
[private-arm theorem](partial-contact-cairo-private-arms.md).
For B alone the n-cycle has no closed walk of length three and
the lengths are independent, hence all unweighted costs are
nonnegative, contradicting the strictly negative quadratic total.
The [bounded-block area argument](area-signature-obstruction.md)
therefore bounds the joint rational rank by eight. This contradicts
n+3≥9.

The theorem makes no claim about two shared labels, a second rational
relation on the nine or more values, or a different pentagon.
