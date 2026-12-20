# Independent review of the pentagon wedge circuits

19 December 2026. **Verdict — valid.** The checks are analytic.

## Claim and hypotheses

I checked [the wedge lemma](../lemmas/private-wedges.md) for a
whole-edge plane tiling by finitely many convex polygon types. Each
occurrence of a uniformly present genuine pentagon ABCDE is indexed
once in either hand. Each contact at AB, BC, CD uses the identical
index on its mate. In units of π assume a+b < 1, b+c < 1 and no
adjacent supplement. Every AB half-turn then has a fan of exactly
two B sectors between the flanking A's and requires c=1/2.
I also checked the resulting periodic alternative for all angles
against the [independently reviewed outer sides argument](three-private-outer.md).

## Attempts to break the corner and path counts

* A vertex may contain unrelated passages through unprescribed
  sides. The walk on EA, AB, BC, CD, DE cannot connect opposite
  ends since a+b+c+d > 2. Thus each passage uses its letters in
  even counts, and three distinct letters would exceed 2. Since
  c+d=3−e−a−b > 1 a C cannot reach D. Reaching A would require
  three letters. A C star therefore fills the full vertex with
  B and C only. If c > 1/2 every C star has two C and at least
  four B corners, contradicting equal corner totals up to perimeter
  error by the uniform presence and packing bounds. In contrast
  B stars may have A. An AB switch of endpoints gives a passage
  starting at EA with A,B. It must return to EA through A after
  an even positive number of B's. This derivation allows more
  than one such passage about the same vertex.
* For a clockwise side tangent the inward normal points to its
  right. Thus the incoming point on the traveler's left lies toward
  the terminal end in clockwise order, and the outgoing point toward
  the initial end. The chord to the next prescribed side pairs
  successive points in that order. The three boundary intervals
  between paired points are disjoint, cutting off B, C and D,E,A
  in one hand and the reversed arcs in the other. The chords lie in
  open tile interiors except at their distinct ends. Each crossing
  point belongs to precisely two incident chords with opposite
  incoming and outgoing roles because the opposite sides coincide.
  Thus no tangency, branch, transverse self-crossing or shared
  subarc arises, even on a return to the same tile through another
  passage. A repeated point closes the cycle, since the successor
  and predecessor are unique. Otherwise each orbit is injective.
* I checked the signed angles before summation. The normal goes
  from inward to outward while the clockwise tangent turns by
  minus the exterior sum S, so its increment modulo 2 is 1−S.
  The three S values are 1−b, 1−c and b+c. In each case 0 < 1−S < 1.
  Each unit chord direction has strictly positive dot product with
  both corresponding directed crossing normals by strict support
  away from the contact side. Consequently inserting the chord
  direction between the two normals adds two principal changes
  each of magnitude below 1/2. Their sum lies strictly between
  −1 and 1 and must equal 1−S. Likewise at a seam, inserting
  the common crossing normal between neighboring chords gives the
  principal bend. On a closed circuit this proves exact equality
  of the two sums, with no possible missed multiple of 2. On an
  open segment chain the two end errors total less than 1 in
  absolute value.
* An injective orbit could in principle spiral. For a finite
  n-segment portion p(t) with unit time per segment, the secant
  p(t)−p(s) never vanishes in the convex domain 0 ≤ s < t ≤ n.
  Its direction lifts continuously there. Along t=s+1 successive
  direction vectors interpolate as convex combinations of
  nonzero consecutive segment vectors. They cannot be antiparallel,
  by the common normal test, so the lifted change is precisely the
  ordinary turn. Along the alternative route via (0,n) each leg
  moves just one endpoint. A segment meeting the radius-r disk
  about the fixed endpoint contributes at most 1 in absolute
  angular units, even if it approaches the endpoint arbitrarily
  closely. Its tile lies in the disk enlarged by one diameter.
  Packing bounds the number of such segments by O(r²) for r ≥ 1,
  since a tile supplies at most three passages. The other angular
  changes sum in magnitude to O(n/r) by integrating speed divided
  by distance. The bound at r=n^(1/3) contradicts the linear
  lower bound n min(b,c,1−b−c)−1. Every orbit closes. A simple
  closed polygon has signed turn ±2, and the normal sum forces +2.

## Attempts to break the circuit calculation

For α=1−b−c, an R chord has turn α. Its CD end always connects
to another R at the D end. At AB each port keeps the same physical
endpoint on the left across the seam. A mirror preserves A and
connects R directly to R. A half-turn sends A to B and follows the
consecutive B sectors until the next B-to-A switch, always keeping
the same physical vertex on the left. The two A points at the ends
of this passage therefore coincide. Both travel directions at a
half-turn contact are represented, so both flanking fans are tested.
This conclusion uses port incidence and does not require the circuit
to be the full boundary of a tile cluster.

Thus a circuit containing R has 2k such chords paired at CD and k
AB connections, each direct or through 2m B's. No C chord intervenes.
Its turn is 2kα+2Mb for M the sum of those m's, giving kα+Mb=1.
I tested a single positive connection, including k=1. Delete the
connection and begin at the now free AB ray. Each of the remaining
successive mirror contacts fixes O, the intersection of the model
lines BA and CD. Strict support puts A and D strictly between O and
the respective base endpoints. In polar coordinates about O, write
the first AB and CD directions as 0 and α, choosing the sign of the
angular coordinate to suit the hand. Reflecting successively extends
the ray list to 2α,3α,...,2kα by the reflection formula, with the
last ray an AB ray. Since 0 < 2kα=2−2Mb < 2, the extreme rays are
distinct and meet only at O, even if opposite. The required common
A is away from O, an impossibility.

Whenever a positive connection occurs there are therefore at least
two, whence k,M ≥ 2. Positivity of α,b and c ≤ 1/2 give
1=kα+Mb ≥ 2(1−c) ≥ 1. This forces k=M=2, c=1/2 and each positive
m=1. Different circuits cannot support different positive fan sizes.

## Defects, repairs and limits

No defects found or repairs required. For the combined consequence,
a supplement permits a periodic singleton. Without a supplement the
outer two sums cannot both be low, since a+b+c+d > 2. Thus the case
of two low sums reduces by reversal to this lemma and has c+d > 1,
as needed for the fixed fan argument. The other cases are covered
by the outer sides lemma. There is no outstanding uncertainty within
this scope. The proof assumes a whole-edge witness with the prescribed
matches and does not establish such a witness for general pairs.
