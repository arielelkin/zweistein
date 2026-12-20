# A three-term length equality from mixed T junctions

20 December 2026. [Independent review](../reviews/mixed-half.md) passed. [Source comparison](../literature/two-convex-primary-boundary-2026-10-19.md).
All sides and corners below are native to genuine convex polygons.
All isometries are allowed.

**Theorem.** Suppose A and B have at least five sides each, no
numerical side length in common, and neither tiles the plane alone.
Consider any plane tiling in which every T consists of one straight
sector and exactly two corners, one from each species. Then a side
of one species has length equal to the sum of a side of that species
and a side of the other. In fact there are order R² occurrences in
a square of side R, each with a side of length c matched against two
complete sides of lengths a and b, where c=a+b. At one end of c there
is a T, at the other a full vertex having corners only of the species
of c. No bounds on offsets or on vertex valence are assumed.

If all sides of A are shorter than all sides of B, then A has at
most three different interior angles. Each has a supplement in B.

**Application.** The T hypothesis holds if every list of native
angles adding to π, allowing repeated indices, consists of one angle
of each species. For example, take all angles strictly above π/3,
with no right angle or within-species supplementary pair. This
rules out a mixed tiling of two unequal-scale equilateral polygons
under the other hypotheses, since c and the same-species summand
would have equal length. Observing just one T of this kind in a
tiling does not suffice.

## Counting directed contacts

A T is a tile corner on the relative interior of a side, and a
full vertex is a vertex without such a straight sector. The T count
in the square is bounded above and below by positive multiples of R²
for large R. Indeed [uniform presence](two-type-uniform-density.md)
gives tiles of both species a bounded distance from each point.
Join interior points by a path in that bounded neighborhood avoiding
vertices and crossing boundaries transversely. At some crossing a
positive-length contact changes species. The two sides have unequal
lengths, so at least one endpoint of the overlap is a T. This proves
the lower bound by disjoint disks. Packing by tile area and diameter
gives the upper bound, an O(R) bound in any fixed-width boundary
band and a uniform bound in any fixed-radius disk. All constants
may depend on the pair.

Whenever two sides of different species start together on a ray,
send an arrow along the shorter one to its end. This end is a T
with the longer side straight through it. Each T sends exactly one
arrow, between its two native corners. A full vertex with both
species sends at least two. Each T receives **at most one**. Indeed
an arriving arrow must use a straight ray where the native corner
is of the species opposite the straight tile. Exactly one ray fits,
and the starting point would have to be the other end of that
native side. By bounded arrow length, all but O(R) of the T's receive
an arrow and there are only O(R) full vertices with both species.
The same estimates hold for fixed neighborhoods of these exceptions
by packing. In particular we may work at a T and all vertices within
ten tile diameters of it with neither exception, losing only O(R)
choices. Call such a T good.

## The two ends on the straight line

Put a receiving T at zero, with the arrow from the left. Write F
for the straight tile. Its side is [−a,c−a], since the arrow starts
at an endpoint of both sides. The native sides on this line are
[−a,0] of the other species and [0,b] of F's species. Here c>a.
Locally away from the exceptions, −a is a T, as it sends an arrow.

If b=c−a, both sides on the right end at the same vertex. This
cannot be a T since the two native corners there have the same
species. Away from the exceptions it is a full vertex with only
that species. This is the asserted configuration.

If b differs from c−a, the nearer of the two ends on the right
is a T. On its left the two tiles are of the same species.
Its incoming arrow must therefore come from its right. Its origin
is exactly the farther end, since one of the two sides from the
original overlap continues straight there. Thus the farther end
is also a T away from the exceptions. We have accounted for both
ends of the two native sides along the straight line.

The shorter of the sides separating the two corners ends at a T
by the arrow rule. The longer is straight at that next T. Apply the
same straight-line argument there to locate its other end. Thus
from any native T corner, both adjacent sides end at T's unless
an exception or the asserted configuration occurs nearby.

## Angular count

Let E count the asserted configurations. Take all tiles having at
least one native T corner. All their corners are T's except on
O(R+E) tiles. Indeed propagate the preceding argument around each
tile. All vertices inspected are within ten diameters of the initial
corner, since all its own corners are on the same tile. Counting a
fixed extra band around the square costs O(R) also for configurations.
Write M and N for the selected tile counts of A and B by centroid,
m and n for their side counts, and J for the T count. Counting the
two kinds of native T corners separately and then their angle sum
in units of π gives

    m M = J + O(R+E),    n N = J + O(R+E),
    (m−2) M + (n−2) N = J + O(R+E).

Since (m−2)/m + (n−2)/n ≥ 6/5, this forces J = O(R+E). The lower
bound on J proves the claim about E.

Finally suppose every A side is shorter. At each good T its
separating A side ends at another T. The straight tile there is B,
so the A corner at the arrival has just used its straight-line
side. Its other side now separates the two native corners. Continue
around this same A tile to see that all its angles have supplements
in B. The sum of the **distinct** angles of A is at most 2π since
each occurs among the exterior turns of B. Four chosen distinct
angles would have sum greater than 2π by subtracting the remaining
m−4 angles, each strictly below π, from (m−2)π. This proves the
last assertion.
