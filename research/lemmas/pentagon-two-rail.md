# Two nonadjacent contacts and three remaining lengths

19 December 2026. [Independently reviewed](../reviews/pentagon-two-rail.md). No novelty claim.

**Theorem.** Consider two genuine convex pentagons. Select two
nonadjacent sides X in each, leaving a single base and a two-edge
roof Y. Suppose there is a whole-edge plane tiling in which X sides
meet X sides and Y sides meet Y sides, and no X match changes
species. If the three Y lengths on at least one species are pairwise
distinct, the unmarked pair admits a doubly periodic tiling.
The hypothesis on lengths is needed only for a species occurring
in the tiling. For this formulation we use the imported
[monohedral classification](pentagrid-pentagon-monohedral-filter.md)
when a species can tile alone. Equivalently, assume as below that
neither can. The assumptions concern one witness only. Both hands
are allowed throughout.

## Rows

First pass to a limit where each vertex has exactly two Y rays.
Indeed X rays are never adjacent, so there are at least two Y rays
at every vertex. In a square of side R with F tile centroids,
the total number of Y rays over vertices is 3F + O(R) and the
angle sum gives 3F/2 + O(R) vertices. The errors follow by fixed
diameters and area packing. Thus there are arbitrarily large disks
with no excess, since the area covered by any fixed neighborhoods
of excess vertices is O(R). Recenter there and take a placement
limit. Whole matches with native labels persist by finite local
possibilities after fixing the pose of one tile. Both species
remain by [uniform density](two-type-uniform-density.md).

The only stars now are two X and two Y rays alternating, or one X
and two Y rays with one roof tip opposite X. Assign formal angles
π at tips and π/2 elsewhere. The sum per tile is 3π and every star
has sum 2π. Thus every simple circuit of edges has formal exterior
turn 2π with the inside on the left, by summing inside angles and
Euler's disk formula. In particular the two Y rays continue straight
formally, bounding angle π on each bank. Y chains cannot close and
are proper simple lines by local finiteness. No X connects a Y line
to itself, since such a chord bounds a circuit with only two turns,
each at most π/2.

Follow the tiles on one bank of a Y line. Each contributes its base
or its roof in one interval. The X sides at the transitions connect
to a second Y line, the same throughout since each opposite interval
joins two successive X ends. These intervals trace the second line
without reversing, hence exhaust it. This gives a bi-infinite row
of distinct tiles. Its union is a closed strip with exactly the two
Y lines as boundaries, by the stars and local finiteness. Continuing
across either boundary gives a stack indexed by the integers. Indeed
the next line lies on the outer side by separation and cannot return
across the previous ones. Every tile is reached, by connectivity of
the side-adjacency graph. All tiles in any one row have the same
species by the X condition.

## Base and roof frequencies

In any contiguous n tiles of a row the two ways of presenting a
base or roof towards a fixed bank occur n/2 + o(n) times each,
uniformly in the interval. To see this, orient the row lengthwise
and join successive X midpoints inside each tile. This is a simple
polygonal path. Its total signed turn is o(n). Here is a proof.
Parameterize it linearly on each unit interval. The argument of
the directed chord from parameter s to parameter t has a continuous
real lift on 0 ≤ s < t ≤ n by simple connectivity and injectivity.
Near the diagonal, crossing a bend follows the shorter change of
argument, since intermediate chords are positive combinations of
the incident directions. Thus the total turn equals the change of
the lift from (0,1) to (n−1,n). Compute this change via (0,n).
For each fixed endpoint only O(r²) segments can meet its radius-r
disk by packing, for r ≥ 1. Each contributes at most π in absolute
argument change. Outside the disk the bound is the segment length
divided by r. Taking r=n^(1/3) gives O(n^(2/3)).

Direct every X side from one bank to the other, consistently along
the row. The midpoint step makes a signed angle strictly between
0 and π with each of its two directed sides, with the same choice
of sign for the whole row. Thus its direction lies in the same
open half-circle relative to each side. The successive directed
side turns, taken in (−π,π), telescope to the path turn up to
bounded endpoint differences. Indeed both side directions relative
to the step lie in one open interval of length π, and likewise both
steps at a common side relative to that side. The side turn across
one tile is, up to a common sign, π minus the sum of the two base
angles when the base is on one bank, and its negative otherwise.
This follows by following the two exterior turns along the base,
reversing one X tangent. It is independent of hand. This constant
is nonzero since adjacent supplementary angles give a
[periodic singleton](pentagrid-pentagon-angular-reduction.md).
This proves the frequency assertion.

Consequently the length-label frequencies tend uniformly on long
seam intervals to the multiplicities of the three Y lengths of
either incident row, divided by three. Partial tiles at the ends
have bounded cost. Hence the multisets agree throughout the stack,
so both are made of the same three distinct lengths.

## Propagation across the seam

Two rows with the same base length cannot be neighbors. On that
seam a base matches a base. Immediately following any finite run
of bases, both rows would start a roof, identifying two tips,
which is impossible. The frequency conclusion ensures that such a
transition occurs. The two species therefore alternate and have
distinct bases a,b. Write c for the third length.

On a seam between A with base a and B with base b, a c edge belongs
to both roofs. Their tips must be at opposite ends. Thus the seam
breaks into blocks b,c,a or a,c,b. Indeed every b edge is on an A
roof and every a on a B roof, so each attaches to exactly one c.
Each block contains two successive tiles of each row. Block ends
are tile boundaries on both banks. If A is below B, a block b,c,a
uses an upward-pointing roof then a downward-pointing one in A,
and the same two directions in B. Reversing the block reverses the
order. Interchanging the rows gives the same copying rule.

Index the tiles in each row from left to right with the aligned
two-tile blocks on any seam occupying the same two positions in
both rows. This works recursively in both directions. The up/down
sequence is now identical in every row. Each seam pairs consecutive
opposite bits in this sequence, with one of two possible parities.
For each tile its roof seam fixes the placement of c at the inside
of its two-tile block. Thus the species, bit and roof pairing
determine its full native placement up to a direct isometry.

If both parities occur, the bit sequence alternates everywhere.
Every row with its native labels then repeats after two positions,
and all seam matches repeat as well. If only one parity occurs,
the native data and matches repeat after two rows. In either case
this incidence symmetry is realized by a direct isometry, since
one face map propagates across whole edges with fixed hands. Its
powers take a tile through infinitely many distinct tiles, excluding
a rotation by local finiteness. It is a nonzero translation. Apply
[one period to two](unrestricted-one-to-two-periods.md).

No analogous conclusion for arbitrary repeated Y lengths or X
matches changing species is assumed. The proof does not require the
two X lengths to be distinct or the same in both shapes.
