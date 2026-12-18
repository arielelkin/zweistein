# Positive changes of lengths with unrestricted contacts

18 December 2026. **[Independently reviewed](../reviews/bank-length-deformation-independent.md).**

## Statement

Let a finite collection of genuine convex polygons tile the plane by
isometries of either hand, with arbitrary side subdivisions. Label each
tile by its prototype and isometry. Give every indexed prototype side
a positive new length, retaining the old unit edge direction in the
counterclockwise list. Require that each new edge list sum to zero.
Write V for the rational span of all original lengths.

**Deformation theorem.** If the new lengths are obtained by applying
one rational-linear map V → ℝ to the old lengths, the new polygons also
tile the plane. If the old tiling was doubly periodic with periodic
labels, a doubly periodic new tiling exists.

For the first conclusion it suffices to respect only the following
equalities in the chosen old tiling. Split every maximal straight
boundary run at all simultaneous endpoints of the native sides on
its two banks. On each finite piece of this subdivision, the two lists
of sides must have equal total new length. For the periodic conclusion
add the analogous equalities for one primitive lap on each periodic
line without simultaneous endpoints. In particular these hypotheses
impose no order condition on the internal breakpoints across the banks.
They concern sums of entire sides only.

The new edge lists define strictly convex polygons with the old
angles. Indeed their successive turns are in (0,π) and sum to 2π.
Project the successive edges after any one fixed edge onto the
inward normal of that edge. The projections are initially positive,
then possibly zero and then negative, with total zero and strictly
negative last term. Thus all other vertices are strictly in the
inward half-plane. This proves convexity and simplicity.

## Rebuilding the surface

Use the [straight run decomposition](unrestricted-one-to-two-periods.md),
§1. Each run is a segment, ray or line partitioned on both banks
by entire sides, locally finitely. Finite ends are simultaneous
endpoints. Call the pieces after splitting at every simultaneous
endpoint *blocks*. An unbounded block may have zero or one endpoint.
Each old native side belongs to exactly one block. The interiors of
the blocks contain only vertices with a straight sector opposite a
fan of native corners summing to π. Call them T's. The two outside
sides of such a fan are consecutive sides of one bank. Every ray
between consecutive native corners, at any vertex, starts a block
there, because both sides on that ray begin at the vertex.

Take an abstract copy of the corresponding new polygon for each old
tile, with its old orientation and hand. On each block replace the
two ordered bank lists by intervals bearing the new lengths. Align
the finite ends. On a line block choose the origins of the two lists
freely. Both lists reach every prescribed infinite end since the
new lengths have a positive minimum. At every coordinate identify
the corresponding boundary points of the two banks by arclength.
Equivalently subdivide at the union of the two endpoint sets on the
new interval and glue the paired elementary segments, endpoints included.
There are only finitely many new subdivisions on each side.

Here are the vertex links of the resulting polygon complex.

* Every old vertex consisting entirely of native corners retains its
  cyclic star. Each consecutive pair is glued at the end of a block,
  independently of the block's new length.
* Each old T retains its native corner fan through precisely the same
  end gluings on its interior rays. Its outside rays still meet at
  the corresponding breakpoint on its own bank. At that coordinate
  the other bank supplies either the interior of a single side, or
  one other such fan. Thus the new link is again a circle of angle
  2π. Both fans can be kept as separate records even if their T's
  are now simultaneous.

These descriptions exhaust identifications at vertices. In fact the
end gluings of native corners alone form the old full cycles and
the old half-fan paths. The remaining gluings are in block interiors.
They close each path against one straight sector or a second path.
So there is no propagation of identifications into additional stars.
In particular a T on one line that is an end of a block on another
line causes no ambiguity. Original T's need not stay in their old
order relative to the opposite bank.

The complex has Euclidean disk charts at every point by the links
and the two-sided edge gluings. The tile orientations from the old
plane give consistent surface orientation since boundary traversals
on paired sides are opposite. For the usual topological construction
one can subdivide the closed faces into triangles, keeping repeated
incidences as separate cells before gluing. Every link is finite and
every face has finitely many incident cells, so the resulting surface
is Hausdorff and locally finite. In particular sufficiently small
neighborhoods in the disk charts involve only their incident cells.
This can also be seen by taking open stars in a barycentric subdivision,
subdividing again to separate any repeated incidences. The surface
is connected. All tiles along each old block are connected across
the rebuilt interval by the two lists and their gluings, so each
old adjacency remains in one component. The old tile adjacency
graph was connected by paths missing vertices.

## Completeness despite arbitrarily short contacts

Let s be the smallest new native side length. In the subdivided
boundary graph the edges shorter than s/2 form a matching.
At a vertex any ray between two native corners begins with a
segment of length at least s. At a T only its two collinear rays
can be short. If both were short, both neighboring breakpoints
would have to be endpoints on the opposite bank, since the current
bank goes at least s each way. They would bound a native side of
length less than s there. This is impossible.

Join a fixed interior point of each tile to its successive subdivided
boundary vertices. The distances from these centers to supporting
lines have a common positive lower bound r by finitely many prototypes.
Group the triangle vertices into pairs joined by short boundary edges
and remaining singletons, including all centers as singletons. For
each group use the continuous function which is one on that group
and zero on all other vertices, extended affinely on the triangles.
This definition uses corner values even for repeated incidences.

All functions have a common intrinsic Lipschitz bound M. On a triangle
with a short base its two base values agree, so the gradient has norm
at most 1/r. All other triangles have base at least s/2, height at
least r, and uniformly bounded diameter. Thus their affine gradients
are uniformly bounded as well. This gives a local bound in every disk
chart and hence the same bound for the path metric. At any point at
least one function is at least 1/3 by barycentric coordinates. Its
support lies in a finite union of compact closed triangles incident
to its group. The open ball of radius 1/(4M) about that point lies
in this union. A Cauchy sequence therefore has its tail in a compact
set and converges.

A connected complete flat surface without boundary has Euclidean
plane as universal Riemannian cover. To recall the argument, the
cover is complete by lifting geodesics extended on the base.
Continuing a disk chart along paths in the simply connected cover
gives a well-defined developing local isometry into the plane, by
subdivision of a homotopy into chart neighborhoods. Any straight
segment in the plane lifts from any chosen preimage of its start
by geodesic completeness. Lifting the radial segments in an open
disk from each preimage of its center gives disjoint sections covering
the preimage of the disk, by uniqueness and reversal of the lifts.
This is a covering of the plane and thus an isometry. Each original
closed polygon map lifts from its simply connected polygon domain.
Its interior maps by a single Euclidean isometry, hence so does its
closure. The lifted polygons therefore tile the plane.

## Periods and reversing a deformation

For a doubly periodic source use a rank-two lattice preserving the
labels and frames. Every unbounded run is a complete line parallel
to a lattice vector, by the separation argument in the
[period obstruction](periodic-area-pencil.md). A line with simultaneous
endpoints has only finite blocks because those endpoints repeat.
A line without them has a primitive stabilizing translation. Both
banks are periodic and the equal new lap lengths let that same
abstract translation act by a common shift on the two rebuilt lists.
Choose origins once per orbit. Finite blocks have trivial stabilizers.
Thus all gluings can be made lattice-equivariant. Equivalently,
perform the gluings on finitely many polygon copies modulo the
lattice, using circles of the new lap lengths on the line blocks.
The link argument still applies since native corner occurrences
are counted with multiplicity and translations have no stabilizer
on any finite star. The resulting compact orientable flat surface
has plane universal cover. Its deck group acts freely by orientation
preserving Euclidean isometries, hence by translations. Compactness
requires two independent translations. This proves the periodic part.

Consequently any periodic witness for a perturbed pair transfers
back if its finite block and lap equalities hold at the desired
original lengths. This includes every witness where these equalities
follow from rational identities already valid on the original list.
A single period can first be replaced by a rank-two witness by the
[strip theorem](unrestricted-one-to-two-periods.md), checking the
equalities on the resulting witness. A commensurable perturbation
can introduce extra equalities. There is no general reverse implication
from periodicity at that perturbation without checking the witness.
In contrast, an injective rational-linear change on V has a
rational-linear inverse on its image and preserves both existence
and existence of a periodic alternative. If prototypes coincide
after a change, retain the indicated labels and frames when reversing
a particular witness.

## A necessary shared length relation

Let A,B be convex polygons, neither of which tiles alone. If they
tile together, their two rational spans of native lengths intersect
nontrivially. Indeed, if the spans form a direct sum, fix A and
multiply B by any ε>0 via a rational-linear assignment. The theorem
gives a tiling by A and εB. Since B cannot tile alone, there is a
finite R such that no disk of radius R can be covered by an
interior-disjoint packing of B copies. Otherwise center the disks
at the origin and use the [tile compactness argument](unrestricted-one-to-two-periods.md),
§1, to obtain a whole-plane B tiling. Hence every disk of radius
εR in the deformed tiling meets A.

Let ε tend to zero. The A copies alone form packings by a fixed
polygon with uniform local bounds on their numbers. Extract a
subsequence on bounded sets by ordering their centroids and taking
limits of centroids and frames. The εR bound ensures enough copies
in each sufficiently large ball for any fixed index. Disjoint
interiors persist, and every point has distance tending to zero
to one of a bounded set of indices. The limit tiles the plane by A,
a contradiction.

In particular, for a pentagon and an n-gon of joint rank q ≥ 9,
the pentagon rank must be at least 10−n, the partner rank at least
five, and at least one rational equality couples the two length
lists. The same proof of shared span works for any partition of
a finite family into two subfamilies neither capable of tiling alone.

This uses no assumption on a maximum block length, minimum elementary
contact, original partial-side incidences after deformation, or
strictly positive density of both species uniform over deformations.
No classification, general upper bound on rank, or construction of
a new plane tiling by specific shapes follows here. No priority claim
is made.
