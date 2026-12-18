# Independent review of the periodic area pencil

18 December 2026. **Verdict valid.** The [theorem](../lemmas/periodic-area-pencil.md)
gives necessary conditions on a pair of finite convex polygons neither
of which tiles alone, assuming that some tiling has a nonzero translation.
One common positive rational inventory ratio must realize the determinant
identity over the direction field. I checked the dimension, rank, index
and isotropy consequences separately.

## Attempts to break the geometric reduction

A singly periodic tiling need not itself have a second period. The
[strip theorem](../lemmas/unrestricted-one-to-two-periods.md) only
constructs another tiling. I checked its use of finite bank sums for
bounded runs, minimum strip width, and repetition along a cylinder.
A limiting long internal run cannot collapse onto a strip boundary,
because a tile reaching into the gap near its midpoint would be confined
to less than twice the minimum inradius. A transverse sequence approaching
the direction of a fixed period is excluded by the same argument with its
translated copy. When one complete parallel boundary line remains, all
cylinder collars and their bounded contact paths can be taken far from
it. This gives exactly the existence statement used here. Both species
persist in the resulting lattice tiling by the singleton hypothesis.

I tried a ray of irrational lattice slope extending only forward. For a
direction with irrational ratio of perpendicular basis projections, the
integer combinations of projections contain arbitrarily small nonzero
values by the fractional-parts argument. Regardless of the longitudinal
shift, the ray and its translate have an infinite common projection
interval. A tile reaching the open gap well beyond both starting points
cannot cross either ray or escape by its ends. The diameter and inradius
bounds contradict this. In rational slope the period in that direction
extends a ray to both infinities. Consequently the only nontrivial
stabilizers of nondegenerate runs are infinite cyclic groups on full
lines. Unbounded collections of arbitrarily long finite runs would
cause no error in the algebraic argument.

I also tried two banks whose native endpoints are completely disjoint,
with a relative slide outside the rational span of all lengths. Their
arbitrary zero origins give increments even when the map at physical
lengths fails to be the identity. No injectivity of that map is required.
The primitive parallel period maps each bank to itself. From **each**
endpoint on the given bank one lap consists of whole native sides,
so the difference of the assigned coordinates over a lap is the same
linear form on both banks. If any simultaneous endpoint exists, a
single common origin works at every simultaneous endpoint by rational
additivity. Differences on subdivided edges therefore descend on every
line orbit. Finite runs have their own common endpoint origins and
trivial stabilizer. No value on an arbitrary fraction of a length enters.

## Lifts, signs and coefficients

A reference tile frame can be normalized to the identity or reflection
in the horizontal axis by rotating the whole plane. Across a positive
contact the next orthogonal frame is determined by the two collinear
side directions, their signs and the choice of hand. Express it using
the basis of a unit vector and its quarter turn, whose inverse matrix is
the transpose. The resulting coefficients are in the real direction
field K. Avoiding vertices on a compact connecting path reaches every
tile in finitely many steps. Choices of indexing on symmetric tiles do
not affect a numerical length or its assigned value.

A finite edge circuit splits into simple circuits and backtracks. The
interior of a simple circuit consists of finitely many whole tiles by
local finiteness. Cancelling internal increments establishes a potential
on the plane, with constant changes under the two basis translations
by connectedness. Each change can be computed on a finite edge path
whose coefficients lie in K, even if the physical period vectors are
outside K. Interpolation need not have coefficients in K. The centroid
values respect the same translations. The signed area boundary formula
on a positively oriented parallelogram leaves precisely the determinant
of the two changes after the opposite paths cancel. Even when a tile
intersects its own projected image along the boundary of the quotient,
cut-and-translate integration counts it once up to measure zero. A
reflected tile reverses the reference traversal and the ambient area
orientation simultaneously. Intermediate collinear vertices telescope
for signed area even if an assigned edge reverses or collapses.

## Algebra and limits

In [the area proof](../lemmas/area-signature-obstruction.md), only the
fixed-direction signature calculation is needed here. The support
matrix has exactly the two translations in its kernel throughout the
turn homotopy, because zero signed lengths make all successive line
intersections coincide. On quotienting out translations each polygon
therefore has one positive direction. The map into the pair of length
lists is injective, so codimension two suffices to obtain a negative
definite subspace. Restricting the determinant form of signature (2,2)
gives the claimed dimension bound. No claim that every length
deformation has bounded increments on an arbitrary plane tiling enters.

At rank four the map to matrix entries is invertible, and the polarized
determinant has Gram determinant 1/16. At rank three a nonsingular
three-space maps injectively and meets the two-space of zero first
columns nontrivially over K. The identities are polynomial over K, so
real embeddings preserve them. These tests are necessary. They give no
converse tiling statement, no advance choice of frequency ratio from a
proposed construction, and no implication of plane existence.

No repairs were required. This review covers the analytic theorem and
its cited proof dependencies, without certifying a search implementation.
