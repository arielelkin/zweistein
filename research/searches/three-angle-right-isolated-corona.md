# Exact coronas at the isolated 01 metric

18 December 2026. The [independent review](../reviews/three-angle-right-isolated.md)
confirmed the eight-face repeat and the continuation argument for
persistent witnesses. See the [saved output](../certificates/three-angle-right-isolated-corona.txt).
This search is
at the isolated metric in the univariate replay for 01 with aliases
((1,7),(4,9)). It exhausts the corona assignments within the
persistent inventory, at exactly this angle and these normalized
lengths. It does not range over other metrics in the signature.

The [script](three-angle-right-isolated-corona.py) constructs both
counterclockwise pentagons over the ordered algebraic reals from
the one-dimensional closure kernel. At a central native side, it
enumerates all ordinary blocks and transverse right-right
interfaces that contain the side. The two ordinary bank types are
a single nonright side and a pair of sides meeting at an internal
straight-bank right-right fan. Companion lengths in this fan must
match, and its far corners cannot both be alpha. Two ordinary banks
must have equal lengths and their internal breakpoints cannot
coincide. A transverse interface has a single right-incident side
on either bank, aligned at the right endpoints. Each interface is
oriented with the central native side forward and the root tile
above the oriented ray. Endpoint orientation fixes an isometry,
including its handedness, for every other tile in that interface.
Bank pairs that fail the exact convex separating-axis test are
discarded.

A full assignment chooses such an interface at each native side,
identifies repeated copies of the same tile, and rejects any
positive-area overlap. All side lengths within a species are
distinct and native side zero has a different length in the two
species. Geometric equality of the placed pentagons can thus be
tested by equality of the native-indexed coordinate tuples.

At each root corner, the script tests complete coverage by adding
one of the angle units 0, 7, 8, 12, 14 contributed by each placed
tile, where the unit is π/14. These are exact vertex coincidence,
cosine and point-on-segment tests. The total must equal 28.
For a true tiling the neighbors incident to the two root sides at
the vertex include every sector. There are exactly three sectors
at a persistent full vertex and three sectors at a T-junction
including the through side. The excluded four-right vertex is
outside this inventory. Each root corner therefore has two
neighbors sharing positive-length contacts with the root there.

The first species has side choice counts 5, 3, 3, 8, 2 and
180 disjoint assignments, of which 50 cover all root corners.
The second has counts 3, 4, 8, 3, 2 and 102 disjoint assignments,
of which 9 cover all root corners. Counts are of distinct sets
of placed tiles for full assignments.

The next filter requires each neighbor tile to possess a
compatible translated, rotated or reflected corona from the same
two lists. Every added tile in an ordinary bank block reconstructs
that whole block when its own corona includes the corresponding
edge. A tile added from a transverse interface likewise reconstructs
the root at that interface. Thus each neighbor's corona contains the
root, and all pairwise overlaps between these coronas must have zero
area except for repeated copies of the same tile. The filter
repeats to a fixed point or the first empty species.

The counts shrink to (5,1), then to the fixed point (3,1).
A simultaneous second-ring search selects a corona for each of
the neighbors and tests their joint interior disjointness. Each
of the four remaining central corona types has exactly one such
second-ring patch. If each neighbor choice is unique in that patch,
it determines a transition between corona types in the actual
tiling. The script checks uniqueness directly before growing three
more contact steps. The lattice test uses displacements between equal corona types
with matching orientation and handedness as period candidates. A candidate
quotient is accepted only with exact area sum and a complete
bounding-box enumeration of all possible intertile lattice overlaps.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-isolated-corona.py

For the specific four-bank-equality support that exposed this
metric, the bounded-bank area condition is automatic. Its deformation
space is the one-dimensional space computed here, and positive
areas on the metric give a positive direction of the combined form.
More generally, on any support of dimension at most three the same
positive direction bounds the negative index by two. This explains
why the negative-index area criterion alone cannot reject such
supports.

## Conditional translational symmetry

The four stable corona types have unique successor assignments.
Starting at a tile of the second species with its indexed side zero
along the positive horizontal axis, the forced contact neighborhoods
have 7, 20 and 40 tiles through three steps. Two other copies of
the second species have the same direct orientation as the root.
They supply nonzero translations of the root tile.

In a persistent tiling containing the second species, choose one
such translation. The translated tiling has the same root pose
as the original at the destination, and the second species has
only one corona type. The original and translated tiling therefore
agree on that corona. When they agree on a tile's pose and corona
type, its unique successor assignments make them agree on the pose
and corona type of every tile sharing a positive-length side contact.
The side-contact graph of the whole tiling is connected: a bounded
generic path between tile interiors can avoid the finitely many
vertices in its neighborhood and cross only positive-length
interfaces. Thus the original and the translate agree everywhere.

This is conditional on existence of a persistent tiling containing
the second species. It is not a compactness argument from the
40-tile patch. The angle lies in the continuous chart, so the
[purification lemma](../lemmas/three-angle-pentagon-bounded-banks.md)
can be used to pass from a plane witness to a persistent one.

## Exact eight-tile periodic construction

The three-step forced patch yields nine displacement vectors, up
to sign, between tiles of the same species, crown type, orientation,
and handedness. The first noncollinear pair tested, ordered by
increasing absolute determinant, closes an eight-tile quotient.
For identification the period vectors round to
(0.643104132107791, 1.837886017828680) and
(3.182483750611713, −5.239435000593419). The motif has six
01022 pentagons and two 01202 pentagons. Its retained
[drawing geometry](../certificates/three-angle-right-isolated-motif.json)
is a decimal record of exact placements.

Given a candidate basis, the script works in its exact lattice
coordinates. It normalizes each tile by subtracting the floors of
the basis coordinates of its native vertex zero, closes under the
chosen local transitions, and rejects if the sum of areas exceeds
the absolute basis determinant. At closure the sum equals that
determinant. The exact coordinate bounds for each ordered pair of
motif polygons give finite integer ranges containing every lattice
image that could overlap. The convex separating-axis test verifies
that all tested images except the zero-shift copy of the same tile
have disjoint interiors. The lattice packing is locally finite and
therefore closed. The area sum means that the packing covers the
torus up to measure zero, and an uncovered point of a closed packing
would give a positive-area open hole. Thus it covers the plane.

The construction proves that the isolated rank-two metric has a
doubly periodic tiling and cannot be an aperiodic pair. Its rank-two
alias signature can also contain other lengths and angles. The word
“isolated” refers to the feasible angle of the particular active
support, and the denominator seven of the angles gives no claimed
rotational symmetry of the motif.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-isolated-corona.py --geometry research/certificates/three-angle-right-isolated-motif.json

A [separate exact verifier](../reviews/three-angle-right-isolated-motif.py)
uses the saved drawing to propose endpoint equations and pose
indices. It solves the equations over the algebraic reals, then
verifies the exact lattice overlap and area identities independently
of the corona search. The verifier checks 105 exact placement rows
and 66 possible lattice overlaps. The decimal approximation selects the candidate
equations and does not decide the area or overlap claims.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-isolated-motif.py
