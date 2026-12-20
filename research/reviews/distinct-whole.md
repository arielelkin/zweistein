# Independent review of distinct side lengths and whole contacts

19 December 2026. **Verdict — valid** for the [theorem](../lemmas/distinct-whole.md)
and [finite implications](../searches/pentagon_high_partner.py).

## Claim and hypotheses

Each of two genuine convex polygons has pairwise different lengths
within its own side cycle. Any one edge-to-edge plane tiling implies
existence of a doubly periodic tiling under the unmarked rules.
Either hand is allowed and the conclusion may omit a species.
The argument needs no generic angle, orientation or length assumption
beyond internal distinctness. In particular a length on one polygon
may occur on the other.

I checked the scope of the [two-pentagon reduction](pentagons-distinct-whole.md)
and [hexagon reduction](../lemmas/hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md).
The latter supplies rank two directly by Result B. The former covers
all partial identifications of the length sets. These are imported
results with existing reviews. No reclassification of monohedral
pentagons enters this audit. In the [row proof](pentagon-rail-distinct.md)
the needed consequences of excluding singleton tilings are persistence
of each species in whole-edge limits and absence of supplementary base
angles. The first follows here by the count below, and supplementary
angles already supply a periodic alternative by the
[half-turn construction](../lemmas/pentagrid-pentagon-angular-reduction.md).
Triangles and quadrilaterals have the usual periodic tilings. One
can also glue two identically oriented copies on corresponding
edges with reversed traversal. The quadrilateral gives two links
of total angle 2π each. The triangle gives a parallelogram by
gluing just one edge.

## Attempts to lose a species or evade the simultaneous selections

For a square of side R, replacing counts by centroid with incidence
counts costs O(R) tiles by the positive minimum area and bounded
diameter. The angle sum gives 2V = S − 2F + O(R) in the lemma's
notation. The sum of degrees is S + O(R), giving S ≤ 6F + O(R)
and at least S − 4F − O(R) trivalent vertices by charging four
corners to every vertex of higher degree. In a singleton tiling
with five or six distinct sides, a triple would require a triangle
of adjacency on the cycle of names. Even reflecting any of the
three sectors cannot give that triangle. For a singleton with more
than six sides the first bound already fails.

If centroids of one type have density tending to zero along any
sequence of expanding squares, fixed-width neighborhoods of those
centroids occupy o(R²) area there, including the boundary error.
One obtains arbitrarily large disks free of that species by adding
one diameter to the exclusion radius. Anchor a central tile and use
the finite choices at each whole-side match. A path to any given
bounded disk requires boundedly many steps by perturbing a segment
to miss vertices and counting tiles meeting a slightly enlarged
disk. Thus a diagonal limit retains full coverage and whole matches.
This rules out sparse loss and also handles one species omitted
initially. Alongside a hexagon a polygon of more than six sides
would have to be sparse by the first bound.

For each consistent selection exactly S − 2F + O(R) Y rays are
counted at the vertices, since each matched Y edge contributes
two endpoints and uses two native Y sides. A cyclic star has no
adjacent X rays and at least three rays, hence at least two Y.
For any fixed radius even the union of neighborhoods of all excess
stars over all selections has area O(R), since the palette is fixed.
Taking one clean limit is justified, and both species still occur.

For n ≥ 8, three private sides always contain two nonconsecutive
ones. With three or four shared lengths, either private P side has
at least one nonconsecutive shared choice, which on Q has at least
four private choices before excluding its neighbors. With all five
shared, a five-cycle of required adjacencies cannot be a subgraph
of the longer Q cycle. If a Y chain has length one, it contributes
zero interior sides, so the bound n − 6 for the two chains remains
valid. At either endpoint of an interior Y side the two rays of Q
are already both Y rays of that star. The neighbor's other ray is
distinct from them because two genuine angles fall short of 2π.
It must be X. This holds at both endpoints even for reversed
mates. Q has no second occurrence of that length, and P has just
one side between X sides. The at least two required lengths cannot
both equal it.

## Independent finite verification

The [checker](distinct-whole.py) reads the [transcript](../certificates/pentagon-high-partner.txt)
without importing the search. Both commands completed with locked
Python 3.12.16 and assertions enabled, without a solver, random seed
or resource cutoff. The first command reproduced the transcript
byte for byte.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_high_partner.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/distinct-whole.py

For n in {6,7}, choose a subset of P names and place them injectively
into Q positions. The count is the sum over k of binomial(5,k)
times n!/(n−k)!. Minimize words over the two independent dihedral
groups. Private Q positions are holes in that comparison and get
distinct names before testing. The checker enumerates subsets of
length names for X and verifies at least one valid selection in
every orbit.

I represented the corners as edges of a multigraph on the length
names, with the species distinguishing parallel edges. A star is
a closed walk of length three or four. The checker allows repeated
vertices and edges, tries every initial directed edge and tests all
selections on each walk. Each flank at a matched ray has a unique
other corner of that species along the side, found from the cycle
of names. This tests opposite support without signed index arithmetic.
Both senses of an endpoint are recorded, and deleting unsupported
walks until stable is necessary because all actual neighbors persist
at every deletion. The search formula also checks out. Crossing the
edge advances the first corner by its sign and moves the second
back by its sign, exchanging their order at the far endpoint.

| Q sides | Injections | Orbits | Empty | Impossible P neighbors | Gluable cases | Minimal sets |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 4051 | 48 | 43 | 1 | 4 | 5 |
| 7 | 9276 | 86 | 83 | 0 | 3 | 4 |

For the sole odd case, Q = (0,2,4,1,3,10), every P corner forces
different species on its two flanks. Checking all 32 assignments of
neighbor species around P confirms the contradiction. In the other
seven nonempty cases I checked **every** subset of surviving stars
covering the native corners and closed under opposite support. Each
contains the links of at least one recorded gluing. The inclusion-minimal
subsets equal the sets of links of the nine certificates. This step
does not assume that locally supported sets extend to the plane.
Only the set actually used by a witness needs to force the angle sums.

I reconstructed the cells on flags consisting of face, side name and
endpoint. One involution follows a corner on the face, the other
identifies opposite ends across the glued side. Private names stay
in the same species and every match has equal length. Alternating
the two involutions traces circular links, consuming each flag once.
This also checks reversed Q traversal and repeated occurrences of
a face in one link. Each link has the angle sum of a star used by
the witness. The resulting oriented closed surface is flat even at
the vertices. Compactness gives completeness. The simply connected
complete flat cover of each component is the Euclidean plane and
its free orientation-preserving deck group consists of translations.
Discreteness and cocompactness require a rank-two lattice. The lifted
faces therefore give an admitted tiling.

## Defects, repairs and limits

No mathematical defect found or repair needed. The checker adds
independent verification. No particular realizable metric is inferred
from the finite survivors. Repeated lengths within a tile and pairs
with only partial-contact witnesses remain outside the theorem.
The unrestricted problem remains unresolved.
