# The rank-four Cairo exception with an arbitrary partner

18 December 2026. **Charge argument. [Independent project review](../reviews/cairo-bank-basis-fresh-2026-12-18.md) passed.**

## Statement

Let A be a convex pentagon whose consecutive angles a,b,c,d,e are
120,120,90,120,90 degrees and whose corresponding outgoing lengths
are x,y,w,z,x. Suppose x,y,w,z are rationally independent. Let B
be any convex n-gon with n ≥ 6 genuine sides. Assume the joint side
length rank is at least nine and neither shape tiles alone. Then
the pair cannot tile the plane. Both hands and all partial contacts
are allowed. No restriction is imposed on the B length relations.

Together with [the rank-four argument](bank-basis-rank-four.md) this
excludes every rank-four pentagon under the same general hypotheses.
The proof uses the [basis endpoint accounts](bank-basis-endpoints.md)
and the [pentagon fault budget](pentagon-fault-budget.md). It adapts
the ddd swap from the latter. The new step distributes the two
credits for a matched B side according to the **far** A endpoint.

## Assigning the credits

In a hypothetical tiling, mark b' ≥ 5 slots on B forming a rational
basis of the joint span modulo A. The marked lengths and x,y,w,z
are independent. Give each unmarked B side two credits. Use the
following costs, with k native corners and m unequal length comparisons
between consecutive native corners, ignoring any straight sector.

* A full star has cost m+3k−10.
* A T star has cost m+3(k−2).
* A mismatched block, split at all simultaneous bank endpoints,
  gets one increment per interior T and loses one per finite end.
  Write t for the number of interior T's of a finite block, giving
  cost t−2. Equal whole-side pairs need no block account.

Deduct weights (−1,−1,0,2,0)/3 on A corners a,b,c,d,e respectively.
B weights are zero. With N_B copies of B in a square of side R, the
sum of all costs and credits is

    [−2(n−5)+2(n−b')] N_B + O(R) ≤ O(R).

Indeed the corner weights sum to zero, the m's cancel against end
deductions, and a face with j sides contributes 3j−5(j−2) by
incidences and angle sums. Boundary errors allow a bounded collar.

Allocate both credits for each unmarked B side exactly once.

* In a mismatched block, assign both to the block.
* On a whole match against w or z **of A**, assign 4/3 at the
  endpoint with d and 2/3 at the other endpoint with c or e.
* On any other whole match assign one at either end.

Every A-to-B match uses an unmarked B side. The two endpoints of a
matched side always belong to stars. In particular a T may receive
a matched credit on a spoke while supplying a residual payment to
the block through its straight sector.

## Star payments

A T with k ≥ 3 has at most one d and leaves at least two units.
A T with k=2 and two A corners has only right corners and leaves m.
Two B corners need no weight. In the mixed case a right A corner
leaves at least 2/3, and leaves at least one if its spoke is x or y.
A d leaves at least 1/3, since a match on its spoke brings 4/3.
These lower bounds include the credits at the T itself. In particular
a T reached along w or z from d with a B corner next on its bank
leaves at least one. Its right A corner has spoke x or y if k=2.

A full star of k ≥ 4 has at most two d's and covers its weights.
At a trivalent full star of A alone, the three corners are all 120.
With no d they cover even the cost −1. With one or two d's, but
not three, both comparisons to the other A labels are mismatches,
since w,z are disjoint from x,y. The cost m−1 ≥ 1 suffices.
With three d's, m is odd by parity of the three w incidences.
If m=3 the cost suffices. If m=1 place a **large request of two**
on the unique w,z mismatch.

A pure B trivalent star with m=0 needs one credit. If all sides
there were marked the three corners would form a closed walk of
length three in the paths or n-cycle of consecutive marked slots,
impossible. An unmarked B side on a B-to-B match supplies one.
Other pure B stars require no payment.

For a mixed trivalent star consider the number of d's.

* With none, m=0 needs at most one, and has two A-to-B matches
  each paying at least 2/3. Other m suffice already.
* With one, m=0 needs at most 5/3. There are two A-to-B matches.
  At least one meets d, since at most one other A corner is present,
  giving 4/3 there and at least 2/3 on the other. With m=1 at least
  one A-to-B match pays the required 2/3. Larger m suffice.
* With two, a zero-mismatch star needs 7/3. Both A-to-B matches
  at d pay 4/3 each. With m=1 one such match pays 4/3 as required.
  With m=2 a single match at d also suffices if it is A-to-B.
  Otherwise place a **small request of 1/6 on each** of the two
  B-to-A mismatches. The cost one plus 1/3 covers 4/3.
  With m=3 the cost suffices directly.

## A third kind of request

In a two-against-two exchange w,z against z,w consisting of A sides
and starting at a large request, each interior T joins right corners
c,e. Indeed its first side ends at a right corner, and its next side
cannot begin at d. There is no room for extra corners. Each T has
a mismatched x,y spoke. In addition to spending its star cost of one
on the exchange, ask for **one auxiliary unit** from the block starting
on that spoke. Thus this exchange has four units for its two ends.
Requests on these spokes occur at T's, disjoint from either kind of
trivalent request. No further auxiliary requests are used. In
particular, the two sides at an auxiliary end are A sides x,y
beginning at e,c and ending at a,b respectively.

## Paying blocks without unmarked B sides

For any t ≥ 6 or an unbounded block the nearest three T increments
per finite end cover the deduction and any request. This uses no
T star costs. For smaller t, if the block contains only A and marked
B sides, the two banks have identical multisets by independence.
Thus t=2 or 4.

For t=2 two different labels exchange. A large end forces the A-only
exchange already funded. An auxiliary end is impossible since x,y
would be A sides and a,b cannot share a T with any A corner. If there
is a small request the labels are one A and one marked B. Each T
has these two species on its bank and leaves at least 1/3, sufficient
even for two small ends.

For t=4 the block pays two in total, sufficient unless there is
a large request. In that case both banks contain w,z and have
three sides each. Follow either bank from the large end. The first
side ends at a right corner. If the second side is B the T supplies
at least one as proved above. If it is A its starting angle must be
right and the T has just two corners. An equal spoke would repeat
the same right corner since c and e have disjoint labels. This
repeats the first side, ending at d. The third side must then be
the other of w,z on A, impossible at a T containing d. Hence the
spoke is unequal and the T supplies one. These two first T's
together with the block cost cover even two large requests.

## Paying blocks containing unmarked B sides

Write u ≥ 1 for the number of unmarked B sides in the block. The
available cost before T star payments is t−2+2u ≥ t. Thus t ≥ 4
is settled. If u ≥ 2 only t=1 could give less than four, and
two large ends are impossible at t=1 since the single side on one
bank cannot start and end at d. The same observation applies to
any bank with just one side when both ends are large.

* At t=3 only two large requests would need extra payment. Each
  bank then has at least two sides. With five sides total the
  unmarked B side must be the middle of the three-side bank.
  The first T there joins an A right corner to B and supplies
  at least one.
* At t=2 only a large request together with a positive request at
  the other end needs extra payment. If the banks have one and
  three sides, the single side starts at d and ends at a right
  corner on w or z. That end cannot carry a large or small request,
  each of which requires d on the A side of the mismatch, or an
  auxiliary request on x,y. With two sides per bank the unmarked
  B side is second from the large end on its bank. The T there
  supplies at least one as above. The far end includes B and
  hence can have at most a small request.
* At t=1 a large request uses the single A side on one bank and
  the first A side on the other. The unmarked B side is second
  on the latter, so the T supplies one. The far end has an A
  right corner and a B corner and cannot request anything. With
  no large request, both ends together need at most one. Indeed
  a single auxiliary end would force the long A side to finish
  at a or b opposite B, precluding even a small request. Two
  small requests cost only 1/3.

All transfers use disjoint accounts. In particular a T supplies its
residual star cost only to the block on its straight line. Passing
an auxiliary payment through that T uses only the other block's
available funding. These auxiliary payments go only to the indicated
A-only exchanges, whose own endpoints on w,z cannot be auxiliary.

## Limit and scope

The transfers have bounded range. All T increments beyond the
nearest three from either finite end survive. The window bound gives
O(R) such deep T's, so the [bounded-block argument](bank-basis-endpoints.md#passing-to-bounded-blocks)
gives a limiting tiling with at most six T's per block. Every closed
rational-linear change of lengths then gives bounded planarized
increments. The [area obstruction](area-signature-obstruction.md)
bounds their dimension by four, whereas the joint rank minus four
closure equations gives at least five. This contradiction proves
the statement.

The proof needs no computation or restriction on the angles of B.
An [exact resonant packing](../searches/cairo-resonant-seam.md) realizes
an entire line with independently switching banks and no common
endpoint, yet admits no plane extension. It does not cover dependencies among x,y,w,z or give
an unrestricted bound for lower-rank pentagons. No novelty claim.
