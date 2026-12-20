# Review of the alternating seam theorem

20 December 2026. **Verdict — valid** for the stated whole-edge witness.

## Claim and hypotheses

I checked [the roof theorem](../lemmas/equimix-roof.md). Each genuine
convex pentagon has two nonadjacent X sides, a base and a roof of two
edges. If some plane tiling pairs whole edges within those three groups,
the unmarked pair tiles doubly periodically. With both base sums
different from π there is a repeat using both shapes, at most twelve
tiles and the same three matching groups. Repetitions within the
lengths, equality between groups, independent reflections and changes
of species across every kind of contact are allowed.

## Geometric and angular attacks

I checked which parts of [the rows argument](../lemmas/pentagon-two-rail.md)
survive changing species. There are at least two Y rays at every
vertex by valence and separation of X slots. Counting the 3F Y sides
in a square counts the Y rays there up to perimeter error, since
each matched side has two endpoints and two contributing tiles.
Total angle gives 3F/2 vertices to the same accuracy. Nonnegative
excess therefore vanishes on arbitrarily large translated disks.
Fixing a central tile leaves finite choices within any fixed distance
by whole matching and area packing. The limit preserves native groups,
even if it loses a species.

With two Y rays each star has formal sum 2π using π for a roof
tip and π/2 otherwise. The disk turn formula excludes Y circles and
X chords back to the same Y line. Opposite intervals of a bank run
along one second Y line. They cannot reverse direction since their
shared X ends at a join with the two Y rays on opposite sides in
the circular order. Local finiteness makes the paths proper, and
separation orders the resulting strips. This part uses no species
condition. A change between bases and roofs would start two roofs
simultaneously, forcing two tips to fill a full star. Roof-only seams
have staggered tips because both banks partition the line into
two-edge intervals and the two parities cannot agree. Rows consequently
alternate between roofs up and bases up.

If a base sum is π the cited Type 1 sufficiency already applies.
Otherwise a repeated pair of labels on a base seam supplies a closed
walk. Summing its vertex equations counts both base ends of every
tile exactly once, forcing both signs of δ and both species. The
positive δ may be chosen as unit. In these units the two centered
base angles sum to −δ and the two centered roof angles sum to
(π−T) divided by the unit plus δ. Thus the roof triple equation
has the indicated sign. Its sum on a cycle cancels every centered
roof term. Both kinds of cycles force b to be the positive ratio
of P to Q counts, including multiplicity. There is no exceptional
irrational ratio left to sample.

## Independent finite enumeration

I audited and replayed [the original checker](../searches/equimix-roof.py).
Its row insertions keep previous pivot columns zero off the pivots.
Primitive normalization preserves the rational row space. With b last,
a row pivoting there is precisely a fixed b unless the affine system
is inconsistent. Spans containing a nonzero constant or fixing
nonpositive b cannot become feasible by extension. For any actual
angles the span of every true equation includes exactly the true
transition rows among the tested rows. Including additional spans
without geometric realizations does not invalidate this coverage.

[Separate check](equimix-roof.py), pinned Sage and Python, assertions
enabled, no solver, seed or timeout, run from the repository root

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/equimix-roof.py

I used all four roof angles and evaluated each homogeneous linear
form on the coordinate axes. Sage rational echelon forms enumerate
the spans of subsets of the 64 roof and 256 base equations. Testing
each row against a basis of the right kernel recovers the graphs.
I obtained 620 and 1,141 consistent positive-ratio-compatible spaces,
93 and 364 nonempty trimmed graphs and 3,526 equal-ratio pairs.
I used set partitions of the four X slots and of the four roof
halves independently, with both base equality choices. Testing
a base match at both ends of each transition gives the same
5,671 graph pairs after trimming. The same X partition is essential
to both seam tests. At a roof triple x,y,z the right X on x faces
the left X on z. The right roof half of x faces the left half of y.
The next triple tests the other half. Horizontal support in both
base projections and the roof gives 855 pairs.

I represented the walks as interleaved rows and composed each roof
move with a base move before testing the diagonal for a vertical
period. Widths 2 through 6 gave 475, 200, 76, 72, 16 height-two
passes and eight further height-four passes at width 3. The remaining
eight exclusions were all at width 3 by overlap and projection.
In an actual stack either row can start an interleaved roof word
by moving the start by one tip. Swapping the two banks of a base
seam preserves transitions. Thus every actual row factor appears
in all four projections and its simultaneous overlaps on each
seam are available indefinitely. The finite deletion test cannot
discard a genuine stack.

## Could a closed walk fail to give the repeat?

In an interleaved roof step from (x,y) to (z,t) the intervening
pair is (y,z). No hidden label choices at that step need to be
carried to the next one. Independent rotations of the two words
amount to independent origins of the two boundary circles being
glued. A tile has one left X slot and the prescribed choice of
which bank faces up, fixing its hand and cyclic order on both
banks. Every seam gluing preserves horizontal order and reverses
induced boundary orientation. The annuli therefore make a connected
oriented closed surface even for height two. The two boundary circles
of each annulus are distinct. At width two the base vertices remain
distinct and there are four separate roof vertices per roof seam.
The prescribed links give angle 2π at every vertex. The compact
flat surface has Euclidean universal cover and a free orientation
preserving deck action, hence a cocompact translation lattice. Both
species occur on every closed base walk. The largest certified
product of width and height is 12.

## Defects, repairs and uncertainty

No defect found or repair needed. No sharpness, existence of a
particular metric, or extension to mixed base-to-roof contacts or
partial contacts follows from this enumeration.
