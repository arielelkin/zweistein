# Sources and priority for the eight Results chapters

**Search date 18 December 2026. No claim of priority for any chapter.**
The proof links document the mathematics. A *possible contribution* names
the difference I found between a project result and its closest published
precedents. Wider literature checks could still uncover earlier proofs.
Page references to preprints use their own pagination. Independent
reviews here are internal checks by separate project agents.

## Which problem is open?

Croft, Falconer & Guy, [*Unsolved Problems in Geometry*](https://link.springer.com/book/10.1007/978-1-4612-0963-8)
(1991), C18, pp. 101–103, ask whether one or two unmarked convex polygons
can force aperiodicity. See the [earlier book-text audit](2026-10-11-convex-aperiodic-boundary.md)
and [Sugimoto, p. 1 and reference 2](https://arxiv.org/pdf/2404.00534).
The [project](../../research-problem.md) asks for two shapes, permits
reflections, partial contacts and omission of a shape, and forbids even
one nonzero translation in **every** admitted tiling. The two-shape
question remains unresolved within this search. Sugimoto's Fig. 17
uses two pentagon types and a heptagon under different reflection
conventions. His [September 2026 pairs](https://arxiv.org/abs/2609.09603)
are concave. None of the eight chapters resolves C18. I found no source
posing the particular numeric thresholds below as open conjectures.

## Minimum repeats

**Known lower bound.** Jendrol’ & Jucovič, *On the Toroidal Analogue
of Eberhard’s Theorem* (1972), pp. 385–398, treated 3-connected graphs.
For the original scope see [Izmestiev, Kusner, Rote, Springborn &
Sullivan, Theorem 7 and comment, p. 5](https://arxiv.org/pdf/1207.3605#page=5).
[Their Theorem 1, p. 2](https://arxiv.org/pdf/1207.3605#page=2) rules
out the two-tile case even with loops and multiple edges (definitions,
p. 4). The dual of a trivalent torus with just one pentagon and one
heptagon would be a forbidden triangulation with one degree-5 and one
degree-7 vertex and no others. Fig. 2(a) shows four vertices, two
of each degree. Such combinatorial data leave the shapes unspecified. [Lu & Demaine, Fig. 4,
p. 207](https://erikdemaine.org/papers/Sliceform_Symmetry/paper.pdf#page=5)
also show pentagons and heptagons together. Neither the mere pairing nor
the impossibility of a two-tile repeat is new.

**Possible contribution.** For a strictly obtuse convex pentagon and
heptagon, let k count distinct side lengths across both. The reviewed
proofs give a lattice tiling whenever any tiling exists, with equal
numbers of the two shapes and the following choices of cell size.

| k | Some cell has one of these sizes | Sharp maximum of the minimum |
|---|---|---|
| [At least five](../lemmas/unrestricted-obtuse.md) | 4, 6, 8 | 8 |
| [Four](../lemmas/obtuse-four.md) | 4, 6, 8, 12, 16 | 16 |
| [Three](../lemmas/obtuse-three-final.md) | 4, 6, 8, 12, 16 | 16 |

The first two rows supply examples with global minima 4, 6, 8 and
12, 16 respectively. The [three-length review](../reviews/obtuse_three_final_audit.md)
confirms all 1,239 shared-length patterns and the separate 16-tile
minimum. These are bounds across **all** metrics under the given
hypotheses and existence of a possibly different periodic tiling.
The list does not classify every tiling's symmetry or every possible
cell size. This rules out forcing aperiodicity throughout these cases. There
is also a sharp bound of eight on the number of distinct lengths in a
tileable strictly obtuse pair. One and two lengths fall outside the
cell-size result.

## One period implies two

**Earlier statement and narrower theorem.** Grünbaum & Shephard,
[*Tilings and Patterns*](https://archive.org/details/isbn_0716711931)
(1987), §3.7, Statement 3.7.1, assume an edge-to-edge tiling by finitely
many polygons. Their **Exercise 2 in §3.7** asks for the implication
for finite prototile sets in general. See [the recorded OCR excerpts](2026-10-11-convex-aperiodic-boundary.md#4-the-one-translation-implies-periodic-statement-in-tilings-and-patterns).
The exercise is distinct from Statement 3.7.2. The [later source audit](2026-12-18-one-period-priority.md)
checks the printed wording and identifies the related Conjecture 5 in
Brass, Moser & Pach, *Research Problems in Discrete Geometry*, §4.2, p. 172. [Smith, Myers, Kaplan &
Goodman-Strauss, pp. 4 and 9](https://arxiv.org/pdf/2303.10798#page=9)
state a broader equivalence informally, then specify the whole-edge
case and aligned polyforms. [Greenfeld & Kolountzakis, p. 3](https://arxiv.org/pdf/2305.14028#page=3)
also cite 3.7.1 broadly in a translational setting. These citations
alone do not supply a proof for arbitrary partial contacts.

**Independent proof of a special case of the exercise.** The
[repository proof](../lemmas/unrestricted-one-to-two-periods.md)
allows arbitrary contacts and orientations for finite families of
convex polygons. It handles sliding offsets by separating bounded
runs from complete lines. It also shows that tiling an exact strip by
whole tiles suffices for a doubly periodic plane alternative.
[Kaplan, pp. 131 and 138](https://archive.bridgesmathart.org/2024/bridges2024-131.pdf)
allows strips extending beyond a prescribed slab. The original tiling
need not gain a symmetry. No inference that Exercise 2 was still open,
or that its full generality is settled here, is justified.

## Nine independent lengths

**Known ingredients.** Additive area tests via rational-linear maps
are classical in rectangle dissections. See [Perrier, Theorem 1, p. 3](https://arxiv.org/pdf/2605.01944#page=3)
for such a proof of Dehn's theorem. [Reisinger & Weber, §4.5, p. 21](https://arxiv.org/pdf/1212.6535#page=21)
describe a complex rank-two area form for the fundamental domain of
an edge-to-edge periodic parallelogram tiling. That rank is different
from the rational dimension of a set of lengths.

A closer precedent for comparing periods after a length change is
[Smith, Myers, Kaplan & Goodman-Strauss, §3, pp. 21–22](https://arxiv.org/pdf/2303.10798#page=21).
They contract selected edges in an aligned hat tiling and compare the
areas and translation lattices of the resulting chevrons and comets.
Their argument uses the geometry of that particular nonconvex tile.

**Possible contribution.** [The period obstruction](../lemmas/periodic-area-pencil.md)
takes all rational-linear changes of native lengths that close both
polygons. On a torus, even sides subdivided at partial contacts acquire
compatible increments. The two tile areas, weighted by positive integer
counts, then sum to the determinant of two changed periods. Combining
the signatures below gives dimension at most four after at most four
closure constraints. Thus if neither polygon tiles alone, rational
rank at least nine excludes **any** period by the previous chapter.
That argument alone left existence open.

**Scope update after this audit.** Under the same hypothesis that neither
convex polygon tiles alone, the [eight-length bound](../lemmas/eight-length-rank.md)
now excludes every plane tiling at rational rank nine or higher, for
arbitrary side counts and contacts. It uses a [sign variation bound](../lemmas/block-sign-variation.md)
and earlier case arguments. The [independent review](../reviews/block-sign-and-eight-independent.md)
checks the mathematics. Priority for these later results has not been assessed.

## Signed area

**Rediscovered component.** The fixed-direction area form for one
convex n-gon has one positive and n−3 negative directions.
[Bavard & Ghys, §§1.2–1.3, pp. 209–210](https://perso.ens-lyon.fr/ghys/articles/polygonesplan.pdf#page=4)
give this signature explicitly. [Izmestiev, Theorem 3, pp. 2, 8–9](https://arxiv.org/pdf/1502.03186#page=8)
even uses the same deformation to equal turns and eigenvalue calculation,
with two extra null directions for translations. [Kenyon, §4.1, p. 13](https://arxiv.org/pdf/2106.03655#page=13)
attributes the signature to Thurston and uses it for tilings of a
finite convex region.

**Possible contribution.** [The plane argument](../lemmas/area-signature-obstruction.md)
requires closure and common scaling of length totals around cycles
of allowed straight contacts. This controls increments on arbitrarily
long seams. A large-scale limit gives a determinant with at most two
negative directions, compared with at least d−2 from the two polygons.
Hence d ≤ 4 if the pair tiles and neither tiles alone. The extra cycle
conditions matter. This does **not** exclude all plane tilings at
rational rank nine.

## Pentagon seams

**Earlier technique.** [Rao, §2, pp. 2–4, Lemma 2](https://arxiv.org/pdf/1708.00274#page=2)
counts full and partial vertices and removes a vertex type of vanishing
lower density in a tiling by **one** convex pentagon.
[Zhu & Wang, Theorem 1.1, p. 2](https://arxiv.org/pdf/2612.10328#page=2)
classify wallpaper groups for doubly periodic mixtures of the standard
equal-area Cairo and prismatic pentagons. Neither gives a two-pentagon
rank criterion.

**Possible contribution.** [The seam argument](../lemmas/pentagon-fault-budget.md)
charges mismatched endpoints against T-junctions and corner counts.
In a limiting tiling the surviving contacts have bounded blocks, so
the area argument can use all closing length changes. For two convex
pentagons neither of which tiles alone, rank at least nine now excludes
**existence**, including nonperiodic tilings. [Long staggered seams](../searches/fault-bank-words.md)
are finite packings illustrating why a local test would miss the issue.

## Golden stripes

**Adaptation of known arithmetic.** [Kari, Labbé & Mostert, Fig. 1,
Eq. (1.1) and Theorem B, pp. 3–5](https://arxiv.org/pdf/2606.24693#page=3)
give a cancellation method for striped Wang tiles. For Ammann's 16 tiles
their two density expressions are 1−y−xy and y−x. Keeping the second
and taking the negative sum gives exactly the project's y−x and
xy+x−1. The inverse golden ratio and these equations are already present.
[Matsubara, Koga & Dotera, Fig. 7, p. 4](https://arxiv.org/pdf/2501.10003#page=4)
also build a honeycomb from Fibonacci spacing. [Akiyama, Hamada & Ito,
Theorem 3, p. 7](https://arxiv.org/pdf/2607.14693#page=7) enforce
three-direction Sturmian lattices with matching rules.

**Project construction.** [Move the hexagons' edges](../searches/golden-stripe-hexagons.md)
by bounded integer flows so width plus height recovers stripe crossings.
This particular tiling has no translation. The two span values cannot
correspond to just two congruence classes within this template. The
calculation does not show that the shapes force the stripe rules.

## Multiplying rows

**Adaptation.** [Kari, Fig. 1 and Propositions 1–2, pp. 260–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=2)
already uses the multipliers 2 and 2/3, balanced floor differences and
carry labels for 14 Wang tiles. The [project realization](../searches/multiplier-junctions.md)
changes the interval and threshold and keeps just the test for digit
three. Intact four-way junctions encode it in a tiling by two pentagons
and two hexagons. Four shapes are necessary for the specified seven
configurations with fixed split offsets. One hexagon tiles periodically
alone. Kari's matching rules force behavior this geometry only displays.

## Cutting the Sphinx

**Classical substitution.** [Gardner, pp. 110 and 112](https://web.ma.utexas.edu/users/radin/gardner.pdf#page=2)
already showed the nonperiodic hierarchy and described periodic pairing
in 1977. [Lee & Moody, §5, Figs. 1–3, pp. 15–16](https://arxiv.org/pdf/math/0002019#page=15)
give the four-child inflation and twelve orientations. [Goodman-Strauss,
*Matching Rules for the Sphinx Tiling Substitution*](https://arxiv.org/abs/1608.07168)
(2003 notes revised for the 2016 preprint) proves on the basis of **color
matching** that his set enforces the substitution, as stated in the
[theorem on p. 1](https://arxiv.org/pdf/1608.07168).

**Project verification.** The [exact recognition check](../lemmas/sphinx-triangle-trapezoid-plane.md)
recovers the hierarchy in the displayed arrangement even after cutting
each Sphinx into an unmarked triangle and trapezoid. A period would
descend by successive halving. Each piece admits a periodic tiling alone.
This establishes neither a new substitution nor unmarked enforcement.

**Earlier work on periodic approximation.** [Band, Beckus, Pogorzelski
& Tenenbaum, Proposition 1.3, p. 8](https://arxiv.org/pdf/2408.09282#page=8)
iterate substitution on periodic configurations for the table tiling.
They credit Beckus’s thesis for these examples. Their [Theorem 2.14 and
Corollaries 2.16–2.17, pp. 12–14](https://arxiv.org/pdf/2408.09282#page=12)
give a convergence criterion for primitive lattice substitutions and
show that some two-dimensional systems cannot be approximated this way.
The method has precedent. Their table tiling example does not identify
a suitable Sphinx configuration.

**Sphinx obstruction.** The [project proof](../lemmas/sphinx-periodic-approximants.md)
matches all six vertex neighborhoods of a two-Sphinx repeat inside a
fourth-order substitution patch. Enlarging and subdividing this repeat
gives, for any fixed viewing radius, a periodic tiling whose every view
of that radius occurs by translation in the nonperiodic plane. The
repeat may change with the radius. The comparison can include any fixed
number of parent levels. Consequently any deterministic rule that uses
such views to recut the source into a finite family of polygon shapes
would work on a periodic tiling too. This excludes a whole family of
attempts to force aperiodicity. It leaves open choices requiring
unbounded information and does not contradict colored enforcement.

## Search boundary and reproducible query families

The audit used web search, the arXiv literature index, original preprints,
author-hosted papers and the earlier Internet Archive book-text audit.
The 1972 result was checked through the later geometric proof and its
explicit attribution. The [1972 publication record](https://api.crossref.org/works/10.1112/plms/s3-25.3.385)
was accessible but the original journal text was not.
Search terms below are literal representative queries. Hits were checked
against the hypotheses above, including the distinction between unmarked
geometry and additional rules. Abstracts and bibliographies served as
leads. No exhaustive coverage of journals, books, theses, unpublished
proofs, all languages or alternative terminology is implied.

* General and repeats — `tiling by unmarked convex polygons aperiodic two shapes edge-to-edge`, `two convex pentagons and heptagons periodic tiling distinct lengths dihedral`, `"strictly obtuse" convex tilings heptagonal pentagonal length classification`, `tilings torus exactly one pentagon one heptagon triangulations Izmestiev 5 7 theorem`.
* Periods — `from one translation to double periodicity of polygon tilings non-edge-to-edge`, `"weakly aperiodic" "strongly aperiodic" tiling Euclidean plane edge-to-edge 3.7.1`, `"tilings of a strip" polygonal strip admit periodic tiling plane finite prototiles`.
* Lengths and area — `Tiling convex polygons side lengths deformation rational rank signed area periodic torus determinant`, `"fixed angles" "area" "signature" Bavard Ghys polygons area quadratic form theorem`, `Ivan Izmestiev discrete laplacian matrix signature polygon support cotangles "Theorem" fan area kernel sides existence`, `tiling "area" "deformation" Jacobian tiling cohomology polygonal tiles ergodic theory area identity tiling plane finite local complexity`.
* Pentagons — `tilings pentagon "rationally independent" side lengths pentagons convex periodic dihedral tiling lengths rank non periodic`, `"distinct side lengths" "pentagon" convex tilings fault line monohedral two pentagons unrestricted`.
* Constructions — `aperiodic Wang tiles row multiplication 2/3 Sturmian stripes quadratic irrational densities nonperiodic convex tilings`, `Kari Wang 14 tiles "2/3" "3/2" balanced multiplication interval [1,3) 2 2/3 nonperiodic plane convex tiles`, `sphinx substitution tiling triangles trapezoids aperiodic matching rules`, `"sphinx" tiling trapezoid equilateral triangle substitution dissection nonperiodic`.

* Periodic approximations — `"periodically approximable" substitution tiling periodic approximation`, `"Sphinx" "periodic approximants" matching rules`.
