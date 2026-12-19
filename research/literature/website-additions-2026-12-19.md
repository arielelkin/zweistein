# Prior work on four plane tiling results

19 December 2026. The comparisons below concern unmarked convex polygons.
Copies may be moved, turned or reflected. Sides can meet in part, and a
tiling may leave some shapes unused. The search found earlier examples
and methods, but no equivalent statements of the four results in this
setting. This is a comparison with the sources checked, without a claim
of priority.

## Regular pentagons

[Deza, Fowler, Shtogrin and Vietze](https://doi.org/10.1021/ci000010j)
studied how pentagons and heptagons can be neighbors. Their
[Figures 2–5](https://micheldeza.altervista.org/withFowler/penta.pdf#page=2)
describe patterns with paired pentagons. [Figure 9(d)](https://micheldeza.altervista.org/withFowler/penta.pdf#page=5)
already shows strips of pentagons separated by double strips of heptagons.
Which actual shapes fit? With a regular pentagon and any convex heptagon
whose angles are all strictly obtuse, four sets of length and angle
conditions decide the question, even when several corners measure 144°.
Any match gives a repeating cell of four or eight tiles.

## Hexagon lengths

[Frettlöh, Glazyrin and Lángi, Theorem 1](https://arxiv.org/pdf/1911.12752#page=1)
showed that in a plane tiling by a finite collection of convex hexagon
shapes, only finitely many corners land inside another tile’s side.
[Zhu, Wang and Yan](https://arxiv.org/pdf/2508.01404#page=4) classify
tilers made from copies of one hexagon. For two given convex hexagons,
count the distinct side lengths on each separately. If either count is six,
or both are at least five, any tiling guarantees the existence of a tiling
that repeats in two independent directions. The original tiling can change.

## Finite tests

[Rao](https://arxiv.org/pdf/1708.00274#page=4) used angle counts and
[length constraints](https://arxiv.org/pdf/1708.00274#page=12) for copies
of one convex pentagon. For any fixed list of polygon side counts, a finite
list of alternatives suffices to decide tileability. Each alternative
checks only angle sums and integer linear equations in side lengths.
The proof gives no recipe for producing that list.

[Džuklevski, §3.2](https://arxiv.org/pdf/2612.06357#page=15) asks about
decidability when the number of shapes is fixed. For each fixed limit on
that number, a decision algorithm exists if vertex coordinates are given
as exact real algebraic numbers and shapes may go unused. The algorithm
can depend on the limit. [His definition on pages 1–2](https://arxiv.org/pdf/2612.06357#page=1)
counts the shapes that actually appear. Requiring every supplied shape to
appear would be a different question.

## Y pentagons

[Rao, §2](https://arxiv.org/pdf/1708.00274#page=2) distinguishes a meeting
of corners from a corner landing partway along another side. His search
uses copies of one pentagon. With the two Y pentagons, the obstruction
comes from following both ends of a single short side. Its neighbor would
need a 135° corner at each end, but every side joining two such corners is
too long. The proof allows partial contacts and rules out an entire family
of pairs with rational coordinates, including the example at t = 2.

## Evidence and scope of the comparison

### The four geometric tests and the older patterns

In [*Pentaheptite Modifications of the Graphite Sheet*, §§2–3 and 5,
pp. 1325–29](https://micheldeza.altervista.org/withFowler/penta.pdf#page=4)
(2000), three faces meet at each vertex. The authors study patterns
where each face of a given size has the same number of neighbors of
that size. The [first three constructions](../lemmas/mixed-regular-heptagons.md#periodic-constructions)
in the project pair each pentagon with one other pentagon. Each heptagon
has three heptagon neighbors. These counts give the paper’s (1,3) case.
In [construction D](../lemmas/regular-multiple.md#the-fourth-gluing),
pentagon sides 1 and 4 face pentagons, and heptagon sides 3–6 face
heptagons. This is the (2,4) strip case. The other (2,4) arrangement
with triples of pentagons would leave a gap at their common vertex
since three 108° angles total 324°. These comparisons concern adjacency
only. A drawing of the pattern gives no test for a prescribed heptagon.

The [classification](../lemmas/regular-multiple.md#exact-classification)
starts without those neighbor counts or any assumption of symmetry.
It proves necessity as well as sufficiency, allowing either traversal
and all starting corners. The [earlier search for a regular heptagon](regular-heptagon-pentagon-source-audit.md)
holds the other shape regular, so its example has different hypotheses.

### Why there are two independent translations

The first part of Frettlöh, Glazyrin and Lángi’s theorem assumes normality,
which follows here from uniform bounds on the inscribed and enclosing
radii. Equal area is unnecessary for that part. Zhu, Wang and Yan assume
congruent hexagons and at least three incident tiles at each vertex.
The [earlier comparison with symmetry catalogs](hexagon-distinct-lengths-prior-art.md)
also distinguishes a prescribed number of symmetry orbits from proving
that a periodic example must exist.

The [October result](../lemmas/hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md)
gives two periods directly when both counts are at least five. When one
count is six and the other is unrestricted it guarantees at least one.
The [December theorem](../lemmas/unrestricted-one-to-two-periods.md)
then gives the two-period conclusion, possibly with a different period or
a different selection of shapes. See the [earlier length analysis](hexagon-six-five-boundary-2026-10-15.md)
and [strip argument comparison](priority-structural-2026-12-19.md#one-period)
for the scope of each step. This leaves pairs with both counts at most
five and one at most four outside the combined criterion.

### What follows for decision problems

The [finite relation proof](../lemmas/finite-tileability-relations.md)
and its [independent review](../reviews/finite-tileability-relations.md)
give a finite disjunction for each fixed list of genuine side counts,
including for arbitrary real vertices. An angle test counts indexed
corners with nonnegative integer multiplicities to make a half or full
turn. Length equations are homogeneous. The resulting set is semialgebraic
in vertex coordinates. A finite description for **tileability** does
not supply such a description for **periodic tileability**.

Fix a maximum of t shapes. Any tileable input contains a minimal tileable
subfamily, whose side counts have a computable bound depending only on t.
Thus only finitely many lists need tables. A machine for this t can store
all those finite integer tables and check all eligible subfamilies. For
coordinates supplied by integer polynomials and rational isolating intervals,
lengths and unit directions are algebraic. Multiplying unit directions for
successive angles and recording crossings of a full turn tests the required
angle sums exactly. See the [fixed cardinality analysis](fixed-cardinality-2026-12-18.md)
for details. This establishes existence separately for each t. The proof
does not compute the tables from t or provide a program for any particular
t. The gap is recognizing when the local checks will pass at every depth.

[Džuklevski’s preprint, v1, pp. 14–15](https://arxiv.org/pdf/2612.06357#page=14)
leaves the coordinate encoding unspecified. Its definition on pp. 1–2
suggests all shapes must be used, while the
[warning on p. 5](https://arxiv.org/pdf/2612.06357#page=5) about shapes
that tile by themselves suggests optional use. Passing to subfamilies
requires the latter. Theorem 2 concerns unbounded family size.
[Yang and Zhang, Problem 2](https://arxiv.org/pdf/2506.12726#page=18)
specifically ask about translations alone. [Stade, Theorem 1](https://arxiv.org/pdf/2506.11628#page=2)
allows nonconvex polygons. Neither variant is decided by this argument.
The comparison uses the scope of those statements and does not depend on
the validity of their undecidability reductions.

### The geometric obstruction at both ends

[Rao, §§2 and 4](https://arxiv.org/pdf/1708.00274#page=12) tracks
positions along straight runs in a search with a single pentagon shape.
In the [two-shape proof at t = 2](../lemmas/pentagon-y-unrestricted-2026-10-15.md)
one must first show that the short side between B corners has a
[whole side opposite it](../lemmas/pentagon-y-one-breakpoint-bb-obstruction-2026-10-14.md).
The two endpoint requirements then demand a side of length √2 between
G corners, while the only such corner pair spans length 2.
The [family proof](../lemmas/y-pentagon-parameter-family-2026-10-15.md)
applies to rational t strictly between (5 + 3√2)/7 and 1 + √2.
The interval alone is insufficient to invoke that statement for irrational t.
See the [October source comparison](y-pentagon-family-boundary-2026-10-15.md).

## Search record

On 19 December 2026 I rechecked the linked primary passages, including
the indexed author copy of Deza et al., and followed the reference from
Džuklevski to Yang and Zhang. I used the web index and the arXiv literature
index in addition to the earlier records linked above. Representative
literal web searches included

* `"regular pentagons" "irregular heptagons" tiling convex planar pentaheptite 5 7`
* `"regular pentagon" "heptagon" tiling 126 degrees 144 degrees pentagonal packing`
* `"Pentaheptite modifications" Deza heptagons pdf`
* `"convex hexagons" "periodicity" two prototiles side lengths pair unmarked tiling`
* `"six distinct lengths" hexagon plane tiling pair "five"`
* `tiling convex prototiles fixed size decidability plane semialgebraic Džuklevski polygons 2026`
* `"fixed" "Domino problem" convex prototiles decidability Yang Zhang geometric tilings`
* `"tileability" "semialgebraic" polygons tiling plane convex angle equalities algebraic input`
* `"two convex pentagons" tiling plane impossible rational pairs angle obstruction partial sides`
* `"convex pentagon" "pentagons" prototiles "two" plane tiling edge contact irrational atan(2)`

The arXiv queries were

* `decidability convex prototiles fixed number tiles decidability semialgebraic polygons plane`
* `plane tilings convex pentagon pairs partial edges vertex stars obstruction irrational`
* `two convex hexagons distinct lengths periodic tilings prototiles`
* `regular pentagon heptagon pentaheptite tilings geometry plane`

Indexing of recent preprints can lag. The comparison does not exhaust
unpublished work, foreign-language sources, tiling catalogs or geometric
realizations of every known network.
