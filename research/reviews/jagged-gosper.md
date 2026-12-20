# Independent review of anchored seven-child hexagon towers

19 December 2026. **Verdict — valid.**

## Claim and hypotheses checked

I checked [the jagged flower argument](../lemmas/jagged-gosper.md).
For a fixed finite palette of genuine convex hexagons and fixed step
ratio λ > 1, an infinite tower or towers of unbounded finite depth with
the specified incidences and persistent corners require λ = √7 and
an affine-regular member of the palette. That member tiles by two
independent translations. The hypotheses include full-edge patches,
disjoint interiors, a common choice of distinguished corner within each
step and a single similarity taking all old vertices to their anchors
at that step. I allowed changes of convention between steps, individual
reflected shapes and arbitrary context dependence.

## Incidences and placement

I tried shifting the ring indexing and reversing the individual
children. With ζ = exp(iπ/3), d = 1+ζ, the cell at d touches cells
in directions 150°, 210°, 270° within the flower. Its exposed edges
have outward normals at 330°, 30°, 90°, in order. Thus the first
internal corner is d+1, the second is d+ζ. From the first to its
analogue at dζ the successive steps are u, w, u with u = ζ² and
w = −1. Their sum is (2+ζ)(ζ−1). The opposite path starts at
−(2+ζ) and uses −u, −w, −u. Translating by (2+ζ)d puts its start
at (2+ζ)ζ and reverses the original path exactly. Rotation gives
all six matches and conjugation handles the other convention. In a
trivalent refinement a two-child junction on one side must meet a
single child on the other. On reversing a shared path this requires
the same two-plus-one convention in both parent boundary traversals.

In the basis 1,ζ the multiplier 2+ζ has columns (2,1), (−1,3)
and determinant 7. Distinct center offsets differ by at most 2|d|,
strictly below the shortest nonzero sublattice distance √7 |d|.
All seven cosets occur. This rules out double occupancy. The six
matched paths account for 18 exposed edges, also obtained by
subtracting twice the 12 internal contacts from 42. Every pair of
regular cells incident at a vertex shares an edge. Restriction to
the previous patch therefore introduces no extra vertex
identifications between otherwise unrelated flowers. This justifies
using a continuous facewise map on the comparison patch.

Continuous freedom of placement could obstruct a finite branching
argument. After undoing accumulated similarities, fixing a labelled
first face up to isometry leaves finitely many choices on the
connected full-edge contact graph of each level. Two distinct
inherited endpoints fix the placement of that whole graph up to a
possible reflection. Root normalization removes the initial free
isometry. Thus finite prefixes admit successive selection at
unbounded continuation depth, without a metric limit that might
collapse a face. Reflecting an entire level interchanges cyclic
conventions uniformly. Independently reflecting a tile changes its
labelling but leaves the cyclic correspondence of its geometric
corners available.

## Common domain, scale and differentiability

For the path above let c = 2u+w. The projections of the intermediate
vertices onto c, as fractions of the chord, are 5/14 and 9/14 since
u·w = 1/2. Their signed distances are opposite with magnitude
√3/(2√7) in new mesh units. Linear projection therefore traverses
the old segment once. Accumulating deviations gives a bound
√3/[2√7(√7−1)] from the initial boundary, less than √3/2−1/2.
No boundary homotopy crosses the open half-unit disk. The winding
number there remains one and cancellation of oriented interior
edges gives coverage, including points on those edges by closure.
This step would fail if one only knew the diameters went to zero.

On the physical side, each level-n child is within 7Bλ⁻ⁿ of an
inherited vertex along the connected seven faces. Summability and
the area lower bound a(7/λ²)ⁿ give λ ≥ √7. The triangle maps agree
on edge endpoints and hence along seams. On the common convex disk
one can subdivide any segment into parts in single triangles,
including segments on subdivision lines. The resulting Lipschitz
bound C(√7/λ)ⁿ contradicts persistence of any fixed adjacent vertex
pair inside the disk if λ > √7. Such a pair exists by taking a
sufficiently small cell covering the center.

I tested whether oscillating orientations or a singular limit could
discard every palette shape. With equal scales any two inherited
vertices coexist at every sufficiently late stage, so the uniform
Lipschitz bound holds on their dense union. The continuous extension
to the disk satisfies the hypotheses of Rademacher's theorem. At a
differentiability point the six errors divided by mesh vanish
simultaneously since all distances are at most twice the mesh. This
also holds if the point is itself a vertex. One can select a single
species and indexing and then a converging pair of orthogonal frames
for the physical and regular tuples. Both translated limiting tuples
retain positive area, so the derivative taking the regular tuple to
the physical tuple has rank two. No passage to a limit of straight
edge images or injectivity of the limiting map is required. Applying
the resulting affine map to the honeycomb preserves its two independent
periods up to the invertible linear part.

## Defects, repairs and remaining uncertainty

No defect found and no repair required. This analytic check uses
Rademacher's theorem as stated. It gives no obstruction to drifting
anchors or other incidences without such a comparison tower. It
does not establish which pairs admit unrestricted plane tilings.
No novelty or new metric example is assessed here.
