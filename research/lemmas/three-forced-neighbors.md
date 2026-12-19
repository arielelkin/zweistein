# Three prescribed neighbors force a periodic alternative

18 December 2026. **Internal proof awaiting independent review.**
Analytic. No angle, length, side count or whole-edge restrictions.
The strip idea extends the straight-chain cut in
[the golden filler argument](golden-filler-shared-length-gate.md#periodic-escape-when-both-counts-are-three).

## Theorem

Use the unrestricted plane tilings of the problem. Assume B occurs
within a uniformly bounded distance of every point (automatic if A
does not tile alone by local compactness). Index each B copy by a
placement isometry from a fixed model, including its hand.

Fix three isometries g₁,g₂,g₃ such that the model B has three distinct
neighbors gᵢB across positive-length contacts. Suppose for every B
placement f the three placements fgᵢ occur with those indices. Then
the pair admits a tiling with a nonzero translation. Other contacts
and all of A are free. The hypothesis still suffices if the failures
on B have density zero along a sequence of growing squares. In fact
arbitrarily large disks without failures suffice.

More generally, one may replace the three neighbors by any finite set
of prescribed positive-length B neighbors whose generated group
contains a nonzero translation. Two half-turns about distinct side
midpoints already suffice in this version.

In particular, for a pair forcing aperiodicity, **every** fixed triple
of B neighbor placements must fail within uniformly bounded distance
of every point, even when optimizing the indexing separately in each
tiling. Otherwise use arbitrarily large disks from different tilings
and the uniform density of B from the singleton obstruction. The
conclusion concerns a periodic alternative, not a symmetry of the
starting tiling.

## Proof

First take a limit about centers of arbitrarily large clean disks.
Such disks follow also from zero density by deleting fixed-radius
neighborhoods of the failures. The usual compactness here follows by
diagonal extraction on bounded sets of tile centers with compact
orientation and index data. For example order tiles by distance of
centroid from the origin. The number in each bounded disk is uniformly
bounded by area packing, and for each fixed index the distance is
bounded above by coverage and bounded tile diameter. Extract limits
at all indices. Interiors remain disjoint, which also prevents
coalescence, and each point remains covered since its covering tile
has bounded index. Each required neighbor occurs in the limit by
bounded index and the exact fixed relative pose. Taking a further
limit also establishes the uniform presence assertion for B when no
A-only tiling exists, by contradiction using disks avoiding B.

Write S for the semigroup of products of the prescribed motions,
including identity, and G for their group. From any B occurrence f
all indexed placements fS occur. A rotational generator of irrational
angle would already give infinitely many tiles in a bounded set,
impossible. Thus if some generator is a nonzero translation or a
glide reflection with nonzero glide, S contains a nonzero translation.
Otherwise every generator has finite order and S=G.

For three neighbors G cannot be finite. Indeed a finite group fixes a
point O by averaging one orbit. All the tiles in the orbit of the
model are then equidistant from O, with disjoint interiors and each
having at least three distinct neighbors in the orbit. If they contain
O, a positive-length contact between two of them must be on a line
through O by convexity and disjoint interiors. The angular sectors
there have disjoint interiors, so each has at most two such neighbors.

If their common distance is positive, the finite simple contact graph
(counting only positive-length contacts) is outerplanar. Draw each
edge by joining interior tile centers through an interior point of
the contact, using straight segments. All centers can access the same
central face via segments to the nearest points of their tiles to O,
then radially inwards through the empty open disk to O. Choose the
contact points away from the finitely many nearest points. The access
segments meet the graph only at their own centers by convexity. Taking
this face as exterior proves the assertion. A simple outerplanar
graph has a vertex of degree at most two (complete to a triangulated
polygon and take an ear, or first join components and bridge across
cut vertices within the outer face). This contradicts minimum degree
three.

An infinite G with this locally finite orbit contains a nonzero
translation. Otherwise its orientation-preserving subgroup consists
of rotations and identity, and is abelian since commutators there are
translations. A nonidentity rotation would then have its unique center
fixed by this entire subgroup, giving a bounded orbit and hence a
finite subgroup. A trivial subgroup also gives finite G since the
index is at most two. This proves in all cases that S contains a
nonzero translation t by a vector v.

### From one-way products to periodic cuts

Choose a word for t. The finite sequence of prefix placements, starting
at the identity, gives a path from B to tB through positive-length
contacts. Every occurrence f yields this path repeated forward forever.
We need the path repeated in both directions. For any prefix of length
k in the generators, right multiplication gives an injection of indexed
placements into themselves, moving centroids by a uniformly bounded
distance depending on the word. Inside a square of side R, at most
O(R+1) B placements are missed by this injection, since only images
escaping across the boundary can contribute a deficit and fixed-width
boundary bands contain O(R+1) tiles. Apply this to each generator,
delete fixed-radius collars and take another clean-disk limit. Both
forward and inverse neighbors now exist at every B. In particular
the entire bi-infinite periodic path occurs at each f. This argument
also handles glide generators whose inverses need not be positive
words.

In model coordinates take the union of the path tiles for all integer
repetitions, invariant under v. Inside this union one can draw a
simple polygonal line invariant under v and running along the path.
Here are details to avoid assuming a straight or non-self-intersecting
path of centers. Draw a polygonal path between interior points p
and p+v through interiors and relative interiors of shared contacts,
avoiding all tile vertices. In the cylinder modulo v it is a closed
curve of winding one. Perturb within these open passages to general
position, with transverse crossings of seams. Split at self-crossings
into simple cycles, at least one of nonzero winding by additivity.
Such a cycle winds once up to sign by the Jordan curve theorem on the
punctured plane. Its lift is the required simple proper line, with a
periodic finite list of tiles containing its points. At every seam
crossing both incident tiles belong to that list modulo v. The line
lies at bounded distance from its axis, and separates the two outside
half-planes of a sufficiently wide parallel strip, by the cylinder
separation or the Jordan theorem.

Draw this same model line at every B placement f. Only finitely many
directions result. Indeed, fix one line. Any nonparallel line must
cross it since its tails go to opposite sides of the strip. At an
intersection the lines pass through at least one common tile since
they avoid vertices and use only interior passages or two-tile seams.
The first line uses finitely many indexed orientations and the common
tile on the second occurs in its fixed finite list modulo translation.
This leaves finitely many orthogonal parts for the second placement.
Parallel lines also have finitely many such parts.

Every B centroid lies at bounded distance from its associated line.
By uniform presence these lines come within bounded distance of every
point. For some fixed orthogonal part, offsets transverse to the lines
must therefore be unbounded, since finitely many bounded-width strips
cannot do this. Choose two placements with that same part and so far
apart transversely that their containing strips are disjoint by more
than two tile diameters. Their lines and the tiles cut by them match
exactly by a translation w with nonzero transverse component.

Repeat the closed region between the lines by w. Its translates cover
with disjoint interiors since the translated lines are ordered in
disjoint parallel strips escaping in both directions. The clipped
tiles rejoin exactly across every cut by equality of the translated
lists, even if a line crosses a tile more than once. Thus a genuine
tiling has period w. No condition on the filling between lines was
used.

## Seven-sided application

Assume the half-integer and strict lower-angle hypotheses of
[lone native corners](species-lone-corners.md), neither species tileable
alone and B seven-sided. Tag each of sides 1,3,5 there by its length
and unordered pair of endpoint angles. If these three tags are distinct
and each pair has unequal entries, any plane tiling implies a periodic
alternative. Indeed, outside a zero-density set the partner tag at
each of these sides is uniquely prescribed by complementing both
angles in 3/2. Their inequality uniquely orders the endpoint match.
The opposite interior half-plane then fixes the placement, even
allowing reflections. The three neighbors are distinct by convexity.
The theorem applies after taking a limiting frequency subsequence.

Thus a forcing pair here requires either a repeated tag or equal
angles at both ends of some odd side. This leaves genuine ambiguities
unresolved. No existence of any particular tiling is asserted.
