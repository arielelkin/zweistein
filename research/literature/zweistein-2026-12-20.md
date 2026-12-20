# Prior art for the five-piece pentagon and heptagon construction

**Audit date 20 December 2026.** This is a literature and equivalence
check under §13.2 of the research protocol. It does not certify either
proof.

**An earlier public claim answers the same question by the same
dissection family.** Andrew Bayly, [*An Aperiodic Set of Two Convex
Polygons*](https://doi.org/10.5281/zenodo.23845916), preprint dated
28 October 2026, deposited 31 October 2026. See the [PDF](https://zenodo.org/records/23845916/files/Two_Convex_Polygons.pdf),
especially Theorem 1 p. 2, the cuts p. 3, Table 1 p. 4, Proposition 4
p. 5, the proof p. 6 and §§6–7 pp. 7–8. This supersedes any impression
from the [earlier keyword searches](two-convex-primary-boundary-2026-10-19.md)
that there was no previous answer.

## What was already public

Bayly studies isometric copies of two unmarked convex polygons, including
reflections, with arbitrary contacts. A tiling by the two shapes could
in principle omit either. His theorem asserts existence, unique local
regrouping of **every** such tiling into congruent copies of a specific
member of the Smith–Myers–Kaplan–Goodman-Strauss family and absence of
any nonzero translation. Thus the original existential question, the
choice of parent family, the general cut, the 3+1 handedness split of the
pentagons and the use of forced regrouping all have prior art. His optional
minimality corollary assumes a monohedral classification. No such
classification is needed to exhibit a pair.

Bayly's October Theorem 1 explicitly assumes Proposition 4 for
`(a,b,d) = (299,240,208)`. It reports pruning 18 first coronas of the
heptagon to two, and 368 of the pentagon to 25, each assigning the
central tile to a unique parent role. §§3–5 explain the treatment
of partial contacts, a floating-point prefilter, exact calculations,
two implementations and checks against substitution patches. The
author reports no independent review. The [repository caveats](https://github.com/andrewbayly/aperiodic_convex_polygons/blob/7a24d7de5b2f8d5eaf55b8be5bfc354637f38df3/README.md#caveats-please-read)
distinguish testing the pruning implementation from proving its coverage.
This audit read the paper and supporting notes. It did not rerun or
validate his engine. I found no published refutation in the sources
checked. A prior claim counts for attribution regardless of its review
status.

The same paper explicitly introduces two free parameters up to scale.
§6 reports a numerical scan, with the same pattern at 226 of 440 grid
points, and §7 asks about uniform proof on a region. The [author's
notes](https://github.com/andrewbayly/aperiodic_convex_polygons/blob/7a24d7de5b2f8d5eaf55b8be5bfc354637f38df3/NOTES.md#L238-L240)
give the ranges of the scan at `b=1`. The paper claims a proof for
**one parameter point**. Merely suggesting that there should be a
continuum is also prior art.

**Later revision unresolved.** On [18 December](https://github.com/andrewbayly/aperiodic_convex_polygons/commit/7a24d7de5b2f8d5eaf55b8be5bfc354637f38df3)
Bayly added a notice saying his latest paper now uses a hand proof.
The [paper-v2 code release](https://github.com/andrewbayly/aperiodic_convex_polygons/releases/tag/paper-v2)
points to commit `59abedf006a92e3aed3bcad29e56ceaaea17a016` from
19 October and lists no attached manuscript. The [Zenodo versions
API](https://zenodo.org/api/records/23845916/versions) returned only
record 23845916, the October computer-assisted paper. Neither the scope
nor the method of the announced hand proof could be established from
these records. The October text cannot settle what Bayly proves in his
updated manuscript. There is no basis here to claim the first hand proof.

## Exact identification of the cut

Use the indices of [the project construction](../searches/switch-heptagon.py)
and let \(M\) be the midpoint of the side from 2 to 3. Under the
following coordinate change Bayly's §2 cuts are exactly the project's
ones.

| Bayly notation | Project notation |
| --- | --- |
| \(0,1,2,3,4,5,6\) | \(10,11,12,0,1,2,M\) |
| \(7,8,9,10,11,12,13\) | \(3,4,5,6,7,8,9\) |
| \(P,Q,R,S\) | \(14,16,15,13\) |
| \(A,B,C,D,H\) | \(P_3,P_4,P_1,P_2,Q\) |
| \(a,b,d\) | \(1,41\sqrt3/100,12/25\) |

Here the change includes a cyclic shift and rotation of the parent.
For a direct check, write project coordinates as \((X,\sqrt3Y)/200\)
and use the integer pairs below. The parent boundary in this order
starts with two unit sides followed by two sides of length \(b\) and
has the full cyclic length and angle list of Bayly §2, including the
flat corner at \(M\). Point 14 lies 96/200 along side 7 to 8. The
vector from 11 to 16 is \((48,-48)\), of length 96/200, bisecting the
reflex angle from heading 180° through 300° to 420°. Relative to 11,
the vectors to 8 and 15 are \((223,-23)\) and \((-77,-123)\).
Their sum is parallel to \((48,-48)\) and their difference is
perpendicular to it under the metric \(XX'+3YY'\). This proves the
first reflection in Bayly's construction. Relative to 0, the vectors to
16 and 13 are \((248,34)\) and \((73,-141)\). Their sum is parallel
to \((123,-41)\), the vector to 15, and their difference perpendicular
to it. This proves the second reflection. Substituting these indices in
Bayly's five cyclic face lists gives the project faces up to cyclic shift.
In particular the exceptional reflected pentagon is his \(B\).

The two **specific** geometric pairs differ even up to similarity.
Bayly's Table 1 gives the pentagon sides in the order
\((a,d,\ell,b,b)\), with \(\ell=312\sqrt3-275\). In this project
they are \((1,12/25,\sqrt{13}/4,41\sqrt3/100,41\sqrt3/100)\).
In each, the repeated length is unique and the longest side is \(a\).
Their ratio \(b/a\) is rational in Bayly's October example and
irrational here. Also \(a/b\) here is irrational, so this is not a
point of his rational grid. This distinction leaves the underlying
construction identical.

## External theorem used to pass from the pieces to the parent

David Smith, Joseph Samuel Myers, Craig S. Kaplan and Chaim
Goodman-Strauss, [*An aperiodic monotile*](https://doi.org/10.5070/C64163843),
*Combinatorial Theory* 4(1) (2024), #6, [journal text on arXiv,
v3](https://arxiv.org/pdf/2303.10798v3). Use Theorem 1.1 and §6
Theorem 6.1 together.

* [§1.3, pp. 8–9](https://arxiv.org/pdf/2303.10798#page=8)
  uses closed tiles covering the plane with pairwise disjoint interiors
  and all Euclidean isometries, including reflections. Edge-to-edge is
  a separate condition. A single nonzero translation gives weak
  periodicity. Theorem 1.1 asserts Hat aperiodicity, Theorem 2.1 gives
  existence, and the paragraph before Theorem 3.1 explicitly explains
  the passage from ruling out strong periodicity to ruling out weak
  periodicity for the Hat. Theorem 3.1 in isolation rules out strong
  periodicity.
* [§6, pp. 46–47](https://arxiv.org/pdf/2303.10798#page=46)
  splits the doubled Hat side into two unit sides. Replacing the unit
  lengths by \(a\) and the \(\sqrt3\) lengths by \(b\) gives
  \(\operatorname{Tile}(a,b)\). Theorem 6.1 for positive
  \(r,r'\ne1\) gives a bijection of tilings of
  \(\operatorname{Tile}(1,r)\) and \(\operatorname{Tile}(1,r')\)
  by changing those lengths, preserving orientations and ordered
  incidences on both sides of maximal straight boundary segments.
  There is no irrationality condition. Both ratios above qualify.
  Use \(r'=\sqrt3\) for the Hat. Positive scaling does not change
  existence or the presence of a nonzero translation.
* A period transfers even if its vector changes. A parent translation
  permutes tiles and maximal segments preserving these incidence data.
  In the changed tiling, translate one tile to its corresponding image.
  Given this oriented tile, each incident segment's position is forced
  by the ordered list and lengths on its bank. The opposite bank then
  determines the positions of all its tiles. The segments are finite
  by §6. Propagate across shared segments, using connectedness of
  adjacency by positive-length contacts (join interior points by a path
  avoiding the locally finite vertices). This translation realizes the
  entire permutation and is nonzero since the image tile is distinct.
  Thus all parents at the admissible ratios inherit absence of a
  translation as well as existence. This argument requires a plane
  tiling. It does not infer aperiodicity from patches or rule out
  unintended assemblies by the convex pieces.

## Other nearby sources

* Teruhisa Sugimoto, [*Aperiodic sets of three types of convex
  polygons*](https://arxiv.org/pdf/2404.00534v5), pp. 1–4, 10–16,
  20, quotes the question from Croft, Falconer and Guy, *Unsolved
  Problems in Geometry*, C18. Methods 1 and 2 for some parameters
  and especially [Method 3, Figs. 15–17](https://arxiv.org/pdf/2404.00534#page=14)
  already produce four pentagons and a heptagon. In Method 3 the
  three movable pentagons have angles 90°, 120°, 105°, 105°, 120°
  and line symmetry. There is also a different fixed pentagon. The
  parent is Tile(1,1), and the convention forbids reflection. As
  explained on p. 4, once reflections are allowed a periodic tiling
  of that parent can be subdivided periodically. See also the
  qualifications on p. 20. Sugimoto's [2025 conversion](https://jxiv.jst.go.jp/index.php/jxiv/preprint/view/1282)
  (abstract) involves three types of pentagons. His [September
  2026 study](https://arxiv.org/abs/2609.09603) concerns pairs of
  **concave** polygons and asks about their aperiodicity.
* Ammann's Penrose recomposition uses two pentagons and a hexagon.
  See Sugimoto Fig. 1 and Vivian Olsiewski Healey, [arXiv Theorem
  4.6 and Corollary 4.8](https://arxiv.org/pdf/0912.3814#page=10),
  [journal record](https://scholar.rose-hulman.edu/rhumj/vol12/iss2/7/).
  The [project comparison](../lemmas/ammann-forcing-aperiodicity.md)
  discusses the journal numbering and contact assumptions.
* Jowers and Moat, [*What Lies Beneath a Family of Aperiodic
  Monotilings*](https://archive.bridgesmathart.org/2025/bridges2025-169.pdf#page=6),
  Bridges 2025, Fig. 7, connect selected vertices. Their Hat
  reconstruction has eight polygon types and varying the ratio
  typically gives eleven. The [project's other cut](../lemmas/switch-hat.md)
  has a hexagon with a periodic tiling.
* The 2026 [Ammann bar construction](https://arxiv.org/pdf/2607.14693v2)
  uses matching rules. Džuklevski's [convex simulation](https://arxiv.org/abs/2612.06357)
  uses six times the number of input Wang tiles. The [AI-associated
  three-dimensional monotile](https://arxiv.org/abs/2609.19214) is a
  spatial result. No identifiable tiling publication matching the
  acronym “LTHC” surfaced in the searches below.

## Search record and limitations

Search date 20 December 2026. Web indexing missed the decisive source
even in several exact-title searches. The successful lookup was the
[OpenAlex citations of Sugimoto](https://api.openalex.org/works?filter=cites:W4393903631),
also returned by OpenAlex `title.search:aperiodic AND convex`. See
[Bayly's OpenAlex record](https://openalex.org/W7224993934).
The [concept DOI](https://doi.org/10.5281/zenodo.23845915) and version
DOI refer to the same work. The Zenodo [metadata](https://zenodo.org/api/records/23845916)
and [download](https://zenodo.org/api/records/23845916/files/Two_Convex_Polygons.pdf/content)
were checked directly via HTTPS and the PDF read with Poppler.
The file was 886294 bytes, SHA-256
`2f0d36e46e0c03497ddd3fcbbf623faabf915a7252b3dbc69a7068a8c24b5984`.
This fixes the version to which the comparison applies.

Database checks included the following queries.

* OpenAlex `cites:W7224993934` (zero returned),
  `author.id:A5099304336,from_publication_date:2026-01-01`,
  `title.search:aperiodic AND (prototile OR tileset OR tiles OR polygon),from_publication_date:2025-01-01`
  and a title-filtered citing search on the Hat paper. Semantic Scholar
  citations of `ARXIV:2404.00534` missed Bayly.
* DataCite `titles.title:(aperiodic AND convex)`,
  `titles.title:"An Aperiodic Set of Two Convex Polygons"` and
  `creators.nameIdentifiers.nameIdentifier:0009-0009-2307-2393`,
  [author's ORCID works](https://orcid.org/0009-0009-2307-2393),
  Zenodo `aperiodic AND convex AND polygons`, Crossref title
  `aperiodic convex polygons` and the exact title with author Bayly.
* arXiv full-text literature searches included
  `aperiodic set of two convex polygons unmarked tiles dissection hat pentagon heptagon`
  and `smallest number convex polygonal prototiles force nonperiodic plane tilings isometry`.
  Direct arXiv API searches included
  `abs:convex AND abs:aperiodic AND (abs:prototiles OR abs:polygons OR abs:tilings)`,
  `ti:aperiodic AND (ti:tiles OR ti:polygons OR ti:convex OR ti:prototiles)`,
  `au:Bayly AND (all:tile OR all:polygon OR all:tiling OR all:aperiodic)`
  and `all:aperiodic AND all:pentagon AND all:heptagon`.
* GitHub public repository search `aperiodic convex`, issues
  `"aperiodic" "convex polygons"`, Bayly's branches, tags, releases,
  recent commits, issues and repository list. The [author's repository](https://github.com/andrewbayly/aperiodic_convex_polygons)
  had no listed issues when checked.

Representative literal web queries, grouped by search direction, follow.
These included journal and archive records, MathOverflow, Math Stack
Exchange, independent problem sites and searches for machine-assisted work.

```text
"two convex" "aperiodic" polygons 2026 solved aperiodic set pentagon heptagon
"aperiodic pair" "convex" polygons 2026 aperiodic tiles
"smallest" "aperiodic set of convex" tiles
"two or even one" "convex prototiles" C18
site:arxiv.org aperiodic two convex polygons after:2026-09-01
site:mathoverflow.net aperiodic convex prototiles two
site:math.stackexchange.com aperiodic pair of convex polygons tiles
site:emergentmind.com/open-problems aperiodic convex polygons pair Sugimoto
site:qedmarket.com convex polygons aperiodic set tiling
"four pentagons" "heptagon" hat monotile
aperiodic tile dissection into "convex pieces" hat tiles
2026 "aperiodic" "convex heptagon" pentagons "hat" aperiodic dissection
"Aperiodic sets of three types of convex polygons" "Sugimoto" cited by 2026
site:jxiv.jst.go.jp Sugimoto convex pentagons tile sets 2026 "aperiodic" types tilings
非周期タイル 凸五角形 七角形 ハット 分割 2種類 非周期タイル集合
pavage apériodique "deux polygones convexes" pavés apériodiques découpage chapeau 2026
"zwei konvexe" Polygone aperiodische Pflasterung Aperiodische Kacheln 2026
двух выпуклых многоугольников апериодическая мозаика 2026
"An aperiodic monotile" erratum flaw gap 2026 Smith Myers proof Theorem 6.1
aperiodic set of two convex polygons unmarked tiles 2026 AI solution arXiv
"aperiodic" "convex polygons" 2026 AI pentagon heptagon solution 2026 OpenAI DeepMind
"LTHC" "aperiodic" convex tiling 2026
site:arxiv.org "LTHC" tiling hat tilings
"An Aperiodic Set of Two Convex Polygons" "Bayly" Andrew 2026
Bayly aperiodicity dissection "Tile(299, 240)" proof
"Andrew Bayly" convex polygons critique tiling proof validity error 2026
"andrew bayly" "aperiodic set" "pentagon" after:2026-10-28
site:andrewbayly.github.io "convex polygons" aperiodic 2026
```

A second revision check found [Bayly’s 28 November viewer](https://github.com/andrewbayly/micro/blob/48eefe561230fc5263a3615ab8805006e78174e8/tiles/tiling.js#L1-L16)
uses the single October triple. It generates intended patches. This cannot
establish the scope of his later proof. The search also covered the
[account's public Zenodo records including all versions](https://zenodo.org/api/records/?q=parent.access.owned_by.user:1630475&sort=mostrecent&allversions=true),
the [DataCite concept record](https://api.datacite.org/dois/10.5281/zenodo.23845915),
the author's websites, MathOverflow and Math Stack Exchange posts, OpenAIRE,
HAL, zbMATH, OSF and November and December arXiv listings. No revision
with a verifiable theorem statement was located.

**Bounded conclusion.** Attribute the positive answer and construction
family to Bayly as a prior public claim. The [uniform theorem](../proofs/zweistein.md) on the explicit
region 0 < x < 1 and 1/2+x < √3 b < 1+x with b ≠ 1 extends the
scope of the October text. Its conclusion concerns the forced
grouping and aperiodicity, without asserting constant corona counts. I did
not find a proof of such a region in the checked material. Any statement
of originality must acknowledge the December announcement and the
unavailable scope of that revision. Indexing gaps, alternate titles,
private work and unindexed revisions prevent a broader priority claim.
