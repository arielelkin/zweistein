# Bounded primary-source boundary for two unmarked convex polygons

Checked 2026-10-19. This is a novelty boundary, not a completeness claim.

Search queries: `aperiodic pair convex polygons unmarked two tiles open problem 2025 2026`; `aperiodic set two convex polygons 2024 2025 paper`; `two convex aperiodic tiles 2026`; `site:arxiv.org aperiodic two convex polygon tiling 2025 2026`; `site:arxiv.org two convex polygon aperiodic pair tiling plane 2025 2026`; `two convex prototiles aperiodic tiling reflection allowed 2026 research`; `site:arxiv.org aperiodic set two convex polygons`; `"heptagon" "144" "126" "pentagon" tiling`; `"regular pentagon" heptagon 126 144 tiling`.

* Teruhisa Sugimoto, [*Aperiodic sets of three types of convex polygons*, arXiv:2404.00534v5](https://arxiv.org/abs/2404.00534), describes four dissections of Tile(1,1) into five convex pieces of three classes. Its Section 1 explicitly treats front and back as different types and assumes reflected pieces cannot be used; Section 2 says reflected Tile(1,1) admits a periodic tiling and that the resulting three-piece systems admit periodic tilings with reflections. It therefore does not supply a pair under this repository's unrestricted isometry convention. The paper states the two-convex question as open within its convention; that statement is not a proof of present-day status.
* Teruhisa Sugimoto, [*Tile sets consisting of two types of concave polygons derived from periodic tilings corresponding to non-periodic tilings with hat and turtle tiles*, arXiv:2609.09603v1](https://arxiv.org/abs/2609.09603), studies concave two-type systems and discusses possible aperiodicity. Its abstract does not assert a two-convex construction or unrestricted impossibility theorem.
* David Smith, Joseph Samuel Myers, Craig S. Kaplan, and Chaim Goodman-Strauss, [*An aperiodic monotile*, arXiv:2303.10798](https://arxiv.org/abs/2303.10798), supplies the nonconvex hat and its hierarchy. Convex repartitions require a new shape-only forcing proof. Their [*A chiral aperiodic monotile*, arXiv:2305.17743](https://arxiv.org/abs/2305.17743), distinguishes the equilateral polygon Tile(1,1), which has a periodic tiling with reflections, from its curved-edge Spectre modification. A finite partition of the curved parent into polygons cannot preserve its curved boundary; a point-site dualization would be a different construction with independent class-count and forcing obligations.
* Ze Zhu, Erxiao Wang, and Min Yan, [*Hexagonal Tiling of the Plane*, arXiv:2508.01404v2](https://arxiv.org/abs/2508.01404), Main Theorem, proves that a congruent-hexagon plane tiling with at least three tiles at each vertex must use a Reinhardt H1/H2/H3 hexagon; the paper explicitly covers non-edge-to-edge contacts, and a convex hexagon meets its vertex hypothesis. We use this primary classification only for monohedral omission checks in the new 39-case hexagon grid. It does not classify two-species tilings.
* José Cáceres and Alberto Márquez, [*An aperiodic tiles machine*, Computational Geometry 23 (2002), 171–182](https://doi.org/10.1016/S0925-7721(01)00060-8), describes an algorithm producing aperiodic tiling examples via Voronoi diagrams. Only its abstract was inspected in this refresh; it establishes prior art for the general Voronoi approach, not a two-unmarked-convex-class result or a match to any exact site rule here.
* Teruhisa Sugimoto, [*Convex Polygons for Aperiodic Tiling*, arXiv:1602.06372](https://arxiv.org/abs/1602.06372), states in its abstract that a convex polygon generating an edge-to-edge monohedral tiling also generates a periodic tiling. This is a monohedral edge-to-edge statement and does not decide an unrestricted two-species pair. Only the abstract was inspected in this refresh.

No claim here excludes other literature or establishes novelty of any prospective result. Any final solution requires a fresh comprehensive primary-source audit against its exact construction or theorem.

The two exact-angle heptagon/pentagon queries yielded no directly matching primary paper in this bounded search. That observation supports no originality or nonexistence claim for the new palette.

## 19 December 2026 follow-up

Web query "aperiodic set two convex polygons unmarked aperiodic convex pair 2026 arxiv aperiodic prototiles minimum" returned the Sugimoto papers above. Reuse the primary source checks above and [the Ammann and Healey comparison](../lemmas/ammann-forcing-aperiodicity.md). The closest enforced convex example here uses three shapes. Can changing which Penrose contacts survive, or regrouping an enforced source across parent boundaries, give two genuine convex shapes with a translation-equivariant decoder for every tiling? Conversely, can a two-species constraint force a finite periodic quotient from the infinite data in [the semidecision proof](../lemmas/impossibility-semidecision.md)? The monohedral hexagon classification does not give this step. No priority claim.

For the row mechanism compare [the earlier density and carry
audit](../searches/row-multiplier-density-gate-luna-2026-11-21.md),
which gives the arithmetic behind multiplier rows, and the project's
[triangular arrays](../lemmas/heading-array-summary.md), requiring
three selected slots. The issue here is whether just two separated
slots in a pentagon, with one and two edges on the two banks of the
resulting strip, can transmit an aperiodic sequence by shape alone.

The closest unrestricted in-project result for a pair of hexagons is
[the six-distinct theorem](../lemmas/hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md).
The [earlier pentagon table](../lemmas/pentagon-five-distinct-overlaps.md)
addresses short additive identities and finite reduction. The new
question is a periodic alternative for a whole-edge witness for every
side count with lengths distinct inside each shape, including
complementary pentagon name cycles. The cited monohedral results do
not address existence of an alternative involving both species.

For partial contacts the [rank-nine result](../lemmas/pentagon-fault-budget.md)
places a strong restriction on two pentagons and the new
[distinct-length argument](../lemmas/distinct-whole.md) needs a
whole-edge witness. Can one count selected corners or sides along
both banks and retain enough of the row and vertex restrictions?
For repeated lengths can one use joint star balance and small torus
certificates to get past the [numerical census](../lemmas/pentagon-rail-palette.md)?
The [finite signature](../lemmas/finite-angular-signatures.md)
and [semidecision](../lemmas/impossibility-semidecision.md) results
alone do not classify a single family.

For a separate construction question see [the dissection
bounds](../lemmas/convex-substitution-dissection-euler.md) and
[the angle field](../lemmas/substitution-angle-field.md).
Can using nonconvex inflated supports with a jagged boundary made
from whole children yield a genuine two-convex generator?
A second source is the [row multiplier](../lemmas/row-carry-size.md).
Can one use variable tile counts and an arithmetic phase at
nonaligned row contacts, outside the aligned block bounds?
In each case construction still requires excluding every other tiling.

[Fixed roles for pentagon sectors](../searches/fan-wang.md) already
give a periodic escape in the three regular maps. See the comparison
there with Džuklevski's encoding. Can inequivalent hub corners in
one species encode more symbols? On the obstruction side the new
[aligned seam argument](../lemmas/bank-marks.md) still misses a
triangle of adjacent side labels. The [three-shared cutoff](../lemmas/pentagon-three-shared-cutoff.md)
bounds the lists but gives no periodicity theorem. The odd path and
mixed parity cases of that note need different sign arguments.
For whole pentagons the [six-length argument](../lemmas/pentagons-six-lengths.md)
does not decide small length sets with one indexed corner per
species meeting every possible triple.

For a changed source, compare Džuklevski as discussed in
[fixed roles](../searches/fan-wang.md) and Healey's recomposition
as discussed in [the Ammann verification](../lemmas/ammann-forcing-aperiodicity.md).
Even with several choices of roles, the [fan tests](../lemmas/fan-variable.md)
require one regular coarse incidence map. Can the two species instead
produce pentagonal sectors at the corners of a Penrose rhombus map,
with its varying vertex degrees, and can their edge profiles encode
the arrow rules? The earlier vertex expansion used one tile per
rhombus, with no central hub. A new search should test the angle and
side equations before geometric reconstruction.

[Marked corners](../lemmas/pentagon-marks.md) and [monochrome
rows](../lemmas/rail-low-monochrome.md) still leave a pair with
lengths 00123 and 01134 and a whole-edge witness. The monohedral
family filter and the linear star balances in the [six-length
proof](../lemmas/pentagons-six-lengths.md) do not force a cell in
this case. Can an exact closure restriction or an incidence test at
a high vertex dispose of the extra angular supports?

[Penrose vertex-site duals](../searches/penrose-vertex-dual-gate-sol-2026-10-19.md)
use metric Voronoi polygons. [Vertex expansion](../searches/penrose-vertex-expand.md)
keeps one tile per rhombus. Change both conditions. Choose one diagonal
in each Penrose rhombus, consider the abstract trivalent dual of that
triangulation, and allow arbitrary new angles and lengths consistent
with the incidence orders. Can all complete source vertices attain
degrees five and seven, then support congruent pentagons and heptagons
whose geometry forces the Penrose order? The
[obtuse binary pilot](../lemmas/obtuse-binary-axis.md) concerns fixed
length words and does not decide this incidence condition.

[Four consecutive private sides](../lemmas/pentagon-rail-palette.md)
give a periodic escape by [prescribed neighbors](../lemmas/three-forced-neighbors.md).
With just three consecutive sides AB, BC, CD on ABCDE meeting only
the same indexed sides, the corners in the private path are still
doubled at each vertex. One unsolved problem is when AB and BC can
each admit half-turns, hence A+B and B+C are both below π. Does
the A to B to A excursion at a half-turn force a translation even
if the intermediate number of B corners can vary? The main case
of interest has EA and DE equal.

For arbitrary three private side slots compare [the heading
result](../lemmas/private-triple-heading-period.md) and its
[connectivity generalization](../lemmas/heading-contact-connectivity.md).
The [reassembly proof](../lemmas/heading-array-realization.md)
assumes an array, so it leaves the case of one active species with
exceptional headings. Can arbitrary three nonparallel slots be
settled via three-colored triangle stars, using only the vertex
lists realized in a witness? In a nonright triangle every matched
vertex has degree at least six. A right triangle needs its own
test. For three consecutive slots of a pentagon see the
[outer reflections](../lemmas/three-private-outer.md) and
[variable wedge proof](../lemmas/private-wedges.md).

[Nonparallel selected contacts](../lemmas/heading-contact-connectivity.md)
give connectedness when no two of the three slots are parallel.
The independent [triangle list calculation](../lemmas/triangle-right.md)
does not address the parallel pair. Can the two paths formed by
parallel sides be arranged in a recurrent strip, or can the third
matched side force a fixed choice of hand? For a polygon with a
parallel pair and no adjacent supplementary angles the species
has at least six sides. In the two-active-species problem,
[coincident midpoint and cap tests](../lemmas/heading-array-summary.md)
do not treat equilateral formal directions. Are there effective
geometric constraints on the 0/1 words around vertices of a colored
triangular lattice when both polygons can use every index?

[Transported corner parities](../lemmas/pentagon-corner-parity.md)
yield sign tests for complementary cycles 01234 / 02413 under a
weight-two discrepancy. [The other four-shared case](../lemmas/pentagon-bank-one.md)
uses an ordinary simultaneous test, unavailable after identifying
5 with 3. Can the transported signs still force periodic cells?
Can one instead charge every *matched* triangle by a common corner
of its majority species as in [the whole-edge proof](../lemmas/pentagon-complementary-whole.md)
and then pay for unmatched vertices using the number of T junctions?

For four selected edges where just one private length repeats, the
[palette argument](../lemmas/pentagon-rail-palette.md) loses its
closed walks on a path. Does the planar four-regular graph of
selected neighbors still force an obstruction through the possible
faces of degree three and the number of uncontrolled edges on a
boundary? Repeated private lengths need not respect indices.

Rechecked [Sugimoto, Theorem 1 and §3](https://arxiv.org/pdf/1602.06372)
for the whole-edge singleton alternative and [Zhu, Wang and Yan,
Main Theorem](https://arxiv.org/pdf/2508.01404) for hexagons meeting
at least three tiles at every vertex, on 19 December. Neither supplies
a corresponding result for a pair of shapes.

For a new rotating source compare the [pinwheel references](pinwheel-convex-cluster-boundary.md),
[convex fusion sweep](../searches/pinwheel-sweep.md) and
[partial triangulation](../lemmas/flip-dual.md). Can the *abstract
dual* of a rotating triangle subdivision, allowing subdivisions
at T contacts and diagonal flips, be realized by two arbitrary
convex polygons? Geometric fusions of original triangles and
Voronoi cells do not settle this incidence question.

The [five pooled length proof](../lemmas/pentagons-five-more.md)
and [pair inequality](../lemmas/five-1134.md) leave a smaller
alphabet on one pentagon. Can side and diagonal angle ordering or
consistency of neighboring pairs around a tile eliminate the spurious
solutions of the linear vertex system in this case?

For the second row question the [phase estimates](../lemmas/phase-multiplier.md)
restrict numerical ratios but leave the case of coding by order with
constant counts. Can the two species encode a nonperiodic rule on
balanced blocks of two symbols with the same multiplicities, or does
the local order force a repeating witness? The earlier density and
carry work above did not require a fixed block content.

For the same cell problem compare the [marked corner search](../lemmas/pentagon-marks.md)
and [neighbor count](../lemmas/pentagons-five-more.md). Even after
conditioning on a neighbor there is a specific surviving support on
00112 and 00314. Does the sparse list give a torus beyond the initial
search bounds, or an obstruction through the correlation of the
neighboring links? Comparable data occur with 00012 and 03044.

[Nonzero discrepancy](../lemmas/parity-five-one.md) still leaves
G = 0. [Higher modular tests](../lemmas/pentagon-modular-gains.md)
transfer to bounded signatures for some further cases but do not by
themselves establish a periodic alternative. In the complementary
five-label case, can an angular potential that varies by occurrence
or a discharging inequality for matched triples work when G vanishes?
In a limiting count with only permutation blocks, vertices at
mismatched rays need to be paid for by native T fans. At least one
full triple per tile on average still holds.

[Rotating dual](../lemmas/rotating-dual.md) gives a particular
nonuniform 197 + 175 triangulation. Compare the finite mixed
[seven-sided quotient test](../lemmas/quotient-rewire.md) and
the [Penrose incidence test](../lemmas/flip-dual.md). Are there
two cyclic angle and length words realizing its incidence data?
Can local diagonal choices be made consistently at all depths?
The rotating source does not enforce its own order on unmarked tiles.

For arbitrary larger partners, [upward rounding](../lemmas/uniform-partner-bound.md)
gives an effective bound without an evaluated constant, while [pentagon-only
stars](../lemmas/contact-structure-high-partner-ppp-density.md) use the
all-obtuse hypothesis. How small a numerical bound for a partner of a
pentagon can one prove without any extra angular hypothesis? A useful
mechanism would exploit the forced mixture of different stars involving
a larger polygon and optimize the exterior angle charges jointly.

### Forced assemblies and two minimum repeats, 19 December 2026

Web and arXiv search families included "two pentagons convex unmarked
minimum periodic tiling repeat cell pairs square dissection pentagons
whole side 24", "convex pentagon tilings pair of pentagons periodic
fundamental domain pentagons square dissection two types minimum period",
"square dissection into twelve convex pentagons two shapes edge to edge",
"two convex pentagons prototiles periodic tilings shortest period",
"pentagonal tilings two inequivalent tiles forcing a square tiling
isohedral non edge to edge" and "dissection of a square 12 convex
pentagons two types aperiodic tiling". Reuse [the minimum repeat
comparison](priority-structural-2026-12-19.md) and Sugimoto's primary
sources above. [Eppstein's dissection gallery](https://ics.uci.edu/~eppstein/junkyard/distile/)
concerns rearrangement of pieces at prescribed densities. Sugimoto's
three-type construction enforces a different parent under a restriction
on reflection. The in-project sharp examples in the comparison above
use pentagons and heptagons. No result in these checked sources gives
the [specific forcing and the two sharp minima](../lemmas/quarter-notch.md)
for this pair of pentagons. No universal priority claim.

The next construction question is whether two genuine convex species
can force a recognizable nonconvex parent, or a family of parents,
whose **every** allowed tiling decodes a known aperiodic system. Here the
reflected pentagons and a third piece enforce a concave outline, but
four of those outlines make a square. Compare the earlier restrictions
on regrouping Hat and Tile(1,1) and the [three-species enforcement
proof](../lemmas/ammann-forcing-aperiodicity.md). The geometry must
prevent singleton escapes, unintended assemblies and partial contacts
that evade the decoding.

[Transfers by corner parity](../lemmas/pentagon-corner-parity.md)
and [modular gains](../lemmas/pentagon-modular-gains.md) do not require
realizable metrics for prescribed stars. [Matched triples](../lemmas/zero-g.md)
and [two-join reduction](../lemmas/zero-g-two.md) now give lower
bounds on the number of positive indexed supplements L and matched
triples even in the zero-discrepancy case. Can an angular and metric
argument eliminate the possible supports, e.g. via the small remaining
angle dimension? Each outside pair of an L join identifies two values
of the common label potential in the parity kernel, and if all are
connected that kernel vanishes. The two polygon sums and the even
or odd star sums themselves are inhomogeneous.

[Global hexagon census](../lemmas/two-hexagon-global-census.md) treats
special angular strata and the [later symbolic patch
query](../searches/two-hexagon-ternary-filtered-global-query.md)
was inconclusive. The [six-distinct
argument](../lemmas/hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md)
and [three selected indices](../lemmas/three-selected.md) are viable
without that query. The [pentagon link
method](../lemmas/pentagons-six-lengths.md) has not yet been applied
in these notes to classify hexagon length words using five or more
pooled lengths, conditioning on a single side neighbor and testing
small flat quotients. Can this resolve those words without any
restriction on angle coincidences? Zhu, Wang and Yan above cover
omission of one type. Tori need only the angular and length
equalities, even when the words themselves are unrealizable.

For the [Ammann reconstruction](../lemmas/ammann-two-class-reconstruction.md)
the exact specialization of the two pentagons within the given
coordinate family has a periodic omission escape. Can the incidence
pattern itself be filled by two shapes with freely changed metric,
even if each pentagon can reverse separately at the edge formerly
called c and hexagons can use any registration? This relaxes the
coordinate specialization, keeps the two pentagons as separate faces,
and needs no dissection of a fixed source face. Compare the earlier
[Ammann forcing proof](../lemmas/ammann-forcing-aperiodicity.md)
and [H/D obstruction](../lemmas/ammann-hd-incidence-preserving-convexification-obstruction.md).

### Equilateral hexagon angle order, 20 December 2026

Searched for convex equilateral hexagon opposite angles inequalities
exterior angles central symmetry ordered opposite turns, also for
“equilateral hexagon” “opposite angles” tiling and “equilateral
hexagons” convex “opposite” internal angles inequalities. The closest
tiling comparison checked was Klaassen,
[Old Problem Revisited. Which Equilateral Convex Polygons Tile
the Plane?](https://www.heldermann-verlag.de/jgg/jgg29/j29h2klaa.pdf),
the proposition and classification table. Its hexagon criterion
concerns three separate corners summing to a full turn with two
adjacent, for a single equilateral polygon. The new test being
investigated concerns ordering and differences of exterior turns of
opposite parity on a single polygon, for use in a two-species
argument. No claim that this elementary geometry is new. This
targeted search does not exhaust polygon inequalities.

### Five-piece Hat dissection, 20 December 2026

Searched for hat monotile pentagons hexagons five convex pieces
dissection, “convex pentagon” “convex hexagon” aperiodic tiling
“hat” dissection, and “Tile(2,√3)” hat monotile pentagons hexagons.
Checked Smith, Myers, Kaplan and Goodman-Strauss,
[*An aperiodic monotile*](https://arxiv.org/pdf/2303.10798), especially
the construction and Theorem 6.1 on changing the edge ratio. Their
result supplies the nonconvex parent, existence and aperiodicity of
that parent. The [authors' companion page](https://cs.uwaterloo.ca/~csk/hat/)
also describes the metatiles and viewer used for the patch construction.
Jowers and Moat, [*What Lies Beneath a Family of Aperiodic
Monotilings*](https://www.archive.bridgesmathart.org/2025/bridges2025-169.pdf),
Bridges 2025, make new polygons by connecting selected vertices.
Their discussion of the Hat and variable lengths has several polygon
types. Our [five-piece example](../lemmas/switch-hat.md) instead
partitions each individual parent with two species. The proof uses
a perfect matching in the translation quotient to transfer a hypothetical
period of the dissected tiling back to the parents. The separate
hexagon repeat is a classical monohedral family. No priority claim
beyond this limited comparison, and no implication that these
unmarked pieces always group into parents.

### A regular pentagon and an equilateral partner, 20 December

Searched for “regular pentagon” “equilateral pentagon” tiling together,
and convex “equilateral pentagons” angle distribution mixed regular
pentagons Hirschhorn. The [1985 classification](https://www.sciencedirect.com/science/article/pii/0097316585900780)
and [2004 article](https://www.sciencedirect.com/science/article/pii/S0097316503001857)
came up for the single-shape problem. The publisher did not supply the
full texts through this search. The Klaassen paper checked above
includes the monohedral criterion, conditional on its cited
classification. Internally the [rational-angle obstruction](../lemmas/new-angle-equilateral-rational-obstruction.md)
handles rational turns including arbitrary relative scale. Can
frequency balancing and the unit-vector closure relations restrict
the partner when its angles are arbitrary? Unlike the
[heptagon argument](../lemmas/unit-census.md), an equilateral
pentagon can have a very small angle and high-valence vertices.

### Mixed half-vertices and disjoint lengths, 20 December

Searched for two prototiles, disjoint lengths, non-edge-to-edge
pentagonal tilings, half-vertices and T junctions. Sugimoto and Ogawa
[Fig. 3 and discussion](https://forma.katachi-jp.com/pdf/2001/20010001.pdf)
distinguish the two contact conventions in the monohedral problem.
[Classification of Common Neighbor Numbers for Convex Monohedral
Plane Tilings](https://borowiecki.dev/pdf/2612.19855) also follows
unequal sides from a common end at half-vertices in particular
one-species configurations. The project's [mismatch lemma](../lemmas/mismatch-density.md)
already forces unequal starts at positive density in the absence
of a whole-edge witness. With disjoint length sets, can a
two-species count at the other ends force a **three-term** length
relation even with no bound on offsets or on runs along a line?
Limit of the comparison is as above, with no priority claim.

For separated size scales the [deformation theorem](../lemmas/bank-length-deformation.md)
would give a singleton if every finite straight block balanced the
two species separately. The [convex fusion lemma](../lemmas/convex-cluster-fusion.md)
assumes a suitable partition into congruent patches. Can directed
contacts force convex patches of the smaller species without any
prescribed clustering, and bound the short sides in a straight block?
See the comparison above for half-vertices. No assumption of equal
scales, of marks or of an imposed row structure.

### Interleaved length ranges, 20 December, afternoon

The [one-short-side argument](../lemmas/one-short-side.md) needs
strict separation of the two length ranges. The [mixed-half
argument](../lemmas/mixed-half.md) allows arbitrary disjoint ranges
but exactly two native corners at each T. Under just disjointness
and a mixed fan at every T, can one prove a short block bound and
an equality a+b=c with different species contributing a and b?
The half-vertex sources above address neither arbitrary fan lengths
on two species nor fusion into components for both species at once.

### Candidate with four pentagons and one heptagon, 20 December

Rechecked [Smith et al. §6, Theorem 6.1](https://arxiv.org/pdf/2303.10798#page=47)
for the proposed positive ratio 41√3/100 ≠ 1. Compare Sugimoto's
three-type, no-reflections dissection of the equal-length shape
cited above and [the other five-piece cut](../lemmas/switch-hat.md)
with a monohedral hexagon escape. Initial search for “two convex”
aperiodic pairs, pentagon and heptagon and dissection of the Hat.
The exact audit question is whether every unmarked tiling by the
new pieces is forced to regroup, and whether such a pair has
already appeared under equivalent terminology. Further primary
checks and hostile review in progress.

## 20 December follow-up · Hat cut with four congruent pentagons

**Prior construction identified.** [Andrew Bayly, October 2026](https://doi.org/10.5281/zenodo.23845916),
§2, describes this same dissection. His Theorem 1 treats the single
triple (299,240,208) subject to his Proposition 4. §§6–7 discuss a
parameter region and a hand proof. His [repository](https://github.com/andrewbayly/aperiodic_convex_polygons)
now reports a hand proof. Its scope is unverified. The remaining
research question here concerns a uniform parameter theorem. For
0 < x < 1 and 0 < c < 1/2 put b=(1/2+x+c)/√3. When b≠1, which of
the corresponding cuts (1,b,x) force the dissection in every tiling?
In particular, can we treat arbitrary side coincidences and exceptional
angle sums? See the [extended audit](zweistein-2026-12-20.md).
