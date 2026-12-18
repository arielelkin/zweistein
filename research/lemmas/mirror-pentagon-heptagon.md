# A mirror pentagon and a heptagon with at least six side lengths

18 December 2026. **Finite reduction. [Independent project review](../reviews/mirror-pentagon-heptagon-independent-2026-12-18.md) passed.** The [enumeration](../searches/odd_area_coronas.py),
[certificate](../certificates/odd-area-coronas.json) and
[second check](../searches/verify_odd_area_tori.py) cover continuous angle
and side-length parameters. There are also
[six exact examples](../searches/odd_area_motifs.py) with
[drawing coordinates](../certificates/odd-area-motifs.json).

## Statement and construction target

Let A be a convex pentagon admitting reflection symmetry and B any convex
heptagon. Suppose all interior angles are strictly between 90° and 180°,
and at least six different numerical side lengths occur across the pair.
If the pair tiles the plane, **it has a doubly periodic tiling with a cell
of two direct A and two direct B copies** for suitable choices of reference
hands. Exactly six lengths occur in any such tileable pair. The six rows
below classify the possible words and give sufficient angle sums, conditional
only on having actual polygons with those words, angles and symmetry.

The [odd-area criterion](odd-area-forms.md) suggests generating a mirror tile
and an asymmetric partner with three independent closed side changes. Here
A contributes at most one independent real closure row since corresponding
sides reflected into each other get the same length change. B contributes
at most two. Six lengths suffice for a kernel of dimension at least three,
and trivalence will force count ratio one. The hoped-for mechanism was a
rational nonsquare for t², where t is the signed count of B divided by
the count of A. The construction below always realizes t² = 1 whenever
the shapes tile. This excludes the mechanism in this family.

The hypotheses cover all allowed contacts under the stated angle condition
and both hands of both species. There is no assumption of tile use, matching
rules or a particular extension of a local pattern.

## Reduction to two formal rings

A vertex inside another side would require at least two native corners
summing to 180°, impossible. Every side thus has a full mate and every
vertex has three corners. For a square of side R, count the tiles by a
fixed interior point. Replacing these tiles' corners by all corners
at vertices in the square changes each count by O(R). Only tiles in a
bounded-width boundary band can be affected, and they have a common
positive lower area and bounded diameter. Using the corner count and
the angle sum gives

    5 n_A + 7 n_B = 3 V + O(R)
    540 n_A + 900 n_B = 360 V + O(R).

Thus n_A = n_B + O(R). Their sum has order R², so each species occurs.
Some side joins different species by connectivity across side interiors.
A segment joining tile interiors can be perturbed away from vertices,
and only finitely many tiles meet its bounded neighborhood.

Number each polygon's vertices in cyclic order, choosing the sense
independently. Side j joins j to j+1. A pentagon mirror fixes a vertex
and swaps the two pairs of remaining vertices. Number the fixed vertex
0. The corner variables in degrees for A and B have index words

    01221          3456789.

The digits are *variables* and allow additional angle coincidences.
The **side** words instead label equal numerical lengths by the same
digit, distinct lengths by different digits. Number these on first
occurrence in A followed by B. The mirror forces A to have the form
abcba with repetitions allowed. There are ten independent positions
before equalities and at least one shared label, giving six to nine
labels in the domain. Among rotations and reversals of B take the
lexicographically least word after renumbering. This is safe because
both hands are admitted and B's angle variables have no preset values.
If more than one choice attains this minimum, choose any such indexing.

For each host shape take one occurrence and record one neighbor across
each side. A record gives its species, its native side j of the matching
length, and the sign of that side's native traversal relative to the
host's native traversal. Both signs are allowed. At the two ends of the
host side the neighboring tile presents its preceding and following
sides, in that order for sign +, swapped for sign −. Its two corner
variables are likewise read in forward or reverse order.

At a host vertex, the two neighbors meet each other on a full edge
leaving the vertex, since the star is trivalent. Thus the outgoing
length at the end of one record must equal the incoming length of the
next, cyclically. The host angle and the two neighboring angles sum
to 360°. Retain these triples as equations, together with the two
polygon angle sums. These conditions are necessary even if a formal
ring would self-overlap or cannot also appear on an adjacent host.
A ring of each species must occur with the **same** angle assignment.
A pair of rings selected this way need not touch each other.

## Finite reduction and the seventh row

The table gives the maximal affine spaces left by this test, after
eliminating inconsistent systems and systems fixing even one angle
outside the strict interval. Each triple lists three angle-variable
indices with multiplicity and prescribes sum 360°. Both polygon angle
sums remain in force. In every row A's side word is 01210.

| B side word | Required triples | Result |
| --- | --- | --- |
| 0113453 | 014, 136, 225, 789 | four-face torus |
| 0132415 | 014, 139, 256, 278 | four-face torus |
| 0134532 | 014, 123, 259, 678 | four-face torus |
| 0203445 | 033, 066, 124, 125, 778, 899 | unequal labels forced equal |
| 0203453 | 036, 124, 125, 789 | four-face torus |
| 0231405 | 039, 124, 178, 256 | four-face torus |
| 0304115 | 045, 139, 167, 228 | four-face torus |

For 0203445 the equations give angle-variable equalities 3=6, 4=5
and 7=9. Thus B's angle word is fixed by the index reflection j ↦ 3−j
modulo seven. This reflection fixes vertex 5. Reflect its two emanating
rays across their interior bisector. The neighboring vertex angles on
the two sides agree in pairs, so this same reflection exchanges the
directions of all corresponding sides, reversing boundary traversal.
Specifically for the directed unit vectors u_j and linear reflection S,
we have S u_j = −u_(2−j). This follows successively from the equal
exterior turns in reverse order. The side lengths also match in these
pairs except possibly sides 3 and 6. Applying −S to polygon closure
and subtracting gives

    (length_3 − length_6)(u_3 − u_6) = 0.

The directed units are distinct because all turns are positive through
one revolution. But sides 3 and 6 carry distinct labels 3 and 5, a
contradiction.

## Universal constructions on the six other rows

For each remaining row, the four strings in the certificate's
`partners` list correspond to faces 0,1 of type A and 2,3 of type B.
Read the tokens of each string in native side order starting at zero.
A token hk glues that side to side k of face h with reversed boundary
traversal. All faces have positive traversal in the chosen native sense.
For example the first A in row 0113453 has the list

    20 22 12 31 14

and hence its first two sides meet sides 0 and 2 of face 2 on the
quotient. The two neighbors need not lift to the same tile in the plane.

The [checker](../searches/verify_odd_area_tori.py) verifies a fixed-point-free
involution on the 24 sides, equality of all paired labels, and connectivity
on the four faces. A dart denotes a side and the corner at its start.
Crossing the side and advancing to the next side of its mate rotates to
the next corner at the same vertex. The checker verifies that every such
orbit is a three-cycle and that the set of angle triples on those orbits
is exactly the listed set. Thus each link is a single circle of total
angle 360°. This check needs no choice of numerical angle or length.

The quotient of the four polygon disks is therefore a connected compact
oriented flat surface without boundary or singularity. For clarity,
the Euclidean charts extend by rigid motions across the joined sides
and around the complete links. Developing them on the simply connected
universal cover gives a local isometry to the plane. It is a covering
since the metric is complete by compactness of the base and lifted
geodesic continuation. Equivalently a straight segment in the plane
lifts from any chosen starting lift, continuing to its endpoint by
completeness, and small disks lift by these radial segments. The plane
is simply connected, so development is one-to-one and onto. Every
nonidentity deck motion is an orientation-preserving fixed-point-free
Euclidean isometry, hence a translation. Discreteness and cocompactness
give a rank-two lattice. Lifted faces now tile the plane with the
required four orbits. This proves sufficiency and the theorem.

## Audit trail

The generation enumerates all canonical words with at least one common
label by appending an old or the next unused label, pruning when even
fresh labels at all remaining positions cannot reach six. Totals by
label count 6, 7, 8, 9 are 1,668, 418, 51, 3. Of these 2,140 words,
43 support formal rings of both species. There are 109,676 indexed
ring pairs. Merging equivalent sets of angle triples separately on
each host leaves 525 pairs. Taking the rational row spaces of the
augmented equations per word leaves 21 consistent distinct systems.
Ten survive the forced-angle test. If one consistent affine space
is contained in another for the same word, its solutions are already
covered by that larger space. This leaves the seven rows above. No
sufficiency is inferred from this filter.

The second check imports no producer. It enumerates set partitions
of ten positions into six through nine parts, expands A's mirror pairs,
and constructs chains with matching end data and accumulated angle
constraints. For each pair left after the same necessary angle test
it verifies entailment of a listed system by rational rank. It checks
the surface witnesses directly. The search for them used just two
direct copies of each species, matching a free side in a smallest
remaining label class, forcing the third link step after two known
steps, and stopping at the first witness. Completeness of this latter
search is unnecessary.

## Six drawable exact examples

In each torus row set the A angles to (120,105,105,105,105). Use the
B angles in the drawing file's `angles` field. Orient the first
edge of each tile along the positive real axis, turning left by the
supplement of the next angle. All headings are powers of the standard
primitive root exp(2πi/24). Prescribe lengths of labels 0,1,3 as
(1,11/10,13/10), except use (1,9/10,13/10) on row 0304115. Solve the
two unit-vector closure equations for the three remaining lengths.
The [motif replay](../searches/odd_area_motifs.py) checks unique
solvability, positivity, pairwise distinctness and the angle equations.
These positive closed polygons with strictly increasing headings
through one revolution are strictly convex.

Starting with face 0, the script places the four faces by successive
opposite seam alignment. It checks that every remaining seam differs
by an integer combination of two seam offsets whose determinant equals
the sum of the four areas. Each such offset is a deck translation by
continuation across that seam, and any deck translation is a sum of
these offsets by following a finite path across faces. The output
`basis` and `faces` coordinates are floating-point drawing data
only. The six examples are distinct even up to similarity since the
mirror fixes the identification of A's three lengths and their
canonical B side words differ.

In these examples the closure dimension is three. At identity power,
the odd-area calculation has nonsingular real part on every example
except 0203453. The four-face periodic witness has two direct heptagons
per two pentagons and no reflected heptagon, so the criterion forces
t² = 1 in those five cases. In the singular case the displayed ternary
test alone does not force that conclusion.

## Replay and limits

From the repository root, under the locked Python 3.12.16 and Sage 10.9
environment with assertions enabled, all three runs completed. No
random seed, optimization solver or resource cutoff was used. The
first and third scripts compare against retained evidence by default.
Passing `--write` to either regenerates its respective certificate.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/odd_area_coronas.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_odd_area_tori.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/odd_area_motifs.py

Exploratory reciprocal-ring pruning, searches for angle samples and
alternative reflected quotients are discarded reconnaissance. No
claim relies on them. The theorem leaves open five or fewer numerical
lengths, even when the closure rank happens to drop, as well as a mirror
on the heptagon only, angles outside the stated interval and different
side counts. It makes no claim that every tiling in a surviving family is
periodic. No priority claim or resolution of the general problem follows.
