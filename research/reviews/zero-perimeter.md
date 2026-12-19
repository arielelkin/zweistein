# Independent review of zero-perimeter assignments

18 December 2026. **Verdict valid.** The [draft](../lemmas/zero-perimeter.md)
uses d ≥ 5 throughout the exceptional-set and mixed-walk arguments.
I checked the analytic proof under that reading. No repair required.

## Claims and assumptions

For a tileable pair of genuine convex polygons with neither admitting
a singleton tiling, the space U of rational-linear assignments on the
joint length span closing both vector lists with both assigned perimeters
zero has exactly four cyclic sign changes on each nonvanishing restriction,
after zero deletion. Each restriction has rank at most two. If the
dimension d before the two perimeter constraints is at least five,
each type admits a nonzero assignment vanishing on the other.

For this latter case I checked simultaneous generic equality, the turn
and rank bounds on retained walks, and rank and change bounds on retained
blocks. The exceptions cost O(R) walk incidences and O(R) block vertices
in a square of side R. With a rank-two pentagon A, a retained mixed
walk requires consecutive surviving B slots on the common line with
opposite scalar signs relative to a generator.

## Attempts to invalidate the proof

The [area pencil](../lemmas/periodic-area-pencil.md) supplies only
the definition of W. No period is assumed. The finite bank condition in
[block sign variation](../lemmas/block-sign-variation.md) follows by
applying a single rational-linear map to the equality of physical bank
sums, without applying it to offsets. Both species have quadratic lower
counts uniformly in position. Otherwise absence from arbitrarily large
disks would be possible, since a fixed meeting radius gives quadratic
counts by separated disk packing with a diameter margin. Translating
such empty disks and using [placement compactness](../lemmas/unrestricted-one-to-two-periods.md)
gives the forbidden singleton tiling. The diameter and minimum area
bounds ensure bounded indices in each fixed window in this extraction.

I tested sparse restrictions and transitions straddling the angular
origin. Genuine convexity gives distinct cyclic directions. Each open
arc between consecutive surviving directions across a sign change
admits one simple root, and an even product of the half-angle factors
is periodic with no other zeros modulo a turn. Zero changes use the
constant one. The signed dot product with the assigned list would be
strictly positive after the global sign choice. Closure and zero sum
forbid this at degree one. Thus no other active species has negative
excess to offset six changes in the block inequality. At restriction
rank three or more, killing the two second moments **in the restriction
image** still leaves a nonzero list. Degree two now contradicts four
changes. Joint evaluation is injective, so each projection has a
nontrivial kernel when dim U ≥ 3, giving the asserted supported vectors.
For rank two on five slots, any dependent pair can be killed together
inside the restriction image, leaving too few entries. Killing one
instead leaves opposite signs at its two neighbors. Either sign can be
restored by perturbation, and a finite union of proper slot kernels
cannot cover either open choice.

I checked the graph count with bridges, repeated vertices, flips and
disconnected components. Contracted intervals lie strictly within block
interiors. A transverse block can end there but cannot pass through a
straight tile sector. The plane rotation at a tile is the physical
order even for reflected copies. Exceptional blocks each meet a diameter
collar of the square and can be charged to distinct native sides there.
The componentwise walk count f = e − t − m + 2h counts both bridge
traversals. Each walk has positive tile turn. Normal transport makes
Δ/π integral and congruent modulo two to its opposite-bank transitions.
Bank multiplication toggles just those comparisons, so unchanged count
has that same parity on the even walk.

Writing C for total block changes, walk excess sums to
2e − 4t − C − 2f + 2t = 2m − 4h − C. Complete finite block excess plus
exceptional block changes sum to C − 2(m − E). This verifies the budget
including the sign of 4h. Generic patterns share one graph and fixed
bank signs. Their number is bounded by the prototype sign choices.
The union of positive-excess walks therefore costs O(R) walks. Even
on this union the sum of excesses for any fixed representative is
O(R), and each walk has Δ/π at most two plus that excess. The minimum
positive tile turn bounds the total number of tile gaps, hence both
kinds of gaps with multiplicity. There is no analogous bound here for
incidences on discarded blocks.

Along a walk, requiring change propagates the original sign uniquely,
negating it except at opposite-bank block gaps. Three independent
occurrences permit violation of propagation on two disjoint successive
arcs, including when other edges repeat. Strict sign choices survive
generic perturbation. Two independent occurrences already contradict
zero agreements. At a block, four affinely independent cumulative
points in cyclic order admit alternating heights. Their differences
are signed arc sums even across the cut since the total is zero.
Strict alternating sums force alternating witnesses on disjoint arcs,
contradicting two changes.

Finally every occurrence participates in a tile gap. A pentagon gap
spans its plane and can agree for some generic assignment. The other
species intersects this plane in dimension at most one since together
they span at least three. A B gap on the walk must use that line, and
positive multiples would give a second agreement. These are tile signs,
with no bank factor. This excludes the potential sign reversal error.

## Defects, repairs and uncertainty

No mathematical defect found and no repair made. Restating d ≥ 5 in
the final subsection would clarify scope. Nongeneric assignments need
the zero-deleted graph for the first claim. The simultaneous walk count
only concerns generic assignments. The lemma alone gives no control
of exceptional face areas or of hidden contacts on deleted sides.
No computation or novelty claim enters this verdict.
