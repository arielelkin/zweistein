# Mixed fans force short straight blocks

20 December 2026. For independent review. [Comparison](../literature/two-convex-primary-boundary-2026-10-19.md).
No metric example or priority claim.

**Theorem.** Let A and B be two genuine convex polygons with no
numerical side length in common. Neither tiles the plane alone.
Assume they tile the plane in such a way that at each T the native
corners include both species. There is no bound on their number,
and no ordering of the two sets of lengths is required. Then there
are side lengths

    a on A, b on B, c on either species, with a+b=c.

Moreover there is a tiling with the following properties.

* Every full vertex is of a single species. At every T the fan
  opposite a straight side of species X has either one change of
  species, or two with both end corners of the other species Y.
* Every straight block has at most four sides on the two banks
  combined. Here the block is a maximal run of boundaries along a
  line, split at every common endpoint on the two banks.
* A block like the stated equality, with a complete side against
  two complete sides of different species, actually occurs.

In particular the hypotheses on the T's are automatic if neither
species by itself has a list of angles summing to π, allowing
repetitions. All isometries are allowed.

## A bounded local test

Draw an arrow whenever A and B start sides together along the same
ray. The arrow follows the shorter side until its far end. Its
destination is always a T, where the longer side continues straight.
At a T with species X straight, the capacity c is the number of
outermost native sectors of species Y. Each such sector can receive
at most one arrow, since on its straight ray the arrow has to start
at the other end of its native side.

Write m for the number of changes of species in the linear list of
native sectors at the T. The vertex sends m arrows and m≥c. Indeed
its list includes both species. Each full vertex receives none,
and a full vertex containing both species sends at least two.
In squares of side R, outgoing and incoming counts differ by O(R)
because all arrows have bounded length. The fixed positive minimum
tile area and bounded diameters bound the numbers of incident tiles
and corners in a fixed-width band by O(R). Thus outside O(R)
exceptions all full vertices are homogeneous, all T's have m=c
and every available arrival is used. This gives precisely the
two types of T in the statement. There are arbitrarily large
disks without exceptions by packing disjoint disks. Work in such
disks several tile diameters away from their boundaries.

## Why a long block cannot occur

Start at any T, with X straight. Orient the line so a receiving Y
side is to the left. The two sides on that ray have a common left
endpoint because the arrow arrives from it. Now look right.

* If the right native side is Y, it too receives an arrow. That
  arrow starts at the right end of the X side, ending the block.
* Otherwise the right native side is X. If its endpoint coincides
  with the right end of the straight X side we have the stated
  equality with one side from each species on the subdivided bank.
* In the remaining case the nearer right endpoint is a second T.
  It has X straight and X on the left. Its other extreme native
  corner must therefore be Y. The arrival on its right starts at
  the farther of the two right endpoints just compared. That is
  a simultaneous endpoint.

This describes the entire block. It has one or two T's, hence
three or four sides in all. With one T the possibilities are Y,Y
against X or Y,X against X up to reversal. With two T's both ends
are mixed starts, and the two straight sectors are of species X.
In particular the **only** nontrivial block with a homogeneous
start is the one giving the stated mixed equality.

Take a plane limit by recentering on the exception-free disks,
using [placement compactness](two-type-uniform-density.md).
These local conclusions persist. Indeed each side away from the
boundary lies in one of the bounded blocks just listed or is a
whole contact. To see this if the side is not whole, either it
has a T in its interior or an endpoint inside an opposite side.
There are finitely many ordered pairs of bank lists of at most
four indexed sides. Alignment at the common endpoint fixes all
relative positions on a block up to the finite choices of hands.
Consequently the elementary contact lengths have a uniform
positive lower bound there. More explicitly, on any bounded
window the possible neighbors of an anchored tile along positive
segments have finitely many placements. All tiles reaching the
window are connected to the anchor by such steps staying within
a bounded enlargement, by paths missing vertices, with the number
of tiles bounded by area. After a subsequence and a common isometry
these neighborhoods are constant. Increasing the windows gives
a tiling with the stated full and T vertices and the block bound.

## Cutting both species

Suppose no block of the mixed equality type occurs in this tiling.
Glue all whole contacts and leave all other contacts cut. The
resulting components are single-species because the lengths are
disjoint. Regard point contacts as separate unless identified by
the gluing. A ray between two native sectors of the same species
has to be a whole contact. Indeed it starts a block, which if
nontrivial would have a homogeneous start.

Thus every full vertex is inside a component. At a T the straight
tile gives a half disk. Each maximal consecutive group in the fan
forms one component corner of angle less than π. Distinct groups
give separate sectors since no identification across a mixed ray
or a cut straight side is allowed. At all other points the local
models are disks and half disks. Each component therefore embeds
as a closed convex subset of the plane by the [shortest path
argument](shorter-islands.md#why-the-patches-are-convex).
In detail a bounded intrinsic ball meets only finitely many tiles
by packing in the corresponding planar disk, so closed balls are
compact. Shortest paths exist and develop locally straight by
the convex sector neighborhoods, hence globally straight. This
also precludes two different points of a component mapping to one
vertex. Local finiteness of the original tiles gives closedness.

A bounded component is a convex polygon with at least five genuine
corners. Otherwise its tiling by one species would supply a plane
tiling by that species using the triangle or quadrilateral repeat.
So its total exterior turn 2π is at most 2π/5 times the number of
its corners. A component meeting both the square and its exterior
contributes at most 2π by disjointness of the open supporting-normal
arcs. There are O(R) such components since each includes a tile
meeting the boundary.

At a T with k groups the k component angles add to π. Thus their
total exterior turn is (k−1)π, at least kπ/2 since k≥2. All
component corners occur this way. For N component corners in the
square the two estimates give

    π N / 2 ≤ 2π N / 5 + O(R).

But N has order R². Both species occur in every sufficiently large
disk by [uniform presence](two-type-uniform-density.md), so there
is a mixed contact within a bounded distance of every point by a
path between the two interiors avoiding vertices. Since the lengths
are disjoint at least one endpoint of the overlap is a T. Packing
disjoint disks gives the lower bound. This contradiction proves
the claim about the mixed equality.
