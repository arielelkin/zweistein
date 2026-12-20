# Two complementary pentagon cycles admit a periodic alternative

19 December 2026. [Independently reviewed](../reviews/pentagons-distinct-whole.md). Analytic.
Use one genuine convex pentagon P with consecutive side names
0,1,2,3,4 and another Q with consecutive side names 0,2,4,1,3,
indices modulo five. Suppose each pentagon has five distinct
lengths and a length appearing on both has the same name.
A name need not specify equal lengths across species. In particular
this allows splitting any subset of the five labels into private
lengths. The cycles together contain every unordered pair of names
as one native corner.

**Theorem.** If the pair has any whole-edge tiling of the plane,
then it has a doubly periodic tiling. Reflections, omission and all
unmarked contacts are allowed in the conclusion. This is a separate
assertion from [the earlier finite reductions](pentagon-five-distinct-overlaps.md)
and needs no arithmetic hypothesis on sums. Assume neither singleton
tiles by the [imported monohedral classification](pentagrid-pentagon-monohedral-filter.md),
so both have positive lower density by [uniform occurrence](two-type-uniform-density.md).

## Trivalent vertices

Name every matched edge. A vertex of degree three reads three
distinct names, since consecutive rays are consecutive sides of one
tile. On any three names one of the two cycles supplies two adjacent
pairs, and the other supplies the third. Call this a P triangle
centered at i if the names are i−1,i,i+1, and a Q triangle if they
are i−2,i,i+2. Its center ray joins two copies of that species,
using the two distinct incident corners. Thus if its two tiles
are followed across that side they are half-turn mates. The other
two rays join different species and have shared lengths.

Use limiting frequencies in growing squares per tile counted by
centroid, taking a subsequence for all finite data used below.
Errors of order the perimeter vanish by diameter and packing.
Write r and s for the two population fractions and p_i,q_i for
the triangle frequencies. By angle sums there are 3/2 vertices
per tile and by corner counts their total degree is 5 per tile.
Thus there is at least one trivalent vertex per tile on average.

## A four-face torus

If two positive P centers are nonconsecutive in the P order,
rename by a rotation and possibly reversal to take them to 1 and
4. The Q cycle is preserved up to sense and origin. This covers
two nonconsecutive Q centers too by exchanging species and
multiplying the labels by a unit modulo five.

The triangles are 012 and 034, so the lengths 0,2,3 are shared.
Their six distinct native corners sum to 4π, leaving the other
four, in the cycle 3142, with sum 2π. Use four oriented faces
indexed 0,1,2,3. Read the first two in steps of +1 starting at
name 0 and the other two in steps of −2 starting there. Glue
side k on face i with the same side on the face obtained by
bitwise exclusive-or of i with entry k of

    (2,1,3,3,1).

The two private-eligible names 1 and 4 stay within each species.
All gluings reverse boundary traversal. To check links, go from
a face and its outgoing edge to the mate face and the next edge
there. Starting with the lexicographically least unused pair
and iterating, the cycles read

    034, 120, 201, 3142, 403, 3142.

All links thus have total angle 2π. This is a compact oriented
flat surface, so its plane cover gives a lattice tiling by the
[usual development argument](three-angle-whole.md).

## When the centers are consecutive

Otherwise the positive P centers lie in at most two consecutive
slots, and likewise in the Q order. All P triangles of positive
frequency then use a common P corner, so their total frequency
is at most r. The analogous bound is s on Q. As r+s=1 both
bounds are attained. In particular both sets are nonempty.

Suppose two P centers occur, numbered 0,1. The P sides of name
0 have frequency r. At least p_0 of this is used by P-P matches
because each P triangle at 0 consumes two incidences of P sides
of that name at a vertex and each P side has two endpoints. At
least p_1 is used by P-Q matches: each triangle at 1 uses the
P corner 01 on the name-0 side, which occurs only once there.
Since p_0+p_1=r, almost all P-Q joins at 0 (in limiting counts)
have a P triangle at 1 at that endpoint. At the opposite endpoint
a Q triangle using this mixed ray would have to be centered at
2 or 3. This is impossible. Indeed at the first endpoint Q uses
corner 02, so at the second it uses 03, and P uses 04. A Q
triangle at the second endpoint would require a Q corner 34,
which is a P corner. Equivalently a mixed edge with a P triangle
at one end has either a P triangle or a higher degree vertex at
the other. Hence neither 2 nor 3 is a positive Q center.
Applying the same argument at name 1 excludes Q centers 3 and 4.
Only 0 and 1 remain, which are nonconsecutive in Q order. There
is therefore just one Q center. At that center all Q edges of
its name must be Q-Q, since the total Q triangle frequency is s.
This contradicts the positive mixed frequency there. The case
of two Q centers is symmetric.

Finally there is exactly one center per species. The P center
i uses all P edges there in half-turn pairs up to zero density.
The Q center j does the same for Q. They must coincide: if
different, either j=i±1, where P triangles require mixed matches
at j, or i=j±2, where Q triangles require mixed matches at i.
Set their common name to 0. P triangles require mixed matches
of frequency at least r at 1 and 4, using the specified P corner
at one end. Q triangles require at least s at 2 and 3. Thus
r=s, and every match on those four names is mixed up to zero
density, with the specified triangle at its designated endpoint.

Pass to a limit avoiding all exceptional side incidences, as in
[the row proof](pentagon-two-rail.md). The mate across every side
is now determined by the indexed tile. At 0 it is the half-turn.
At each other name it is the opposite species, and the designated
triangle pairs a specified endpoint of that side on P with a
specified endpoint on Q. There is only one placement on the other
side realizing this identification. Take two copies of the same
species and hand. The direct isometry matching their indexed frames
propagates over all neighbors by uniqueness and hence through the
entire tiling by connectivity. In particular the symmetry group
acts with finitely many tile orbits.

For an explicit reason this yields a translation, if all nonidentity
direct symmetries are rotations, any two commute since their
commutator has trivial rotation part. They must then fix the same
point, the unique center of any nonidentity rotation. An infinite
orbit of congruent tiles would be bounded, impossible by packing.
So some direct symmetry is a nonzero translation. Apply
[one period to two](unrestricted-one-to-two-periods.md).

No enumeration is needed. The argument does not classify pairs
having only witnesses with partial contacts.
