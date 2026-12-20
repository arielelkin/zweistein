# A shared surviving corner of equilateral triangles

19 December 2026. [Independent review](../reviews/color-triangle-same.md) passed.

Use the selected whole matches and equilateral headings of
[the different-corner theorem](color-triangle.md), but suppose
**both polygons have the single sharp gap 01**. Again a tiling
with a nonzero translation exists. No restriction is needed on
the lengths across models or the unselected chains. Together these
two results treat all pairs with exactly one sharp gap each under
the selected-match hypothesis.

The array and path argument of that theorem applies unchanged.
Take the resulting array with two nonconsecutive sharp gaps at
each vertex, physically reassembling if needed. Across a 0 edge
the two tiles must put their sharp corners at opposite endpoints,
and similarly across a 1 edge. Thus each of these edges preserves
hand. In the equilateral index array the 0 and 1 edges consequently
give the usual strips with 2 horizontal. Indeed the neighbor across
either edge is indexed by the half-turn about its midpoint. Starting
at one triangle the alternating 0,1 steps therefore run the entire
strip of triangles with horizontal bases. Across these bases the
next strip has horizontal bases too, and this exhausts the array.

If either 0 or 1 has unequal lengths on the two species, call it
i and the other j. All i matches preserve species. Apply the
[midpoint test for one fixed slot](heading-one-fixed-slot.md)
to this array, with k=2. Its row argument uses only the whole
matches and fixed hands in the strips, already established here.
For clarity, after aligning 2 at its directed midpoint, let u,v
be the changes of the i,j midpoint vectors between models. These
cannot both vanish. Otherwise the directed i and j lines are fixed,
as their headings agree between models. Their intersection is the
sharp vertex on both models and its distance to midpoint i fixes
the i length. The cited test therefore gives a periodic alternative.
It invokes no formal direction condition once the strips are given.

Suppose now both lengths agree. Align the 0 and 1 sides at their
common corner. The two sectors cut off by joining these side
midpoints coincide, so the [shared cap theorem](heading-identical-cap.md)
already gives the conclusion. Here is a direct local version
yielding a small combinatorial period.

Use the disk reassembly of the different-corner theorem with
spokes from a common interior point of both models after this
alignment, for instance the barycenter of the sharp corner and the
two selected midpoints. Strict convexity of the triangle and
containment by convexity ensure this point is interior to each
polygon. The sector from 0 to 1 through the sharp gap is now
identical for both species.

For each horizontal seam record the sequence of ordered pairs of
species on its upper and lower triangles based on each 2 edge. Each
vertex list on the seam uses two successive pairs and two intervening
triangles, one per strip. The latter contribute only the identical
sharp sector. The slot labels and hands in each strip are invariant
under a unit horizontal shift. Thus any replacement of the pair
sequence preserving all its adjacent pairs of symbols as allowed
transitions retains an observed disk with identical constituent
sectors. This works independently on all seams, since each triangle
is based on exactly one seam and uses its identical sector at the
other seam. The disks still glue along matched spokes and reassemble
every whole polygon.

On each seam follow the walk of its four possible symbols to the
first repetition from a chosen origin, obtaining a cycle of length
one to four. Repeat the cycle in both directions. The whole array
now has a common horizontal period of twelve lattice units. As in
the disk argument it develops with a nonzero physical translation.
No numeric period length is asserted in the physical plane.

No computation or particular new plane example is used here. The
assertion does not cover two or more sharp gaps on either species.
