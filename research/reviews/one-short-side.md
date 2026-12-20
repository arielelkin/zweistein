# Independent review of the single short side theorem

20 December 2026. **Verdict — valid.**

## Claim and hypotheses checked

I reviewed [the cut and turn argument](../lemmas/one-short-side.md)
for genuine convex polygons admitting an unrestricted plane tiling,
with neither singleton tileable, all A sides shorter than all B sides
and no list of A angles adding to π, allowing repetitions. The tiling
obtained by the [patch argument](shorter-islands.md) must contain
a finite straight block with exactly one A side across its two banks.
This forces an A length in the integer span of the B lengths, excludes
equilateral B, and gives a three-term equality if B also has no
angle list summing to π.

## Attempts to invalidate the cuts

* **Lost endpoints after combining A tiles.** The [corner argument](shorter-partner.md)
  gives a straight B at every island corner, with one or two outer
  island sectors separated by a nonempty native B group. Exposed
  sides are single A sides with no flat joins. Each has exactly
  one common endpoint with its containing B side. This endpoint
  splits the straight run even if a collinear internal seam appears
  when the island is expanded. The open A side cannot contain an
  additional vertex. At its other endpoint the same B continues
  straight. Thus expanding the islands retains the marked block
  and both lists of sides, including the block ends.
* **Unbounded blocks and unequal B sides.** A marked side must be
  at a simultaneous endpoint of its block. Two island sides cannot
  start together on one ray since both would have a B partner there.
  Hence at most one mark occurs per end. A line block is unmarked.
  A marked ray uses its only endpoint, and under the contradiction
  assumption a finite marked block uses both endpoints. Consequently
  any ray between two native B sectors starts an unmarked block.
  This uses only the common endpoint, even if the two B sides have
  different lengths. A run continuing behind that endpoint has a
  separate block there.
* **Unexpected identifications at a cut.** All gluing maps preserve
  the original planar point. At a fixed point identifications are
  therefore exactly the chains of adjacent B sectors across unmarked
  portions, with endpoints included. A full vertex has only native B
  sectors and the entire cycle glues. At a B-only T every interior
  fan ray starts an unmarked block. Its straight line has one block
  through the point because the B side is straight. Either both
  ends of the fan join the straight sector or neither does. This
  yields a disk or two separate half disks. At a mixed T the straight
  block is marked, even on a portion where B faces B. The native
  B group glues to a single sector of angle β in (0,π). The
  separate straight sector is flat. The sole positive turn is
  π−β, exactly the sum of the one or two island angles there.
  No gluing at a remote point can merge these local sectors.

## Convexity and the whole-plane count

The partial seams introduce no lower bound on contact length. Each
individual tile nevertheless has finitely many breakpoints by local
packing. At a point in the abstract gluing choose sufficiently small
equal disks on its incident tiles, avoiding the other breakpoints and
nonincident sides. The sector chains above give a planar convex
neighborhood, and leaving it from its center costs at least its
radius. This also separates distinct preimages at the same planar
point in the intrinsic metric.

A bounded intrinsic ball projects inside a bounded planar ball and
thus meets only finitely many tiles. Each tile maps continuously
from its compact polygon to the component because intrinsic distance
is at most straight distance within a tile. A closed intrinsic ball
is therefore compact. Paths approaching the infimum of lengths between
two points can be parametrized at constant speed on a common interval
in a common compact ball. A uniform subsequential limit minimizes
length by the partition formula for length. Within each convex chart
a minimizer is straight, so its arclength parametrization in the
original plane has a single constant direction throughout. Two distinct
points cannot map to the same planar point, even when a path around
a cut was initially possible in principle. This proves injectivity
and convexity. Local finiteness of the original closed tiles gives
closedness of the planar image.

For a bounded component the image is a finite convex polygon tiled
by B copies. Three or four genuine corners would allow congruent
copies of that filled polygon to tile the plane and contradict the
singleton hypothesis. Thus 2π is at most 2π/5 times the corner count.
For an unbounded component the interior of a corner's supporting
normal arc consists of directions maximized uniquely at that corner.
The arcs are disjoint, bounding total exterior turn by 2π even with
no a priori bound on the number of corners.

Components contributing inside the square but extending outside each
have a B tile meeting the boundary. Each B tile belongs to only one
component. Hence area packing bounds their number by O(R) even if
the components have arbitrarily large diameters. Their turns cost
O(R) in total. The island diameters and side counts are uniformly
bounded, so using island centroids instead of actual corners changes
both counts and angle sums only by O(R). Every positive turn uses at
least one island corner, and each island angle is counted once.
The total turn is therefore π(Q−2I) + O(R) and at most (2π/5)Q + O(R).
But 3Q/5 − 2I ≥ I since Q ≥ 5I, and the [preceding density argument](shorter-partner.md)
gives I of quadratic order. This contradiction proves the block claim.

## Consequences, defects and limits

Subtracting the B totals in the finite block gives its unique A
length as an integer combination. A single B length b would make
this positive difference at least b, impossible. If B has no π
list either, consecutive B sides inside a block would give a T with
native B sectors at both outer rays. All its native angles would
then be B angles, a contradiction. Thus the bank with no A is one
B side. The other bank has an end A side and exactly one B side
by strict length order and the prohibition on consecutive B sides.

No proof defect found and no repairs required. The argument uses
the constructed tiling. It does not bound the number of B sides in
the general integer combination, or establish that a length relation
suffices for tilability. No numerical or novelty claim was assessed.
