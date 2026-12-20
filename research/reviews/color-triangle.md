# Independent review of two distinct sharp gaps

19 December 2026. **Verdict — valid** for the [conditional periodic alternative](../lemmas/color-triangle.md).

## Claim and hypotheses checked

Two genuine convex polygon species have three indexed maximal sides
each, with directed headings spaced by 120° in boundary order. The
only consecutive pair among these is 01 on one species and 02 on the
other. A tiling matches each selected side whole to the same label,
allowing both species and both hands. The unmarked shapes admit a
tiling with a nonzero translation. I allowed unequal lengths at a
given label between species, symmetry of a prototype, omission of a
species, and arbitrary subdivisions of unselected sides. Each copy
keeps its indexing through all limits.

## Attempts to lose the array or its physical realization

The [component proof](../lemmas/heading-contact-connectivity.md#connectivity)
extends to these different species. On either hand in positive
physical traversal, the three increments are unit vectors in cyclic
order with turns of 120°. Each active tile thus contributes signed
area √3/4 and boundary image length three. Whole matched sides share
both endpoints and have opposite increments. Unselected fragments
carry zero. The [closed-group argument](../lemmas/closed-side-groups.md)
uses only these bounds, the uniform Lipschitz bound from finitely
many tile models and the constancy on inactive tiles. Two disjoint
components would give vanishing mixed minors almost
everywhere on the original tiles, hence zero distributionally in
simultaneous rescaled limits, contrary to almost everywhere
invertibility of both limiting derivatives.

In the [square count](../lemmas/three-nonparallel.md#obtaining-a-plane-of-triangles),
complete walks use distinct directed incidences even at a repeated
vertex. Each length is a multiple of six by consistent turning about
the common developed corner. With V centroids and C complete walks,
3V−6C counts unused corners plus the sum of excess lengths. Euler's
formula component by component makes this O(perimeter), since all
clipped components reach the boundary collar. Walks longer than six
use at most twice their excess. Thus arbitrarily large clean disks
exist. Whole indexed matches and six-step returns persist in a
placement limit by bounded diameters and uniform centroid separation.
The developed equilateral surface has full vertex links and finite
metric stars of uniformly positive exit distance. Its complete local
isometry onto the simply connected plane gives a single array.

I checked the [disk realization](../lemmas/heading-array-realization.md)
without a row assumption. The cyclic orders fix the empty side of
each simple six-cycle. Connectivity and infinitude force it to be the
bounded side, and every tile supplies sectors since every tile has
three spokes. An oriented list specifies species and ordered slots,
so even symmetric copies have a consistent chosen hand. Across a
dual edge the two endpoint tiles and their hands fix both spokes and
the angle at their joint. This also enforces equality of the actual
matched lengths. Three sectors around a centroid reassemble the same
indexed copy. Gluing observed disks gives a flat plane by completeness
of the finite metric stars and simple connectivity. A nontrivial
oriented array translation acts freely there, hence becomes a
nonzero physical translation. No compatibility of unselected contacts
between different disks is needed.

## Degenerate faces and arc lengths

The gap union misses the face boundary, which consists of interior
spokes and whole-match midpoints. A cycle of gaps would trap a
point interior to a sector, which has a path within that sector to a
spoke away from the gaps. Subdivision retains a finite tree even at
partial contacts. Each open edge sees two sectors. At a leaf the
walk has to reverse, impossible within a simple positive gap or
between consecutive positive gaps whose tiles already share a
maximal selected side. Hence a leaf costs a sharp. The point tree
costs six. This validates the auxiliary lower bound independently of
the sharp labels.

One sharp per triangle gives only O(N) excess sharps in an N by N
array box, by the two triangles per lattice cell and a bounded collar.
This also rules out uniformly present zero-sharp tiles when all others
have at most one. A clean limit has two leaves, each with a single
sharp. Along a path an interior reversal would traverse one edge
twice before reaching the other leaf and leave no return traversal.
The two banks therefore run from leaf to leaf. Exactly three sectors
reach each leaf, since every positive gap touching it must end there
and a third tile cannot touch the interior of a whole match.

With opposite zero rays, the unequal-sign case has the single Q
opposed by P,Q,P. The two P arcs have distinct remaining labels by
the intervening rainbow triangle, hence distinct species. Each lies
in a common support with the single Q tile, so both species have
straight P and the Q lengths differ by the sum of the P lengths.
At a turn the two inner sharps would be adjacent, leaving only
the default and the two choices of one inner sharp. In the latter
cases the single P has endpoint angles each strictly above 120°
since the opposite native endpoint angles are strictly below 180°.
A single straight side there would have endpoint angles summing to
240°. Thus the two types of exceptional behavior cannot coexist.
Equal P lengths cause no exception to this argument.

## Turns, reversed directions and strip repetition

Each zero edge takes one sharp at each end in opposite triangles,
preserving its counterclockwise sign. The two zero rays at each
vertex cannot be consecutive. For rays 0 and 2 at a turn, moving
along ray 1 makes rays 3,4,5 nonzero at the next vertex. Moving
backward forces rays 0 and 2 there by the two triangles incident
to ray 4. Thus the whole line has the same turn direction. Distinct
lattice directions intersect integrally because each pair of basic
edge directions forms a lattice basis. All turn lines are parallel.
Propagation across a straight line preserves the lean, so the
chain indexing transports by one displacement per strip. The
nonzero diagonal in each quadrilateral forces the same base label
on both seams.

In the forward indexing let k be the backward base label and h the
forward one. For each of the two Q triangles its zero edge starts at
the preceding vertex. If that triangle is sharp there its remaining
label is the complement of k, otherwise it is k. This counts zero
or one complemented contribution according to the preceding bit,
independently of which side is exceptional. The default requires
the Q sum to equal twice the P length indexed by h. An exception
requires that P length minus the P length indexed by the complement
of k. Positivity distinguishes them even with coincident numerical
lengths. Hence two sequences agreeing at one position agree forward.
Three distinct whole sequences would violate this at a position
before a chosen discrepancy for each pair.

Reversing the forward indexing reverses the order of the common
base sequence identically on every line of that direction. There
are therefore at most four possible pointwise sign multipliers
in the fixed chain indexing. Their products give at most sixteen
choices from one initial strip. Straight vertices preserve signs
in this case. With defaults only, the strips incident to turn lines
already have prescribed signs regardless of intervening changes.
A repeated strip with the same lean gives an oriented repeat since
the displacement transports every chain together. Each join retains
an observed adjacent pair of strips. Finitely many turn lines can
be removed by translation to a half-plane free of turns followed
by an array limit.

## Straight-chain propagation

For horizontal zero edges, the positive sign puts the sharp on
the right of the upper Q base and the left of the lower Q base.
The corresponding oblique edges have direction 60° modulo 180°
in their respective strips. Thus the encoded Q species signs are
h_j z(i−1,j+1) and h_{j−1} z(i,j−1). A positive right edge and
negative left edge isolate the upper Q, forcing it to be the longer
one. Reversal isolates the lower Q. Equal signs require equal Q
species once a change occurs anywhere, since the sum of two positive
P lengths exceeds their absolute difference. This checks both signs
of the difference equation.

Multiplication by H_j with H_{j+1}=h_j H_j makes the vertical sum
Z(i,j)+Z(i,j−1) invariant under (−1,1). A nonzero sum on one
diagonal forces both adjacent diagonals of entries individually
constant. Knowing one constant diagonal and the sums determines
the next in either direction. If all sums vanish, vertical signs
alternate independently by column. In both forms the four required
positions actually use at most two consecutive letters of the binary
sequence. Repeating a closed portion of the length-four overlap walk
therefore suffices, even at the join. A horizontal shift in the
same row preserves both h labels and all H factors. Each resulting
six-sector list is observed, with its orientation intact.

## Defects, repairs and limits

No mathematical repair required. The opening array description
should be read for the translation limit explicitly taken in the
proof. The square count alone gives no assertion about every walk
in the initial witness. No uncertainty remains for the stated
implication. The existence of such indexed whole matches for
general pairs remains outside its scope. This review uses no
computational evidence.
