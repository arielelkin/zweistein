# A rational basis and the two ends of each remaining side

18 December 2026. **[Independently reviewed](../reviews/bank-basis-independent.md).**

## Statement

Let A be a convex pentagon and B a convex n-gon with n ≥ 6, using
genuine sides. Neither tiles the plane alone. Suppose their combined
native lengths have rational rank q ≥ 9. Use arbitrary reflected or
direct isometries, with no contact restrictions.

**Theorem.** If the five lengths of A are rationally independent,
the pair cannot tile the plane. More generally the same exclusion
holds if A passes the following two tests.

1. No three corners of A, allowing repetitions and either order of
   their two incident lengths, give a closed walk on length labels
   with angles summing to 360 degrees. A corner is an undirected edge
   joining its labels, possibly a loop.
2. There is no equality X=Y+Z of A lengths, repetitions allowed,
   with corners incident to Y,Z respectively whose other incident
   lengths agree and whose angles sum to 180 degrees.

Both tests concern occurrences of the pentagon only. They are
sufficient filters, with no necessity claim when a test fails.
The proof uses the [shared-span corollary](bank-length-deformation.md)
and [pentagon budget](pentagon-fault-budget.md).

## Accounting

A full star has k native corners filling 360 degrees. At a T there
are k native corners filling 180 and a straight sector. Let m count
unequal side lengths compared across the rays between consecutive
native corners, ignoring the straight sector. Split a straight
boundary run at all simultaneous endpoints on its two ordered banks
of whole sides. A block which starts with an unequal comparison has
the same at its other end if finite. All its internal vertices are
T's. Each T belongs to the interior of just one such block on the
line of its straight sector.

Give a full star cost m+3k−10 and a T cost m+3(k−2). In a separate
block account add one per T and subtract one per unequal end comparison.
In a square of side R, if N_B counts B tiles by centroids, the sum is

    −2(n−5) N_B + O(R).

Indeed the m terms cancel. Writing F and H for the full stars and T's,
the remainder is 3Σk−10F−5H. Each polygon of j sides contributes j
to Σk and j−2 to 2F+H by the angle sums. Boundary errors are O(R)
by bounded diameter and positive area.

Negative terms can occur in just two ways.

* A full trivalent star with m=0 costs −1. Its corner walk is closed,
  so it includes a B corner by test 1.
* A finite block with exactly one interior T costs −1. It pairs
  X with Y,Z for X=Y+Z. If all three sides are A, the T supplies
  at least one unit of star cost, since k ≥ 3 suffices and k=2 with
  m=0 is prohibited by test 2. Thus only blocks involving a B side
  still need payment.

All other mismatched blocks can use the nearest T increment at each
finite end to pay their deductions, leaving one unused unit at each
T farther than one place from both ends. Include absent ends at
infinite distance. The T *star* cost and the T *increment* are
separate. No payment above uses an increment twice.

## Which B slots can be charged?

Choose b indexed B sides whose lengths are a rational basis of the
joint span modulo the span of A. Mark these slots on every B.
Here b=q−rank(A) ≥ 4. Their lengths are distinct, and none is an A
length. Call the other h=n−b slots unmarked. There is at least one
unmarked slot whose length differs from every marked one. Otherwise
all B lengths would lie in the span of the marked ones, so the two
species spans would have zero intersection, contrary to the
shared-span corollary.

Every still unpaid one-T block uses an unmarked B side. Otherwise
the equality X=Y+Z, reduced modulo the A span, would be a relation
on the marked lengths. Cancellation of all B terms is impossible,
since equality of the sole positive term with one negative term
leaves a strictly positive length. Charge one unit to **one** such
unmarked side, dividing the charge equally between its two ends.
Neither endpoint can occur in a full matched trivalent star. On
the long side of this block both endpoints are mismatched. On a
short side one endpoint is mismatched and the other is a T.

Each unpaid trivalent star includes at least one incidence of an
unmarked B side endpoint. Otherwise its three-step walk would lie
entirely in the A graph or entirely in the graph on marked B slots,
since their labels are disjoint. The latter is a union of paths
of consecutive marked slots in the B cycle. It admits no closed
three-step walk. Divide the unit charge equally among all the
unmarked endpoint incidences of this star. These incidences count
both sides of a B corner if both slots are unmarked.

Thus each B tile receives at most 2h units of charge. When b ≥ 5
this is at most 2(n−5), as required. This already settles every
case in the theorem except b=4. In that case q=9 and the five A
lengths are independent. In particular both stated tests hold.

## Saving two units when b=4

Call an unmarked endpoint eligible if it can be the *only* unmarked
incidence at a matched trivalent star. Every other endpoint is
charged at most one half, including on a one-T block. Eligibility
of an endpoint of an unmarked slot X implies that its neighboring
slot P there is marked. The two remaining corners of the walk
must trace a two-step path from P to the label of X using only
marked B slots, since P is disjoint from all A labels. Thus X
repeats a marked slot X′. In particular the unmarked slot known
to differ from every marked label saves one unit over the bound
of two.

If both ends of X are eligible, its neighbors P,Q are distinct
marked slots. Along the B cycle with X removed, the marked slots
form paths, and P,Q are endpoints of these paths. Each has a
two-step walk to X′. A backtrack would require X′ to be that
endpoint itself. In that case the other endpoint must be distance
two from it in the remaining path. The path connecting P to Q after
removing X has n−2 steps, so this is impossible for n ≥ 6.
Otherwise both walks are simple, with P,Q in the same path and
X′ two steps inward from either end. This forces n−2=4.

Consequently for n ≥ 7 each of the other h−1 unmarked slots saves
at least half a unit. The total saving is at least

    1+(h−1)/2 ≥ 2

since h=n−4 ≥ 3. This gives charge at most 2h−2=2(n−5) per B.

For n=6 there are two unmarked slots. If neither repeats a marked
label, both save one unit. Otherwise exactly one, X, repeats X′.
Write U for the other. If X has even one eligible endpoint with
a simple two-step path, X is three steps from X′. The three
consecutive angles between those sides sum to 360 by the star,
so their turns sum to 180. Equal antiparallel opposite sides
give a [two-face periodic B tiling](branching-hexagon-new-chirality-collapse.md#direct-periodic-witness-from-equal-parallel-opposite-sides),
contrary to hypothesis.

The sole remaining possibility of eligibility is a backtrack,
so X and X′ are adjacent. Any unpaid one-T block must contain U,
since all B slots except U have marked lengths. Charge that side,
giving at most one per B. To count the trivalent stars, the B
label graph is a five-cycle with a single loop at the repeated
label. It meets the simple A five-cycle in at most one label,
namely U if shared. Deleting the loop leaves a graph without any
closed three-step walk. Every unpaid trivalent star therefore
uses a copy of the unique B corner between X and X′, giving at
most one per B. Together these charges are at most two per B,
as required also in this case.

## Passing to bounded blocks

All charges use individual sides, stars or one-T blocks, and have
uniformly bounded range. The earlier total and the bound of 2(n−5)
in charges per B now show that the unused T increments farther
than one place from both ends have count O(R). There are arbitrarily
large disks free of such T's by averaging. A block with three or
more internal T's has such a T within uniformly bounded distance
of every point of the block, since the spacing of consecutive
breakpoints is at most a tile diameter. This includes rays and lines.
Passing to a translated limit gives a tiling with bounded blocks,
by the [reviewed limiting argument](../reviews/pentagon-fault-budget-independent.md).
A positive side contact survives locally in the approximating tilings
and the bounded whole-side lists covering it pass to a subsequence.
Extra simultaneous endpoints can only split these lists.

For completeness, on each bounded block any rational-linear change
of the native lengths assigns coordinates by summing along both
banks from one end. These agree at the other end. Thus all closed
assignments have uniformly bounded increments on the subdivided
sides. Both species are relatively dense by no singleton tiling.
The [area obstruction](area-signature-obstruction.md), §§2–4, gives
dimension at most four for the space of closed assignments. Its
dimension is at least q−4 ≥ 5, a contradiction.

When the five lengths are independent the A graph is a simple
five-cycle and no additive equality of the second kind holds.
The proof needs no perturbation or fixed bound on n. It leaves
open the general case where A itself supplies a zero-mismatch
trivalent star or a one-T block with a zero-cost T. It does not
assume those local configurations extend to a tiling.
