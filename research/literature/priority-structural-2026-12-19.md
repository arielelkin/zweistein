# Which structural results belong on the site?

19 December 2026. This extends the [chapter audit](results-priority-2026-12-18.md),
[period audit](2026-12-18-one-period-priority.md) and [rank comparison](website-2026-12-19.md).
The [project](../../research-problem.md) permits all isometries, partial contacts
and omission of shapes. The decisions below concern the evidence located in
these searches. No conclusion of first publication or present open status follows.

## Minimum repeats

**Keep the sharp metric bounds and the specific two-length minimum.**
For a strictly obtuse convex pentagon and heptagon, some lattice tiling exists
whenever the pair tiles, with a sharp upper bound on the minimum cell size
of [eight for five or more distinct lengths](../lemmas/unrestricted-obtuse.md)
and sixteen for [four](../lemmas/obtuse-four.md) or
[three](../lemmas/obtuse-three-final.md). Count lengths across both shapes.
The exclusion of a two-face cell is old. Its dual contradicts
[Izmestiev et al., Theorem 1](https://arxiv.org/pdf/1207.3605#page=2),
who credit Jendrol’ and Jucovič. Their Fig. 2(a) already illustrates
the next combinatorial possibility.

**The two sixteen-face examples with two lengths have known combinatorics.** Deza, Fowler,
Shtogrin and Vietze, [*Pentaheptite Modifications of the Graphite Sheet*,
§§2–3, pp. 1325–27](https://micheldeza.altervista.org/withFowler/penta.pdf#page=2)
(2000), classify trivalent plane patterns in which each pentagon has
one pentagon neighbor and each heptagon has three heptagon neighbors.
Their Figs. 2–5 reduce the possibilities to sequences of two strip types.
Both sixteen-face examples fall in this class. To check, take the
[side pairings](../certificates/obtuse-binary-axis.jsonl) with prefixes
`LTIpNwc5` and `LDM4BkM9` after the dot, as in the
[decoder](../searches/obtuse_binary_closure.py). In the 96 decoded bytes,
each five-byte group in the first 40 has one entry below 40. Each seven-byte
group in the last 56 has three entries at least 40. These count neighbors in
the plane, even when different lifts project to the same face.

The classification does not require that all faces of each size be congruent
with given lengths and angles. A symmetry of the pattern can fail to preserve
those data. For [row 45](../lemmas/obtuse-binary-closure.md), the specific
pair with words 00001 and 0001011 forces a unique tiling up to isometry
whose primitive translation cell contains sixteen tiles. The
[review](../reviews/obtuse-binary-closure.md) establishes existence of a
sixteen-tile cell for row 7 as well. Only row 45 has the minimality conclusion
here. This gives no general upper bound for two lengths. I found no counterpart
to the metric forcing or the sharp class bounds in the inspected sources.

The related cases deserve the same distinction. [Deza et al., §5,
Figs. 9–10](https://micheldeza.altervista.org/withFowler/penta.pdf#page=5)
also describe isolated pentagon triples among heptagons and patterns
with two same-size neighbors per face among pentagons and octagons.
The [six-face binary example](../lemmas/obtuse-binary-six.md) has the
former structure. Its metric hypotheses force the triples, so a cell
contains a multiple of three pentagons and equally many heptagons.
The [equal-side pentagon–heptagon theorem](../lemmas/unit-census.md)
gives a periodic alternative without a stated size bound. The
[pentagon–octagon bound](../lemmas/obtuse-octagon.md) gives at most
twelve tiles for at least five lengths. Both assume strict obtuseness.
Neither prescribes the number of like neighbors. The earlier combinatorial
cases do not imply those metric statements.

## Rank and rational perimeters

**Keep the joint bound. Credit the local sign argument.** Beyond
[Musin's account of Aleksandrov's lemma](https://arxiv.org/pdf/0805.0629#page=4),
Connelly, Gortler and Theran, [*Rigidity for sticky discs*, §2,
Lemmas 2.7–2.8](https://pi.math.cornell.edu/~connelly/pdf/10.1098_rspa.2018.0773.pdf#page=7)
(2019), combine Cauchy's upper bound on total sign changes in a finite
plane graph with a four-change lower bound at a vertex. The local argument
applies directly. Take the successive unit side directions as rays from
one vertex and use the nonzero assignments as weights. Vector closure
and zero sum are exactly the local equations (2.2) and (2.3). A finite
framework has a common weight on an edge. A long partial contact here
may equate only the two sums on opposite sides of a straight segment.

The [block count](../lemmas/block-sign-variation.md) treats this difference,
including unbounded contacts and boundary error. The
[joint argument](../lemmas/zero-perimeter-perturbation.md) bounds the
dimension of simultaneous closing, zero-perimeter changes by two if
neither polygon tiles alone and together they tile. Starting with rational
length rank q, four scalar closure equations and two perimeter equations
then give q ≤ 8. Proportional perimeters over the rationals leave only one
perimeter equation, giving q ≤ 7 as a corollary.

Two related bounds have different objects. [Lam, Theorem 3.4](https://arxiv.org/pdf/1909.07258)
gives dimension two for discrete holomorphic quadratic differentials
on a torus with a Delaunay cross ratio system. No such triangulated
torus is assumed here. [Perryman and Sadun, §1](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/how-big-is-a-tilings-return-module/C78C706C10063D14989555B317331B3F)
bound the rank of the group generated by translations between occurrences
of large patches. Those vectors need not encode the scalar side lengths.
I found no corresponding joint rank bound for arbitrary contacts in these works.

## Signed area and pentagon seams

**Retire the two narrower headlines.** The joint argument above gives
dimension at most four for all closing rational-linear changes. Imposing
[extra cycle conditions](../lemmas/area-signature-obstruction.md) takes
a subspace. The single-polygon area signature is classical, including
its use in [Kenyon, §4.1 and Theorem 5](https://arxiv.org/pdf/2106.03655#page=13)
for a finite convex region. The plane determinant argument remains a
separate proof technique. Its edge-to-edge variant permits assignments
per actual side-pairing class even when different classes happen to have
equal numerical lengths. The rank comparison alone does not give that variant.

The [pentagon exclusion](../lemmas/pentagon-fault-budget.md) follows from
the general rank bound. [Rao, §2, Lemma 2](https://arxiv.org/pdf/1708.00274#page=4)
already uses full and partial vertices and eliminates vanishing lower
density types for a single pentagon. The project's endpoint count is
a separate approach. Keep the [long staggered seams](../searches/fault-bank-words.md)
as finite packings illustrating why a local contact check can mislead.

## One period

**Keep the proof of the convex case of an old question.** The
[book audit](2026-12-18-one-period-priority.md#primary-book-evidence)
distinguishes Grünbaum and Shephard's edge-to-edge Statement 3.7.1 from
[Exercise 2, p. 151](https://books.google.com/books?id=0x0vDAAAQBAJ&pg=PA151).
[Smith et al., p. 4](https://arxiv.org/pdf/2303.10798#page=4) already
state the equivalence for “normal” tiles. Their [Lemma A.3,
pp. 54–55](https://arxiv.org/pdf/2303.10798#page=54) repeats strip
sections under alignment hypotheses. [Hellouin de Menibus, Lutfalla
and Vanier, Lemma 23](https://arxiv.org/pdf/2409.11739#page=13)
use Kenyon's shear-line alternative in a translation setting. Independent
half-planes need not supply a finite strip. The distinct step located
in the [project proof, §2](../lemmas/unrestricted-one-to-two-periods.md)
is attaining a minimum tileable width and bounding internal straight
runs despite sliding. The resulting strip may be narrower and the
periodic alternative may change the original translation. I found no
earlier proof covering these arbitrary convex contacts in this follow-up.

## Search record

On 19 December 2026 I screened web results and the arXiv literature
index, then checked the cited primary passages. Representative web queries
were

* `"tilings" "heptagons" "pentagons" only two shapes congruent Euclidean plane 5 7 pentaheptite classification two lengths`
* `"pentaheptites" "face-regular" plane tilings Deza tilings geometry classification Tilings euclidean pentaheptites`
* `"equilateral pentagons" "equilateral heptagons" convex tiling aperiodic two prototiles`
* `"pentaoctites" "tilings" pentagonal octagonal 5 8 two congruent planar classification`
* `"Cauchy" "sign changes" tilings plane doubly periodic graph torus rigidity parallel polygons`
* `"torus" "holomorphic quadratic differentials" Lam dimension discrete on torus circle pattern sign changes`
* `"convex tilings" kenyon torus doubly periodic moduli realization theorem areas parallel redrawing Thurston`
* `"3.7.1" "tilings and patterns" "strongly periodic" tiling convex unrestricted extension conjecture tilings 2026`

The arXiv searches included `convex polygons prototiles side lengths linear independent tiling deformation signed area torus mixed polygon rank`,
`two shapes tilings Euclidean tilings by pentagon heptagon pentaheptites two prototiles length`
and `periodic strip one periodic weakly periodic doubly periodic plane polygon tiling cylinder tilings periodicity`.
The follow-up relied on the earlier audits for the books and historical
attributions. It did not enumerate all crystalline nets, compare every
geometric realization or cover unpublished proofs.
