# Convex patches of the smaller tile

20 December 2026. [Independent review](../reviews/shorter-islands.md) passed. [Comparison](../literature/two-convex-primary-boundary-2026-10-19.md).
No priority or realization claim.

**Theorem.** Let A and B be genuine convex polygons, neither tiling
alone. Suppose every side of A is shorter than every side of B.
Assume **no list of angles of A sums to π**, with repetitions
allowed. Suppose the pair tiles the plane with unrestricted contacts
and isometries. Then there exists a tiling with these properties.

1. Every A side pairs exactly with another A side or lies entirely
   along a B side, sharing an endpoint with it.
2. Joining A tiles across their A contacts gives finite convex
   polygons. Each side of such a polygon is a single A side. The
   number of sides is at least five and at most ⌊2π/δ⌋, where δ is
   the smallest B angle. In particular **B has an angle at most 72°**.
3. At most two A sides in total occur in a nontrivial finite straight
   block, and these can occur only at its ends. There is a finite
   block with a nonzero difference of A length totals on its banks.
   If B is equilateral, **its side length is the sum of two A side
   lengths**, repetitions allowed. In particular two equilateral
   species at these scales require ratio two.

The theorem only imposes the angle condition on the smaller shape.
Neither comparable diameters nor a bound on the number of neighboring
copies along a straight run is assumed.

## Directed count

Use a square of side R, allowing O(R) for any fixed-width band by
packing. A T has a straight tile and a fan of native angles summing
to π. At every vertex send an arrow whenever a native A and a native
B side start together along the same ray. The arrow follows A to
its far end. It arrives at a T where B is straight and an outer
corner of the fan belongs to A. Each such outer A corner supplies
at most one arrival on its straight ray, since the originating
vertex would be the other endpoint of its side.

The fan always contains B. Write m for its number of switches
between A and B in linear order, and c for its number of outer A
corners if the straight tile is B, zero otherwise. Then m≥c.
Indeed with just one outer A there is at least one switch, and with
two there are at least two. The T sends m arrows and receives at
most c. A full vertex sends at least two if mixed and receives none.
The arrows have bounded length. Thus except for O(R) vertices the
following hold simultaneously.

* Full vertices have just one species.
* Every mixed fan lies on a straight B. Every outer A there
  receives its arrow. The fan has either one switch or two with A
  at both ends.

All other T's have B corners only. These conclusions hold also in
any fixed neighborhood after removing O(R) more vertices, since each
exception has boundedly many neighbors in that neighborhood.

## Every short side has a common endpoint

Work in a disk free of exceptions and stay several tile diameters
inside. An A side cannot contain a T. Such a T would have only B
corners in the fan. Either of the B sides along the line extends
past the corresponding endpoint of A by the strict size assumption.
There the A corner is outer at a T with B straight. Its incoming
arrow would require the B side to start at the other end of the A
side, though it starts strictly inside.

The A side therefore has a single partner containing it. If that
partner is A, the same observation on that side forces exact
agreement. If B, at an endpoint interior to B the arrow condition
forces the opposite endpoint to be common.

There are disks of arbitrarily large radius free of exceptions,
since otherwise disjoint disks would give order R² exceptions.
Recenter and pass to a plane tiling limit by
[placement compactness](two-type-uniform-density.md).
Property 1 persists. For each indexed A side there are finitely many
relative partner placements with the indicated endpoint condition.
A partner persists along a subsequence and occupies the entire
opposite open side, leaving no room for any other partner. This
argument lets coincidences arise elsewhere in the limit.

For the next step one further local fact persists. At any vertex of
the A tiles that is on an A-B contact, each contiguous group of A
corners has sum at most π−δ. In the good disks such a vertex has
to be a T with a mixed fan. That fan includes at least one B angle.
For the limit, an A-A whole edge and an A-B side contact can be
distinguished by the species of the partner in the finite choice
just proved. At a fixed A corner follow the chain of A neighbors
across the incident A-A sides. Its length is bounded by the minimum
angle. All of these side partners, including any terminal B
partners, persist simultaneously by a finite subsequence. Thus
each chain is either a full A circle or has the same bound π−δ.
No claim on all other limiting vertices is required.

## Why the patches are convex

Glue A copies along their common whole edges, identifying the two
ends of each glued edge. Keep distinct corner groups separate at
point contacts unless joined by these identifications. Each connected
component maps to the plane by its original placements. Locally it is
a disk, half disk or a sector of angle at most π−δ. In particular
the map is locally an isometry onto a convex neighborhood with its
intrinsic metric.

Between any two points in the component there is a shortest path.
Indeed bounded intrinsic balls meet only finitely many tiles, by
their images in a bounded planar disk and area packing. Closed balls
are compact, so one can take a uniform limit of constant-speed
paths of lengths tending to the infimum. Such a shortest path must
map locally to straight segments by the convex neighborhoods. Its
entire image is therefore a straight segment traversed at unit speed
when parametrized by arclength. This proves injectivity and convexity
of the image, even for possible returns of the component to the same
planar vertex.

The component has a boundary, since otherwise it is open and closed
in the plane by local finiteness and would tile by A alone.
At each boundary corner the exterior turn is at least δ. Their
total is at most 2π even for an unbounded convex set, since the
open arcs of outward supporting normals at distinct corners are
disjoint. Each exposed side has two such corners and there are no
intermediate flat joins. There are thus finitely many boundary
segments, giving a convex polygon. More explicitly the boundary
graph has degree two and has a polygonal cycle. Convexity fills
its interior and the supporting lines of the cycle exclude all
points outside. The polygon contains finitely many A copies by
area. Three or four sides would tile periodically by the elementary
triangle or quadrilateral construction, hence tile by A alone.
This proves property 2.

## Balancing the banks

Use the [straight blocks and positive deformation theorem](bank-length-deformation.md).
Each A side has a simultaneous endpoint with its partner. Hence in
a finite block it occurs only at an end. Two A sides on opposite
banks at the same end would be a whole pairing and constitute the
entire block. This proves the claimed bound.

If every finite block balanced the A lengths separately, multiplying
A by any positive factor while fixing B would preserve all finite
block equalities. There is no condition on infinite blocks for plane
existence. We would obtain tilings for A tending to a point, hence
a B-only tiling by the [shrinking argument](bank-length-deformation.md#a-necessary-shared-length-relation).
That contradicts the assumptions.

When B is equilateral of length b, a nonzero A difference is an
integer multiple of b. A single A side or the difference of two A
sides has absolute value strictly below b. The only possibility is
two A sides on one bank with lengths adding to b, since their sum
is less than 2b. This proves property 3.
