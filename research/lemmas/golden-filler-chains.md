# A regular pentagon and the acute heptagon in whole-edge contact

18 December 2026. Internal proof, hostile review requested.

Let P be a unit regular pentagon and Q a convex heptagon of arbitrary
positive lengths with angles 2,3 and five 4's, in any order, in units
of 36°. If there is any edge-to-edge tiling, there is a tiling with a
nonzero translation. Reflections are allowed. A tiling that requires
partial contacts is outside this result.

## Clean disks

Use [boundary parity](golden-filler-parity.md). We may pass to a plane
tiling satisfying its equality rules everywhere, by taking limits of
arbitrarily large clean disks. Here and below a whole-edge limit is
elementary. Center one tile and normalize its pose. The possible
neighbors across a side form a finite list, so one can pass to a constant
subsequence on each successive side-adjacency ball and take a diagonal
limit. These balls cover arbitrary Euclidean disks eventually, uniformly
in the tiling, by the area bound on tiles intersecting a disk and by
joining interiors by polygonal paths avoiding vertices in a slightly
larger disk. Local rules persist.

Each P has two nonadjacent PP sides. The other three sides are grouped
as one single PQ side and a pair of successive PQ sides. The corner
between the latter is the unique cost on P. Each Q sees a change
of neighbor species at its 3. Other changes on Q occur only at 4 in
a star 334 involving two Q's and one P. There is exactly one such 4 per
Q on average, counting in squares with additive O(R) error, since every
Q contributes its 3 to exactly such a star. Each Q needs at least one
further change by cyclic parity. Hence only O(R) Q's have extra changes.
Take another clean disk limit as above, avoiding these exceptions.
Thus each Q now has exactly one arc of PQ sides of length n (in number
of sides), and one arc of QQ sides, meeting at corners 3 and 4.

Each end side of the PQ arc meets a P at its unique cost corner. Hence
n ≥ 2, since a P side cannot have costs at both ends. If Q's 2 is in
a 2233 star, it occurs inside this same arc and likewise marks a cost
on each incident P. Then n ≥ 4, since both parts have at least two sides.

Write z for the number of 2233 stars. The costs on P are the single P
at each 334 involving Q's 3, and both P's at each 2233. Consequently

    p = q + 2z + O(R),    sum_Q n = 3p + O(R) = 3q + 6z + O(R).

## Unit sides and the end of the arc

At least two Q sides have length different from 1. Indeed after the
turn at 2 the directions are the eight successive powers 0 through 7
of w = exp(iπ/5), omitting one exponent j from 1 through 6 at the
turn at 3. The sum S of all eight powers equals −w⁸−w⁹, of argument
3.5 units and magnitude 2 cos(π/10). Thus |S−wʲ| ≥ 1 by the cosine
rule, with equality at j=3,4. Shortening only one side cannot
cancel a vector of norm at least one. Also the argument of S−wʲ differs
from that of S by less than 1.5 units. Indeed the unit disk about S
stays within that wedge since |S| sin(3π/10) > 1. Hence its argument
is strictly between 2 and 5 units. No allowed direction is opposite
to it, excluding lengthening only one side.

Call the QQ side at 3 the first and the QQ side at the transition 4
the last, allowing them to coincide. Each last side faces a first side
by the 334 star there. If either side incident to 3 has nonunit length,
it must always be first. Then every last side is nonunit and the PQ arc
is exactly the maximal unit run starting at 3 on the other side. Its
length n is fixed. The 2 is therefore always in the same position
relative to that arc. If inside the PQ arc, all Q's have 2 in 2233,
so 2z=q+O(R) and n=6. This would require six unit sides. Otherwise
z=0 and n=3.

If both sides incident to 3 are unit, every last side is unit.
The first, last and n PQ sides are distinct (at least two QQ sides
are nonunit). Thus n+2 ≤ 5. The displayed counts imply that all
but O(R) Q's have n=3 and only O(R) stars are 2233. Pass once more
to a clean disk limit. In both cases we have n=3 throughout and no
2233 stars.

## Repeating between chains

Follow a chain of successive PP contacts, entering and leaving each
P by its distinct PP sides. On either bank of this path each P offers
one or two PQ sides, totaling three across the two banks. A double
contributes a cost in its middle. On each bank these costs delimit
successive Q arcs of exactly three sides. Indeed at a cost the Q
changes, and at a PP endpoint the incident Q continues onto the
next P. The same Q cannot face two sides of one P by convexity.
Between successive doubles on a bank there is therefore exactly
one single. This also follows directly by following the three sides
from any cost, so no bi-infinite bank of singles is required to have
a first cost. Each P offers a double somewhere. Thus doubles alternate
banks at every step.

The center path of a regular pentagon chain turns alternately +36°
and −36°, with equal step length, since consecutive PP sides in
the path are separated by one other side on the shorter bank.
It is an infinite zigzag with positive constant advance along its
axis. The entire chain is fixed by the first oriented step and the
sign of the next turn. Distinct chains have disjoint center paths,
since the steps run through tile interiors and PP midpoints. Therefore
their axes are parallel (nonparallel proper zigzag graphs must cross).
There are infinitely many chains since every Q touches P and finitely
many bounded-width strips cannot cover the plane even after a bounded
enlargement.

Orient the axes consistently. Two separated chains have center paths
related by translation, matching forward steps and turn signs. Cut
along the two paths and stack translates of the intervening closed
strip by this translation. The paths are graphs over the common axis,
so the translates meet exactly along successive paths and exhaust
the plane. More explicitly the graph separation has a positive
minimum by the common two-step period, so the stack advances without
accumulation in both directions. Each cut pentagon rejoins its matching
part since the regular pentagon with its indicated PP midpoints and
center is fixed by the oriented step. No other tile interior is cut.
This gives a periodic alternative for the same metric.

No claim of a realizable metric follows from these necessary rules.
The remaining construction would need a nonregular P or essential
partial contacts.
