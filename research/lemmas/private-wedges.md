# Three prescribed pentagon sides and the turns between them

19 December 2026. [Independent review](../reviews/private-wedges.md) passed.
No computation, metric examples or priority claim.

## Statement

Consider a whole-edge tiling of the plane by finitely many convex
polygon types. Index each occurrence of a genuine convex pentagon
P = ABCDE by a placement isometry of a fixed model, allowing both
hands. Suppose P occurs within a uniformly bounded distance of every
point. Assume that each AB, BC and CD contact is to the same indexed
side on another P.

Write a,b,c,d,e for the angles in units of π. Suppose

    a+b < 1,   b+c < 1,

and no two consecutive angles sum to 1. Then **every half-turn
match at AB has exactly two consecutive B corners between the
flanking A corners**, and such a match can occur only when c = 1/2.
No hypothesis about the lengths DE and EA is required.

Consequently, by the [outer sides and fixed fan argument](three-private-outer.md),
every witness in the statement admits an unmarked alternative with
a nonzero translation. Together the two arguments cover *all* angle
choices. Indeed an adjacent supplement gives a
[periodic singleton](pentagrid-pentagon-angular-reduction.md).
Otherwise two disjoint adjacent pairs cannot both have sums below
1 since the fifth angle is below 1 and the total is 3. Thus having
two such pairs among AB, BC, CD reduces to the stated inequalities
after possible reversal, and having fewer is covered by part 2 of
the outer sides argument.

## Corner counts

Use the excursions in [the outer sides argument](three-private-outer.md).
In brief, follow successive P corners around a vertex across the
three prescribed sides, stopping at any other side. The corners
traverse the path

    EA --A-- AB --B-- BC --C-- CD --D-- DE.

Since a+b+c+d exceeds 2 the walk cannot span the path. Thus each
walk is closed in this path, even if it starts and ends at an
unprescribed side. It doubles every corner it uses, and can use
at most two consecutive corners since any three sum to more than
1. A half-turn on a prescribed side would use both ends at a
vertex, forcing their sum below 1.

In particular c+d > 1, so CD matches are reflections. Every C is
at a vertex made entirely of B and C corners, in counts 2i,2j
with ib+jc = 1. Indeed a walk containing C cannot reach EA, and
reaching DE would require both C and D. If c > 1/2 then j = 1 and
i ≥ 2 wherever C appears. This is impossible by counting in growing
squares. B and C totals agree up to perimeter error by bounded
tile diameter and area packing, while the number of copies has
area order by uniform presence. Thus c ≤ 1/2.

At each AB half-turn, the B at either placement lies in a walk

    A B^(2m) A,    m ≥ 1.

Indeed a half-turn joins B to A, and the walk returns to EA.
Conversely all intermediate B-to-B contacts in this walk are
reflections, with the first and last B joined across AB to an A.

## Closed paths through the three sides

At each of the three prescribed contacts put two distinct points
near the midpoint. Use one for travel across the contact in each
direction, taking the point on the traveler's left when facing
along the direction of crossing normal to the side. In each P join
each incoming point to the outgoing point on the next prescribed
side encountered along the boundary with the tile on the right.
Use a straight chord between these points. They pair consecutive
points around the boundary, so the three chords have disjoint
interiors. They cut off, on their left, respectively the B corner,
the C corner and the arc through A,E,D. Write R for the last kind
of passage. All chords stay in tile interiors except for their ends.
The resulting paths are disjoint simple closed curves or injective
bi-infinite paths.

Measure signed turns positively to the left. From the first crossing
normal of each chord to its last one, the signed turn in (−1,1) is

    b  for B,     c  for C,     α = 1−b−c  for R.

Indeed on the intervening clockwise boundary arc the edge tangent
turns by the negative sum of its exterior angles. The first normal
is inward and the last outward, adding 1 to that signed turn. For R
the exterior sum is 3−a−d−e = b+c. All three normal turns are
strictly positive.

These normal turns sum to the ordinary signed turn of a closed
path and differ from that of any finite open subpath by at most 1.
To see this, each chord direction makes angles strictly below 1/2
in absolute value with both of its crossing normals by convexity.
Inserting these directions between normals or inserting normals
between successive chord directions thus preserves signed turns
by addition, with only the initial and final corrections left on
an open path.

An injective path cannot continue forever. For clarity, apply the
[chord argument for simple paths](pentagon-two-rail.md#base-and-roof-frequencies)
to n successive chords. Their total turn is sublinear. In detail,
parameterize the simple path by one time unit per segment. The
direction of the chord from time s to time t has a continuous real
argument lift for 0 ≤ s < t ≤ n. Its change from (0,1) to (n−1,n)
is the path turn, as seen by moving close to the diagonal, where
crossing a bend uses the shorter change of argument. Compute this
change instead via (0,n). With one endpoint fixed, only O(r²)
segments can meet its radius-r disk for r ≥ 1 by packing and at
most three passages per tile. Each contributes at most 1 in absolute
turn, and each other segment contributes O(1/r) by bounded length.
Take r = n^(1/3). This contradicts the positive minimum normal turn
per chord. Thus every path is closed, with total turn 2 by simplicity
and the sign.

## A circuit through R

An R passage at CD continues to another R since CD matches by
reflection. At AB two R passages are linked either directly by a
mirror contact, or through the 2m B passages of one of the walks
above. This follows by following the side of each contact to the
left of the traveler. The AB half-turn connects the A end of R
to the B end of the next passage, and conversely at the other
extreme. In particular every AB half-turn occurs on such a circuit.

Let k ≥ 1 be the number of CD pairs of R passages on a circuit,
and put m = 0 at each direct AB mirror connection. Writing M for
the sum of all the m values there, total turn gives

    kα + M b = 1.

A circuit with M positive cannot have just one positive m. To see
this, delete that connection. The remaining 2k R passages are on
successive copies joined by alternating CD and AB reflections.
The model lines BA and CD meet at O beyond A and D, with triangle
OBC having angle α at O. Indeed the rays form this triangle since
b+c < 1, and strict convexity puts A and D before O. In the chain
of reflections all copies have this same O. Their sectors of width
α run successively around O in the same sense, starting and ending
at the two unpaired AB rays. The total swept angle is 2kα strictly
between 0 and 2, so the rays are distinct. But the deleted connection
requires the A points of these two rays to coincide, since its B
passages all go around the same vertex. This is impossible.

Thus if M is positive then k ≥ 2 and M ≥ 2. Now

    1 = kα + M b ≥ 2(α+b) = 2(1−c) ≥ 1.

Equality forces c = 1/2, k = 2 and M = 2. Both connections then
have m = 1. This proves the claim. It gives no reduction of general
partial-edge contacts to the three prescribed indices.
