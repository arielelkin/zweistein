# Rank six with two disjoint supplementary pairs

**Original verdict — unresolved** for the [separated](../lemmas/rank-six-separated-supplementary.md)
and **valid** for the [adjacent](../lemmas/rank-six-adjacent-supplementary.md) arguments.
The conclusion is conditional on a plane tiling by genuine pentagons
of joint angle rank six with neither singleton tileable and the stated
minimum four-row mixed support with disjoint half-weight supports.
The periodic witness has at most eight native faces per translation cell.
No metric existence, smaller support, pure row or overlapping case follows.

## Attacks on the inventory and separated cases

* Rechecked the [support calculation](../lemmas/pentagon-angle-rank-six-mixed.md).
  The projected dimension is three. Preserving positivity of one specified
  unequal type suffices because the perturbation can increase its weight.
  If b<1 the lower bound 3−2b exceeds 2−b, so distinct rows cannot share
  a label. With b=1 and disjoint supports the reciprocal argument forces
  two unit rows and two half rows. Their minimum support sizes 3,3,2,2
  exhaust all slots. Half rows each have both species, so the two triples
  split as claimed. Five independent indicators including P exhaust H.
  The common species shift is integral even on a half row since the
  *undoubled* pair indicator is used. It cannot be nonzero at mass ≤2.
  In particular a half row can be witnessed by a doubled fan or a full
  vertex with two copies of each partner. Both cyclic orders in the
  latter split into fans. A cross cannot be its only witness.
* Tried allowing sporadic seam-free triples in the both-separated case.
  A cross would require mixed rays to agree after deleting one A per P
  list and one B per Q list. This forces AA and BB on the same pair,
  which has no seam. Hence every seam has one triple endpoint. Two seams
  there would share a sector with both arms used. More explicitly the
  two seam rays would each need a P and a Q, so at A both would have to
  use the sole Q sector and at B the sole P sector. Such a sector between
  X and Y is a potential issue, examined below.

## Defect and proposed repair, requiring independent review

The assertion of at most one seam lacks a justification. With P cyclically
X B Y A A and Q cyclically X A Y B B the middle Q sector at A can use
both its arms on X and Y seams. The remaining P plain ends can meet.
This challenges the local inference. No extending metric is asserted.

Handle a double seam first. By symmetry take it at A. Both seams are
mixed, so both meet the same Q sector, which lies between X and Y.
Thus Q has two AB lists and a plain BB. Take the two observed seams.

* If P has AB,AB, reverse-pair the plain AA and BB and both combined BB
  loops. At A the plain AA joins the two P labels while at B the plain BB
  joins the two Q labels and each combined loop joins P to a different Q.
* Otherwise write P cyclically X A0 Y B A1. The Y seam uses A0 and X
  uses A1. At that A the remaining plain A1-B faces A0-X. The latter is
  outside the seam since the only Q sector already uses its X arm.
  Hence it continues across the fan to Q's X-B arm, giving the required
  length equality. Pair that combined AB with the plain AB. Reverse-pair
  the Q plain BB and the combined Y loop. Again the Q sectors reached
  by X and Y at B are distinct, giving a cycle.

The initial repair suggestion overlooked odd parity at **both** colors
for the four-loop choice. The author's revised proof switches sheets
on the X seam, toggling A and the sheet offset of the combined X
loop at B. Thus the four-loop choice requires that special construction.
For the AB choice the two self-pairs are at B, so the ordinary parity
argument suffices. Separate independent review is required. This leaves
the original density step only in the absence of double seams. Then
perimeter-order exceptional sets suffice since all selections require
a uniformly bounded neighborhood. For a variable seam arm the opposite
species has a unique arm of that target, fixing length. When both pairs
can use both targets, a chosen X seam at A forces a Y seam on visiting
B via the unused X arm because that very X end cannot serve both roles.
Four AB ends are synchronized by traversing one pair, fixing the other
pair, with independent choices of seam labels at the two colors.

## Checks unaffected by the defect

With just P adjacent, I checked the possibilities for the P-P ray at a
cross. Two external arms force both Q lists BB. One forces one BB and
then the second via the direct seam. Two middle sides demand incompatible
plain ends or an unavailable X seam. In particular a Q arm extending
past M must terminate at B since its continuation across the breakpoint
is also Q. For the D and I types the Q arms used in a Q-Q contact
require distinct B labels. In the case with one AA and two AB plain
sides, the forced AB matching uses B1, so a direct Y seam must use B0.
This prevents using the same Q sector twice in a triangle. In the other
cases a unique AB matching or a single traversed AB pair suffices as
claimed. No density step is needed here.

For two adjacent pairs the original inventory suffices independently of
the separated matching proof. Tried arbitrary repeated middle sides on
a K1 bank. Exiting via the opposite species at the original index forces
a second K1 on that exit arm. Exiting on the same species at the other
index forces a K1 on the opposite arm there. Length strictly decreases
from the original arm to its exit. This excludes the alternating
dependencies in the two different-target lists. With AA,AB a K1 on
QY is impossible by its unique target B, and any K1 starting on PX
would require it at the first joint since Y cannot support K0. With
AA,BB each joint has to exit immediately since K0 is unavailable.
The two subdivided contacts then join distinct sectors of the repeated
species at each triple. For crosses without K1 an arm against a middle
would still require a final K1, so matching the arm targets at the
cross forces the indicated two cases. The AB,BA self-pairs both switch
sheets at the cross. For AA,BB unequal middle lengths cannot exit at
the shorter end. Without crosses, the priority dimer convention is
consistent since each tile has just one middle side. Combined sides
with K2 breakpoints can face either plain or combined sides. Six AB
ends permit pairing by length without adjacent pairs because multiplicity
two is forced at both ends and multiplicity four or six allows opposite
positions in cyclic order.

Finally, a direct seam and opposite-order bank gluing change the sheet
of exactly one combined side. Its endpoint offset cancels the odd
self-pair count among the five remaining sides. When an AB pair is
needed for parity correction there is one, except in the separated
all-loop case where two loops per color already give even parity.
Arclength subdivision gives flat interior links even at coincident
breaks. The orientation cover of a connected component gives the stated
bound. No further defect or repair found for the adjacent proof.
