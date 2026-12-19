# The last two separated metric exceptions

18 December 2026. [Independent review](../reviews/pentagon-extra-metric-separated.md) passed under the base result. No new
tiling or priority claim. Uses the [extra metric test](pentagon-extra-metric.md)
and adapts the swap argument of [flank swap](pentagon-flank-swap.md).

The conclusions of the extra metric test hold for both excluded row
3 supports at the **same cutoff 50000**. Together with the
[adjacent extension](pentagon-extra-metric-adjacent.md) this removes all
sign exceptions under the single mixed relation hypotheses.

## Forced half-fan

Read the cycles UaVbc, UdVef. By reversal and exchange of U and V
(also exchanging b,c and e,f) take the support U | ad. Normalize U
positive. Use the three tests

    U,b,e   +++
    V,c,f   ---
    a       ++-
    d       +-+

They have four cyclic changes and pass the short block test since
a,d are never both negative. The eligible interior bank slots are
b,e positive and c,f negative. Require the primary transverse block
ordinary and both far stars good as in the extra metric test.

Every such transverse block is a permutation block. Indeed both
starting signs are identical on each test, so masks of labels on
one bank increase by inclusion. In a nonpermutation block a,d must
occur on the same bank by their coefficient signs. Relative to either
+++ or --- their masks are incomparable. Hence all used masks are
empty, as follows for a permutation by disjointness across banks.
With unequal starts both far endpoints are therefore internal T's
and both far corners always change.

Consider two consecutive unmarked joins of interior states. Their
middle slot cannot be c or f. Such a slot uses its U flank at one
join. Its U far corner agrees on test 1, so a U/U match is forced,
but the opposite U far corner also agrees on test 1 (the other state
is c or f). For b or e, one join uses V, whose far corner agrees
somewhere. Thus V/V is forced. Repeating b or e would repeat its
agreeing far corner. Consequently b joins e there, giving a good
far star with aV and dV.

This star is a two-corner half-fan. In a full triple tests 2 and 3
are already used by dV and aV respectively. The third corner would
have to face a and d with signs (+,−) and (−,+) on tests 2,3,
so those two labels themselves would be adjacent, impossible.

## Neither opposite list works

At this half-fan require the block H containing a,d on one bank to
be ordinary, and the stars at their far ends on that bank to be good.
Read from a to d. Any extension before a must change signs at Ua on
both tests 1,2. Thus it starts next to a with a --- label. On test 2
the bank already has two internal changes (−,+,−), so the opposite
bank must be constant positive to avoid further internal or end
changes after bank multiplication. But the --- label lies outside
the support and must occur also on the opposite bank. Similarly any
extension beyond d contradicts tests 1,3. Hence this bank is exactly a,d.

In a permutation the opposite list must be d,a since the lengths are
distinct and there is no internal simultaneous endpoint. Otherwise it
must be a positive number of U's alone. Indeed no other label outside
the support can occur, and adding U requires strictly decreasing both
multiplicities from one by the support signs.

Require goodness also at the far end of the first side on this
opposite list (from the a end). In the swap case the first opposite
side d has a Ud corner at one of its ends. At the start it would meet
Ua, both agreeing on test 1. At the other end the unchanged bank gap
on test 1 prevents it. In the repeated U case the first U has a Ua
or Ud corner at one end. At the start the same contradiction applies.
At the other end it meets either another U with unchanged bank gap or
the terminal Ud of the original bank. Both again contradict test 1.

## Charging

Retain the primary requirements and add the H checks only after the
matched V/V join with good half-fan. Each additional failed block
is charged by the internal test-2 change a,d, identifying the half-fan
and unique transverse V ray back to the original join. With notation
of the extra metric test and three tests, D+X+2P ≤ 6B+O(R). The total
excess changes above six on small nonordinary blocks are also at most
6B+O(R). Hence failed H charges cost at most D+6P+6B+O(R).
Primary block charges cost at most 2(B+P)+O(R).

At a bad star of k corners each incident native side end can receive
one primary charge and one charge back along a or d to the half-fan.
For the opposite-list check it can also identify the first opposite
side, hence the H endpoint and its entire block. That endpoint has
only one possible source on its other bank, whose two sides a,d
were already established. This gives at most 6k charges per bad star,
thus at most 30X overall. Missing incidences are within a fixed collar
since the checks traverse only the V flank, a or d and one opposite
side. There is no charge proportional to the unknown number of U's.

Consequently m ≤ 8B+8P+D+30X+O(R) ≤ 188B+O(R). No two consecutive
interior joins survive unmarked. Thus total oversized and exceptional
incidences satisfy

    n ≤ 4(2B+D+X)+2m+O(R) ≤ 408B+O(R).

This suffices at the stated cutoff by the same clean limit and periodic
replication arguments. Relations supported inside one species and
higher-dimensional short relation spaces remain outside the conclusion.
