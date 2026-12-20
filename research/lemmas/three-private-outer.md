# Three consecutive prescribed side indices on a pentagon

19 December 2026. [Independent review](../reviews/three-private-outer.md) passed.

Use a whole-edge plane tiling by finitely many convex polygons. Index
copies of a genuine pentagon ABCDE in either hand. Assume every
sufficiently large disk meets such a copy and that across each of
AB, BC and CD its neighbor uses the same indexed side of another
copy. There are no restrictions on DE or EA. Write A through E also
for angles in units of π.

**Claim.** There is an unmarked tiling with a nonzero translation
if any one of the following conditions holds.

1. AB and CD always meet mirror copies across their lines.
2. At most one of A+B, B+C, C+D is below 1.
3. After reversing ABCD if needed, C+D exceeds 1, and all
   half-turn matches across AB have the same number of consecutive
   B sectors between their two flanking A's at the B end, including
   the B of the first tile. This condition includes the case of
   no such matches.

In particular it suffices in condition 3 to have A+2B strictly above 1.
For the two-species problem, a [periodic alternative](unrestricted-one-to-two-periods.md)
may then be taken doubly periodic.

## Excursions

If adjacent angles sum to 1 use the [singleton construction](pentagrid-pentagon-angular-reduction.md).
Otherwise every match on a prescribed side is either reflection across
its line or a half-turn about its midpoint. At a vertex, following
consecutive sectors through the prescribed contacts gives a walk

    0 --A-- 1 --B-- 2 --C-- 3 --D-- 0

where 0 indicates an uncontrolled end. Stop at every 0. A walk is
either closed without any 0 or joins 0 to 0. No walk can traverse
all four letters, as their sum exceeds 2. Hence every such walk uses
each angle an even number of times, by return in a tree. Three
consecutive angles sum to more than 1. Thus a walk uses at most two
letters, and if two they are consecutive in ABCD. In particular a
half-turn requires the sum of its adjacent angles to be less than 1.

## Both outer contacts are reflections

Every B and C is then at a vertex made only of B's and C's. Indeed a
sector B continues across AB to B and across BC to B or C, and
likewise for C. At any such vertex write 2i,2j for their counts.
Then iB+jC=1. Both B and C are at most 1/2. If B were larger, any
vertex containing B would have i=1 and j at least 2 by the exclusion
of adjacent supplements. This contradicts equal total incidences of
B and C in growing squares, up to perimeter error, since the total
number of copies is of area order by the uniform presence assumption.
The same reasoning applies to C. Hence B+C<1.

The extensions BA and CD meet at O on the inward side of BC, forming
a triangle OBC with angle γ=1−B−C at O. Both A and D are strictly
before O, since each lies strictly on the interior side of the
other's supporting line. The pentagon lies inside this closed
triangle. Every product of the two outer reflections sends the
model to an actual indexed tile, relative to any initial copy.
Their rotation product has finite order by local finiteness. Write
γ=m/k in lowest terms. Its dihedral group has mirror lines through
O spaced by 1/k in angle units, so m=1. Indeed any intervening
mirror cuts the interior near BC and gives an overlapping indexed
copy. Even a coincident tile with a different index is excluded
since the indexing of each copy in the witness is fixed.

The 2k reflected images of the triangle OBC fill the successive
wedges about O. Their bases are actual BC sides of the reflected
pentagons. These bases form a simple convex polygon, allowing flat
vertices, with all edges equal and angles alternating 2B and 2C.
The polygon encloses a finite tiled region, since its entire boundary
consists of tile sides. Its interior filling need not consist solely
of this orbit of pentagons.

This region tiles periodically. If both B and C are below 1/2 then
i+j is at least three. The limiting mean number of pairs per such
vertex is 2/(B+C), by summing iB+jC=1 with the two equal corner
counts. Hence 1−1/k=B+C≤2/3. For k=2 the region is a rhombus.
For k=3 some vertex has i+j=3. Since B+C=2/3, the equation
iB+jC=1 with integral i,j implies B=C=1/3 and the region is a
regular hexagon. If instead B=1/2, then C=1/2−1/k. At a vertex
with j positive the equation gives

    j = (2−i)k/(k−2),    i in {0,1}.

Thus k−2 divides 4 and k is 3, 4 or 6. Suppressing the flat
vertices gives a regular k-gon, with sides twice the original
length. The same holds with B,C exchanged. Repeating the entire
tiled region in the corresponding periodic pattern proves part 1.

## Half-turn matches

For part 3, CD is forced to reflect. Mark the pentagons whose AB
match is a half-turn. If there are arbitrarily large disks without
marks, a placement limit gives a whole-edge witness with both outer
matches reflections. Whole neighbors and their indices persist by
compactness and the finite relative choices, as does uniform presence.
Use part 1. Otherwise marked tiles occur within bounded distance of
every point.

Beginning with a marked tile at B, the preceding A belongs to its
half-turn neighbor. The walk must return to 0 through another A
after 2m copies of B, with m positive. In particular A+mB≤1.
Equality implies the sectors make up the whole vertex. The last
B tile is also marked and is the image of the first by reflection
through the line at angle mB from BA into this fan. Indeed between
successive B's the contacts are alternately BC and AB reflections.
For a fixed m the path through these tiles is fixed in the starting
frame. The two operations on marked tiles are now a half-turn H
about the midpoint of AB and a reflection R through B. Their group
contains a nonzero translation since the reflection line does not
contain the midpoint (0<mB<1). For example H and RHR are rotations
by π about different points.

Apply the [periodic cut proof](three-forced-neighbors.md) to this
syndetic marked subset. To spell out the path requirement there,
both operations are involutions on marked placements. A word giving
the translation therefore works in both directions everywhere on
the marked subset. Replace each R step by its fixed finite path of
edge contacts just described, keeping the intermediate tiles even
if unmarked. Thus there are bi-infinite repetitions of a fixed path
up to isometry within bounded distance of every point. The periodic
cut argument from such paths produces the asserted alternative.
When A+2B>1 every such m equals one, giving the special case.

For part 2, if neither outer sum is below 1 apply part 1. Otherwise
reverse if needed to take A+B<1. Then BC and CD are forced
reflections. Every sector at a C vertex is C by these two
reflections, hence C≤1/2. Since B+C>1 it follows that B>1/2
and part 3 applies.

Thus the only outstanding pattern for the three prescribed sides,
up to reversal, requires A+B<1, B+C<1, A+2B≤1, and half-turn
matches on AB with more than one fan size. The last condition is
a property of a witness, not a metric equivalence.
