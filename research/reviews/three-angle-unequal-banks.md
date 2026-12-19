# Review of the short bank signatures

18 December 2026. **Verdict valid** for cases 1, 7, 8 and 9 of
[unequal banks](../lemmas/three-angle-unequal-banks.md). No repair.
The case words and angle values stated there serve as hypotheses.
Dependencies are the straight block decomposition and periodic
transfer in [bank deformation](../lemmas/bank-length-deformation.md)
and the reduction from one to two periods cited in the draft.

I tried extra fan vertices, arbitrarily long blocks, staggered ends
and opposite hands. In case 1 the equation for a fan is 2x+6y+7z=10,
so z=0 and the stated choices exhaust it. In cases 7 through 9 it is
3x+4y+5z=7, giving only 01. The adjacent internal-side test applies
even if there are additional rays at the bank join, since the two
outside corners belong to different sectors of the same fan.
Only case 8 has two possible internal-side species. Its two-corner
fans force transverse contact starting at a simultaneous endpoint.
A mismatch of transverse lengths puts a 2 in a fan, impossible.
Four alternating internal sides suffice for both flanks of a single
11 side to be tested, independently of handedness.

I recomputed the headings by adding exterior turns, obtaining the two
lists given. On P the four other horizontal components are negative
with absolute cosines at least sin(π/14)>1/5 by the stated chord.
On Q the two positive off-base components are exactly the 12 sides
with coefficient sin(π/14)<1/4. The two negative ones have absolute
coefficient cos(2π/7)>1/2. Thus either 02 length is strictly below
2B+5A. Removing k alternating pairs on each bank leaves a positive
remainder strictly below 11(A+B), so pair counts differ by at most
ten. Cancelling the common pairs preserves nonempty lists, even
against a single side. At most 23 terms per bank remain. A stabilized
line without simultaneous endpoints repeats each indexed internal
slot equally often on both banks because of alternation, positivity
and a label-preserving lap. Unstabilized infinite blocks need no
constraints for ordinary existence. Reversibility uses signatures
in both directions, including after passage to a doubly periodic
witness. Finite algebraic sampling of linear closure, positivity and
the equalities and disequalities is sufficient. No decision of
the remaining representatives or classification of tilings follows.

## Case 6 extension

[Case 6](../lemmas/three-angle-case-six.md) has valid substantive
conclusions. An earlier intermediate separation claim of 3π/7 missed
the used y case, where v and u are separated by 2π/7. This was
reported and corrected in the draft. The dot product is positive
in both situations. The corrected bound can be cross-checked by
using the ordered headings −6,−3,0,3,6 in π/7 units.

I tested a transverse list with a terminal P leg instead of A and
another with repeated Q slots. The endpoint at 2 must be simultaneous,
so the entire transverse bank lies in the equation. Three Q entries
require two internal A entries. The leg estimate then forces the
other leg above 7A/5 by the difference bound, and in particular
u>7A/5 in the x,y case, contradicting y+s(x+z)=t(u+v) if all three
Q slots occur in that sum. Selecting two P-independent rows and
extending by a third preserves raw independence because the Q
projections have rank at least three. Restriction to closure cannot
lose rank since any dependence after P projection would be a scalar
multiple of a rational one and the rational Q annihilator is zero by
the three interior recurrence equations. The exceptional set uses
only six-term equations. Trimming a staggered bank loses at most
four entries plus an unpaired A, giving the claimed 45. This proves
the cutoff only on the indicated complement.

## Case 5 extension

[Case 5](../lemmas/three-angle-case-five.md) passes for the stated
complement. **Verdict valid.** No repair. I tested a transverse list
ending in the opposite leg, repeated-slot sums, unbalanced runs of
used sides and single exceptional indices on a lap.

In units of 36 degrees the only fan is 2+3. The projection bounds
follow from sin(36°)/sin(72°)=2 cos(72°), and positivity gives the
strict inequalities even at the limiting directions. A repeated
terminal leg would make the sum too large. A different terminal leg
following A likewise violates the difference bound. For consecutive
used slots, the intervening A contributes one of each indexed leg.
Opposite difference equations would sum to zero on P, inconsistent
with positive Q lengths, so the two independent P rows exist.
The irrational recurrence on Q and freeness on P suffice for rank
transfer just as in case 6.

If two indexed Q slots are used, all their neighbors are represented
in supports, even under reflection. In a two-dimensional span, two
linearly independent nonnegative rows of support size at most two
cannot have a third normalized point between them when their union
has size at least three. The two raw proportional possibilities at
a singleton support are excluded by unit P coefficients. When the
union has size three only two nonadjacent slots can be used, since a
third slot adds a neighbor. With singleton y, t(h−A)<g follows from
h−g<A and h>A. The additive g=h+y case gives exactly the permitted
three Q summands. Otherwise the used Q occurrences form a contiguous
run in the Q subsequence with each internal join contributing one
of each leg. A side presenting two h legs consumes the entire possible
imbalance, allowing at most one such side per bank. Cyclic repetition
excludes it on a stabilized line. After trimming the ends of a finite
bank the only possible unpaired entries in the alternating part are
up to two A slots and one exceptional Q slot, including short lists
with no used entry. Thus the remainder has at most seven terms and
the pair-count difference at most 27. The transfer uses both
directions of signature agreement. Exceptional sets are still open.
