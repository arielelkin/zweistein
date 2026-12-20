# Three matched side indices in arbitrary nonparallel directions

19 December 2026. [Independent review](../reviews/three-nonparallel.md) passed.

Use a finite set of genuine convex polygon species and permit all
isometries. Suppose one plane tiling has a species A occurring within
a bounded distance of every point. Fix three pairwise nonparallel
sides of A, in a consistent indexing of copies by placement isometries.
Suppose every positive-length contact involving each selected side
is with the same indexed side on another A. Then the unmarked family
has a tiling with a nonzero translation. Contacts need not be whole,
and nothing is required of the unselected sides or other species.

In fact it suffices to have arbitrarily large disks free of centroids
of A copies violating the contact condition. This includes violations
of vanishing density in a sequence of growing squares with a common
bound for the distance to A.

For two pentagons this covers three lengths occurring just once
among the ten slots and on a single species, **if there is a
whole-edge witness**. Indeed a parallel pair on a pentagon gives
adjacent supplementary angles on the two-step path, hence the
[singleton alternative](pentagrid-pentagon-angular-reduction.md).
Either a species has a singleton tiling and the
[imported classification](pentagrid-pentagon-monohedral-filter.md)
applies or both species are [uniformly present](two-type-uniform-density.md).
Numerical uniqueness alone cannot enforce the contact condition in
an unrestricted witness.

## The selected graph and an auxiliary triangle

This uses the [overhang reduction](private-triple-heading-overhang.md),
[connectivity](heading-contact-connectivity.md), the last section of
[the two-species heading argument](heading-two-species.md) and
[physical reassembly](heading-array-realization.md). We give the
argument for transferring arbitrary vertex lists below, including
the case of variable valence. No arithmetic condition on headings,
or preassigned hand on any row, enters the proof.

Assume no periodic alternative. First take an indexed placement
limit with no failed contacts, as in the overhang proof. Across an
open subinterval free of vertices, a sufficiently small disk sees
only two tiles, so the positive contacts persist in approximants.
The same reasoning applies to subsequent limits. By averaging on
the translation orbit closure and using [finite straight
runs](straight-run-purification.md) obtain a witness with every
selected contact whole. Indeed on a finite run each component of
sides joined by positive overlaps has the same total interval on
its two banks. A component containing a selected side has a common
index and length throughout. Both interval partitions then coincide.
This part of the overhang proof does not use any of the heading
tests. The uniform distance bound survives.

Draw the graph G on A centroids with edges through matched midpoints
of selected sides, using straight spokes inside tiles. It is an
embedded trivalent graph with the three slots in cyclic order up to
hand. By the connectivity part of [the connectivity proof](heading-contact-connectivity.md),
it is connected. Only pairwise nonparallelism and the stated matching
property are needed there. We use this result also on subsequent
limits.

For clarity, there is a common nondegenerate auxiliary triangle for
this graph. Take the unit vectors of the three selected sides in
counterclockwise model traversal. They have a linear dependence
with all three coefficients nonzero by nonparallelism. Assign each
selected side the corresponding coefficient times its directed unit
vector in physical boundary traversal, and assign zero to all other
sides. Across matched sides these vectors are opposite. Each tile
closes. The three nonzero increments on any A in physical
counterclockwise order make the same triangle up to isometry with
a common orientation sign. Reflection of the tile also reverses
the traversal. If necessary postcompose all increments with one
fixed reflection for positive triangle orientation.

The increments have a global integral on the physical planarized
tiling. Subdivide at every native vertex, keeping zero on all
unselected fragments. Every finite closed walk has zero sum by
splitting at repeats and adding the finitely many enclosed tile
boundaries. Thus each triangle has a position in one common plane.
Across a selected contact both triangle edges coincide and the
triangles locally lie on opposite sides. No global embedding has
yet been asserted.

## Obtaining a plane of triangles

Take the finite graph induced by A centroids in a square of side R.
Only O(R) vertices lose neighbors by bounded diameter and area packing.
Write V,E,c for its numbers of vertices, edges and components.
Each component reaches a missing neighbor by connectivity of the
infinite graph, so c=O(R) and 2E=3V+O(R). Count boundary walks of
components separately with their inherited cyclic orders. There
are E−V+2c by planar Euler, including one per isolated vertex.
Only O(R) walks visit vertices of reduced degree.

Every remaining walk traces a full cycle of successive auxiliary
triangle corners about one common developed vertex, since consecutive
triangles agree on the traversed edge. Its angles therefore sum to
a positive multiple of 2π. All walks together use at most πV in
distinct triangle sectors when counting the complete cycles, with
each occurrence a separate sector. The V/2+O(R) complete cycles
therefore leave just O(R) sectors outside them and in cycles with
sum greater than 2π, by the positive minimum triangle angle. More
explicitly the sum of the excess over 2π plus the angle weight of
all sectors not on complete cycles is O(R), which bounds the number
of excessive cycles and then their total size.

Translate to the centers of increasingly large inner disks avoiding
those exceptional sectors and the frame, possible by packing for
each fixed radius. Pass to a placement limit, retaining whole
selected matches. All walks now close with angle 2π, since these
cycles have bounded length and selected neighbors pass to the limit
in a finite number of steps. Uniform presence and connectivity
hold again.

Glue one triangle per A along each paired edge according to this
graph. The result is a connected oriented surface, with vertex links
exactly the complete cycles just found. It is locally Euclidean, and
has a single-valued local isometry into the plane by the global
integral, taken anew on the limiting tiling. This surface is complete.
Indeed the triangles are congruent and the valence bounded, so
the closed triangles meeting a fixed triangle at any point form
a finite neighborhood of it with uniformly positive distance to
exit. There are finitely many combinatorial types of these finite
gluings and the fixed triangle lies in the interior in each. A
Cauchy tail is therefore in a compact union of triangles. By the
complete local isometry theorem the map covers the plane, hence
is an isometry since the plane is simply connected. This gives
a genuine edge-to-edge triangle tiling with the same indices on
matched sides.

## Restoring the physical polygons

Each triangle vertex gives a simple cycle in G, as the incident
triangles are distinct and in cyclic order. Its physical drawing
bounds a disk whose interior is disjoint from G. Indeed all other
spokes at that circuit leave on the same side, by the cyclic
orders. The empty side cannot be the unbounded side since G is
connected, infinite and locally finite. The disks tile the plane.
They occupy precisely the sectors between consecutive spokes at
each centroid and both sides of each open edge. They have uniformly
bounded diameters by the cycle bound, so local finiteness makes
their union closed as well as open. Distinct interiors are disjoint
by the empty-side property.

A disk contains at its boundary centroids the full corresponding
sectors of A between consecutive midpoint spokes. The interiors of
these sectors cannot cross the graph. Every other tile species
inside it lies wholly inside the closed disk, since its interior
misses G. In particular unselected contacts and any smaller tiles
can be kept exactly as found.

Apply the [observed triangle word theorem](triangle-right.md) to
the auxiliary tiling. Take a periodic triangle tiling with only
observed vertex words, and quotient by a translation lattice,
using a sufficiently large multiple of both periods to keep local
neighborhoods embedded. On the dual cell at each vertex use a copy
of a corresponding physical disk, reflecting if necessary. To see
why the word suffices, read its successive ray labels. Each consecutive
pair specifies the two incident slots and the sector between them
missing the third slot. Their order in the oriented walk fixes the
tile's hand. A shared slot then fixes the other copy relative to the
first, since the two hands and matching full sides determine the
placement. Thus the active portions are determined up to isometry
by the word. Even if two different fillings are available, only
one is needed.

Along a dual edge put the two corresponding boundary paths together,
respecting the two centroid ends and the selected midpoint between
them. The two disks use exactly the same lengths there, since each
indexed spoke has fixed length. At that midpoint the incident
sectors have the same placement as across a physical matched side.
At each centroid the three sectors form the same oriented A copy,
since the indexed triangle fixes the cyclic order. Thus the glued
surface is locally flat, including at the joints. The disks have
the dual cell incidences of a torus, since a boundary homeomorphism
of disks extends over the disk. Its universal cover develops
isometrically onto the plane. The pieces around each centroid join
to the original convex polygon, and the remaining tiles are whole
within the disks. Nonidentity deck transformations act as nonzero
translations. This contradicts the assumption and proves the claim.

The theorem makes no claim when other slot indices or species can
also mate the three selected slots. A parallel pair among them
prevents the nondegenerate triangle construction.
