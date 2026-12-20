# Anchored jagged hexagon substitutions force a periodic alternative

19 December 2026. [Independently reviewed](../reviews/jagged-gosper.md). No novelty claim.
This tests a construction for the unrestricted problem. It does not impose
a substitution rule on all tilings.

## Construction and negative result

Try two genuine convex hexagons as geometric realizations of the following
seven-child substitution. The center child meets six ring children in order,
each along a whole side. Consecutive ring children share one side. Each
ring child has three consecutive exposed sides. Choose one of the two
internal vertices of that exposed arc as a distinguished vertex, uniformly
the earlier or uniformly the later in counterclockwise order. The six
distinguished vertices are the images of the six old corners in cyclic
order. Thus each old edge becomes a three-edge path, using two sides of one
ring child and one of its neighbor. The other bank of a shared old edge
uses the same path in reverse. This is the Gosper flower incidence. It
allows nonconvex boundaries. No straight subdivision of an old edge is
required.

Use a finite palette of genuine convex hexagons up to isometry, allowing
reflections. Demand a tower from a single tile, with each level a geometric
whole-edge patch of tiles from the palette. Between consecutive levels
replace every face by the flower, gluing along the specified paths. The
choice of earlier or later can change between levels but is common within
each level. This agreement also follows across an old seam in a trivalent
refinement, since a junction of two children on one bank must face a single
child on the other. The distinguished corners in the new patch must be
the images of the corresponding vertices of the old patch under a single
direct similarity of fixed ratio λ > 1 per step. A global reflection can
be absorbed by reflecting a level and switching its cyclic conventions.
The new patches must have disjoint tile interiors. Assignments of child
shapes and orientations can depend on context and level.

**Claim.** An infinite such tower forces λ = √7 and at least one member of
the palette to be an invertible affine image of a regular hexagon.
Consequently the palette admits a doubly periodic singleton tiling.
The same applies to arbitrarily deep finite towers with the same λ and
palette. In particular no pair sought in the problem can have even this
one construction as its existence witness.

For the finite-tower extension normalize the root by an isometry and undo
the cumulative similarities so that old vertices stay fixed and the tiles
at level n have scale λ⁻ⁿ. For each fixed finite depth the number of such
normalized combinatorial and metric prefixes is finite. Given a first
tile's shape and indexing, propagation over a spanning tree of full-edge
contacts fixes the rest up to finitely many choices. An inherited anchor
edge (the chord between consecutive distinguished vertices) fixes the
global placement of this indexed patch, up to reflection. The normalized
root itself has finitely many possibilities. Thus unbounded depth yields
an infinite tower by successive selection of prefixes of unbounded
continuation depth.

## Regular comparison tower

Use regular unit hexagons in the same abstract incidence at each level.
Here are exact coordinates and the check that the vertices persist. Let
ζ = exp(iπ/3), S = 2+ζ and d = 1+ζ. For the flower centered at 0 put the
other centers at d ζ^i for i modulo 6, all hexagons using the unit vertex
offsets ζ^j. The i-th anchor is

    d ζ^i + ζ^i = S ζ^i.

The path from S to Sζ goes via d+ζ and d+ζ² = 2ζ. Its three increments are
ζ², ζ³, ζ². The other paths rotate this one, and reflection gives the other
choice of convention. Thus the chord has length √7. The regular comparison
uses a direct similarity of multiplier S or its conjugate on the old
vertices, in the unit grid frame, followed by undoing this similarity to
keep the old vertices fixed. Level n has mesh (side length) h_n = 7^(-n/2).

For clarity the flowers really do glue. The regular center lattice is
d Z[ζ]. Centers for the flowers form the sublattice S d Z[ζ] of index 7
by area. The seven offsets 0, d ζ^i are incongruent modulo that sublattice,
since their differences have length at most 2|d| < |S d|. This partitions
the regular honeycomb. Neighboring old cells have reversed paths, since
the sequence of three increments is palindromic and changes sign at the
opposite edge. These paths exhaust the eighteen exposed edges of every
flower. At each honeycomb vertex any two incident cells are edge neighbors,
so there are no additional point contacts between non-neighbor flowers.
The same construction works for the reflected convention and restricts
to any finite patch.

Start the regular tower at the unit hexagon centered at 0. Every stage
contains the open disk D of radius 1/2 there. Indeed the middle segment of
each new boundary path is parallel to neither of its two outer segments,
and its two ends have opposite signed distances from the old chord line,
of magnitude

    (√3 / (2√7)) h_n

at the step from n−1 to n, by the three increments above. The two
intermediate vertices project inside the chord. Moving points of the
path linearly to their projections realizes a boundary homotopy within
this distance of the old boundary. The cumulative bound is

    √3 / (2√7 (√7−1)) < √3 / 2 − 1/2.

Thus the winding number on D stays one from the initial hexagon onward.
Equivalently this follows by summing oriented face boundaries, canceling
internal edges.

## The physical scale

Normalize physical levels as for the finite-tower argument. All physical
patches lie in one bounded disk. Each seven-child patch has diameter at
most 7B λ⁻ⁿ at level n, where B bounds unit physical diameters, and
contains a vertex of the previous level. Sum this geometric series from
the root. The area of the level n patch is at least a 7^n λ^(-2n) for the
minimum unit tile area a > 0. This forces λ ≥ √7.

At each level map the regular patch to the corresponding physical patch by
linear interpolation on triangles joining each face's vertex mean to the
ends of each edge. These maps F_n are continuous across seams. Convexity
puts the physical means strictly inside the faces. On D their Lipschitz
constants are at most

    C λ⁻ⁿ / h_n = C (√7 / λ)^n,

by the finitely many unit triangle shapes and subdivision of straight
segments in D at triangle crossings. The maps agree at all inherited
vertices, since both towers keep their anchors fixed. Pick two adjacent
vertices in D at some sufficiently fine level. Their physical images
remain distinct at every later level. The Lipschitz estimate then gives
λ ≤ √7.

## Recovering a regular affine image at small scales

The union of regular vertices in D is dense there, since h_n tends to
zero. Their persistent images now define a C-Lipschitz map F on that
dense set, hence on D. Only the values at vertices are used. There is
no claim that an old straight edge maps to a straight edge of the limit.

Apply Rademacher's theorem (a Lipschitz map on an open Euclidean domain
is differentiable almost everywhere) at one differentiability point x
of F in D. Choose a regular hexagon covering x at each sufficiently fine
level. All six vertices lie in D. Their distances to x are at most 2h_n.
Writing v_j for the vertices in order, at the given level,

    (F(v_j) − F(v_0)) / h_n
      = DF(x) ((v_j − v_0) / h_n) + o(1).

The tuple on the left is exactly a unit palette hexagon translated to
start at 0, because λ⁻ⁿ = h_n. The tuple inside the derivative is a
translated unit regular hexagon. Along a subsequence both tuples converge
up to selection of orientations, by compactness of the orthogonal group
and finiteness of the palette and indexings. The limiting physical hexagon
has positive area, so DF(x) is invertible. This exhibits the claimed
affine image. Applying the same affine map to the ordinary regular
honeycomb gives the periodic singleton escape.

## Scope and next construction

This is an analytic exclusion with no bounded search, metric fixture or
new plane tiling to catalog. It needs no angle grid, no primitive matrix,
and no assumption about admissible contacts in unrelated tilings. It
does need persistent anchors and a regular comparison with matching
incidences at every scale. The differentiability step works whenever
such a comparison has a common interior disk, shrinking regular mesh,
and matching physical scale. In particular merely changing the geometric
angles in this flower cannot evade it. A different construction could
use nonpersistent anchor positions or a mixed pentagon and higher-gon
incidence with no regular comparison. Neither is decided here.

Compare the [convex dissection bound](convex-substitution-dissection-euler.md),
which requires convex parents in physical space. The regular comparison
above is auxiliary, and even its seven-child unions have reentrant corners.
