# Current research state for two convex tiles

## Resolution · 20 December 2026

**Yes.** A convex pentagon and a convex heptagon force aperiodicity.
The [proof](research/proofs/zweistein.md) gives the exact pair and a
uniform reconstruction theorem for a family of cuts. It uses the
published Hat theorem for the parent shape. The [illustrated history](writeup.md)
traces the search from August to December.

### Aperiodicity by forced dissection

* **Family.** Normalize the reference side to 1. Take 0 < x < 1,
  1/2+x < √3 b < 1+x, b ≠ 1. The cut of Tile(1,b) always gives four
  congruent pentagons and one heptagon. Every unrestricted plane tiling
  by the two shapes canonically recovers these groups. Smith, Myers,
  Kaplan and Goodman-Strauss, [Theorems 1.1, 2.1 and 6.1](https://arxiv.org/abs/2303.10798),
  supply existence and exclusion of even a single translation for
  the parent. See §§2–8 for the proof including every exceptional angle.
* **Provenance.** The [corrected search pilot](research/certificates/switch-outer-full.txt)
  suggested row 817. The proof uses no completeness property of that
  pilot. The elementary [specific example](research/lemmas/switch-heptagon.md)
  has x = 12/25 and b = 41√3/100. The outside right-angle pentagon
  spans the split at 14 and forces the fourth join. Both repeated
  lengths and an unavoidable partial contact occur.
* **Why the earlier searches missed it.** The [October 12 deformation](research/searches/hat-four-pentagon-deformation-gate.md)
  varied the parent ratio with a fixed four-piece cut. The [October 19
  Sugimoto case](research/searches/sugimoto-method3-two-class-first-gate-2026-10-19.md)
  had four pentagons and a heptagon, but used a different dissection
  of the equal-sided parent. Only three of those pentagons agree.
  The [two-junction search](research/searches/hat-two-junction-incidence-gate-2026-10-19.md)
  allowed only pentagons and hexagons and only four specified boundary
  endpoints. The [successful search](research/searches/switch-checkpoint.md)
  allowed a heptagon, a variable side ratio and cuts ending inside
  straight sides, including 13 on 2–3 and 14 on 7–8. The earlier
  exclusions were specific to their models.
* **Prior work.** After reconstructing the example, the citation search
  found [Andrew Bayly's October preprint](https://doi.org/10.5281/zenodo.23845916).
  His §2 describes the same cut. His Theorem 1 treats the point
  x = 208/299, b = 240/299. His [December revision](https://doi.org/10.5281/zenodo.25464560) gives a geometric proof for x = 1/2, b = 3/4. Our theorem covers both points. See the [audit](research/literature/zweistein-2026-12-20.md).
  No claim of priority for the construction or the first hand proof.
* **Adversarially reviewed.** [Individual pair](research/reviews/heptagon-attack.md),
  [family away from 75°](research/reviews/heptagon-family.md),
  [75°](research/reviews/heptagon-75.md), [complete solution](research/reviews/heptagon-entire.md).
  Review found omissions of ADDU and DFU at 13 and ADDU at the later
  A–U comparison. Another review invalidated the claim that 13 must
  be full. Only an overrun along 15–13 is excluded. The [whole review](research/reviews/heptagon-entire.md#partial-contacts-and-the-defect-at-point-13)
  gives a counterexample to the discarded assertion. Independent checks
  passed on all repairs. The alternate [coefficient test](research/lemmas/heptagon-special.md)
  is unnecessary for this proof.
* **Exact checks.** See §9 of the report for the commands. Replayed the
  [integer data](research/certificates/switch-heptagon.json), the
  [1,278 angle multisets](research/certificates/heptagon-angles.json),
  6,175 indexed multisets, 271,440 ordered lists and 65 nonconsecutive
  parent side pairs. At 75° the independent geometric comparison
  covered 22 interior breakpoints and 23 open intervals. The
  [window](research/certificates/heptagon-window.json) is a drawing of
  1,156 parents and 5,780 children with 28,585 separation checks.
  The four SVG figures replay via research/searches/zweistein-figures.py.
* **Presentation.** The [interactive result](https://zweistein.arivibes.com/#results=zweistein)
  includes both exact examples and angle coincidences. The atlas ID
  is `switch-heptagon`. The [article](https://zweistein.arivibes.com/#search)
  illustrates the half-turn construction, the Hat family and the
  partial contact that forces the last pentagon.

### Explorer and verification

* The [tiling explorer](https://zweistein.arivibes.com/#explore)
  uses a [nested Hat generator](research/searches/infinite-hat.md).
  The previous finite drawing stays embedded with all 1,156 placements.
  Higher levels follow the reference substitution. Offsets in four
  integer coordinates allow changes in the length ratio. The browser
  descends only the visible portions and preserves location in the URL.
  Saved link centers are limited to ±2⁴⁰ units per axis.
* The [seven colorings](research/searches/hat-colors.js) show congruence,
  placement in each Hat, handedness, unit-edge direction, two levels
  of the substitution and [long strips](https://zweistein.arivibes.com/#explore&mode=strips&zoom=0.065).
  The last view follows corner 3 into notch 11, coloring chains of
  at least 16 Hats by direction. [Vertex matching](research/reviews/hat-strips.cjs)
  independently recovered the classification of 8,058 Hats. The
  [palette check](research/reviews/hat-colors.cjs) covers five palettes.
* The angle lists follow the two reference polygons. At the [nearly
  flat example](https://zweistein.arivibes.com/#explore&x=99&c=49&inspect=1)
  the inspector locates the short edge between 5 and 6. The numbered
  schematic exaggerates the bends. The main canvas retains the actual
  shape. Corner highlighting is opt-in. The local reader typesets the
  embedded Markdown during the build, including tables and math.
* The [exact check](research/searches/infinite-hat.py) verified
  levels 0 through 34, 617 symbolic contacts and the absence of an
  exterior edge in every reachable camera box. The [independent
  browser geometry test](research/reviews/infinite-hat.cjs) checked 145
  views, including far positions, angle exceptions and repeated visits.
  This rendering work supplies no premise of the mathematical proof.
* The atlas includes 723 verified tilings and 33 experiments.
  The offline build includes the article, its figures and the
  linked results. External references require a connection.

### Independent exclusion work

* [Hexagons](research/lemmas/hexall-rest.md). All 298 remaining cases
  for three lengths passed independent review. The [binary checkpoint](research/searches/hexall-binary-checkpoint.md)
  has 21 of 46 producer decisions, 25 open. These exclusions are
  unnecessary for the construction. No assertion for all hexagon pairs.
* [Pentagons](research/lemmas/pentagons-five-short.md). The five-shard
  replay passed all 128 master checks and the [review](research/reviews/pentagons-five-short.md)
  verified the keys and successful exits. See the [replay notes](research/searches/pentagon-discovery-notes.md)
  for the distinction between discovery scripts and the saved certificate.
  The argument relies on Z3
  without independently checked proof traces. One edge-to-edge tiling
  with at least five lengths implies a periodic alternative.
* Earlier pause instructions and unresolved statuses below are historical.
  Nothing in the older portfolio is required to infer the positive answer.

## Research checkpoint · 20 December 2026, 00:59 Madrid

**Unresolved at this checkpoint.** The following notes describe the
search before the pentagon and heptagon construction was verified.

1. For the two-hexagon question, [binary checkpoint](research/searches/hexall-binary-checkpoint.md).
   Eighteen of 46 families have producer decisions, not a proof of
   all binary inputs. The [remaining three-length proof](research/lemmas/hexall-rest.md)
   completed its author's 298 checks. The [independent audit](research/reviews/hexall-rest.md)
   checked all 4697 gluings and 6835 failed disks but its separate
   arithmetic run was interrupted at 262 lines by the pause.
   Finish the last 36 entries in saved JSON order and check the
   actual solver command exit status, or rerun the full checker.
2. First review the [new cut argument](research/lemmas/one-short-side.md).
   It may eliminate every equilateral longer partner altogether under
   size separation and absence of π lists on A. The preceding
   [patch](research/lemmas/shorter-islands.md) and [pentagon consequence](research/lemmas/shorter-partner.md)
   passed review. The latter forces B to have five sides and an
   angle at most 72°. The natural remaining case is a finite block
   with one A side against unequal B totals, including a+b=c.
3. [Five-length pentagons](research/lemmas/pentagons-five-short.md)
   passed the individual component checks including 0001200034.
   The combined rerun of the final bundled checker was paused after
   21 of 128 inputs. Repeat the command in the note, check all 128,
   and commission a fresh independent synthesis and certificate
   audit. Exploratory pentagon scripts, in particular the old pricing,
   projection and spurious-model pilots, are not evidence. Keep only
   the proof dependencies once the final review passes.
4. Resume the independent [positive dissection route](research/searches/switch-checkpoint.md).
   The reviewed [five-piece example](research/lemmas/switch-hat.md)
   gives a tiling without a period, but the hexagon tiles periodically
   on its own. There is still no forced pair.
5. The local offline artifact is `dist/index.html`. The new Results
   chapter `#results=contacts` and Overview comparison explain
   [the disjunction](research/lemmas/distinct-whole.md). Website
   and atlas checks passed before pause. Fresh website review and
   publication are deferred. The live site still has the older build.

## Evening research · 19 December 2026

**Unresolved.** Resume the unrestricted problem. [Source boundary](research/literature/two-convex-primary-boundary-2026-10-19.md).
Test a change to the 430-rhomb construction that removes selected contacts
before splitting vertices. Test a separate enforced source and the
two-species obstruction to periodic quotients independently. The older
handoff below is the pre-run state. No candidate accepted.

* [Heptagon equality case](research/lemmas/quotient-rewire.md) in review.
  With mixed totals in multiples of π/2 and native angles above π/4,
  the 408 nonempty word sets give 401 small quotients and seven open
  failures. No general bounded-island hypothesis.
* [Collapsed directions](research/lemmas/ratio-force-collapsed-directions.md)
  in review. Tests forced handedness for whole-edge tilings. The
  illustrative metric also fails a local test.
* [Regrouping](research/searches/regroup-diagonals.md) in review.
  The radius-five core gives no diameter-four pair from unions of
  quarter-rhombs after singleton exclusions. Diameter six discarded.
* Deleting monochrome contacts at triples and then re-expanding
  gives some finite degree assignments. The first run used frozen
  boundary conditions and is discarded. Test uniform dissections
  with boundary freedom. Separately test rows arising from two
  nonconsecutive selected contacts per pentagon.

### First independent checks and row development

The [seven-sided review](research/reviews/quotient-rewire.md),
[handedness audit](research/reviews/ratio-force-collapsed-directions.md)
and [regrouping check](research/reviews/regroup-diagonals.md) passed.
The [new contact test](research/searches/penrose-exchange.md) and
[review](research/reviews/penrose-exchange.md) give the 420 versus
430 counting contradiction for the fixed deletion rule, and eight
degree-only passes but no uniform dissections in the finite tests.
No geometric pair follows from these passes.

[Two selected contacts](research/lemmas/pentagon-two-rail.md)
give a periodic escape in monochrome rows for three distinct other
lengths. [Review](research/reviews/pentagon-two-rail.md) passed.
[Exchanging species](research/lemmas/pentagon-rail-exchange.md) and
[imbalance bounds](research/lemmas/zigzag-transducer.md) are under
review. [Drifting pairs](research/lemmas/pentagon-rail-drift.md)
address a crossed equality. The three arguments need an X/Y
whole-edge witness. No such assumption is known for general pairs.

### Distinct lengths on pentagons

The [mixed-row review](research/reviews/zigzag-transducer.md)
and [drift review](research/reviews/pentagon-rail-drift.md) passed.
[Distinct bank lengths](research/lemmas/pentagon-rail-distinct.md)
now gives a periodic alternative for three pairwise distinct Y lengths
within each pentagon, allowing changes of species across either group.
[Independent review](research/reviews/pentagon-rail-distinct.md) passed,
including the unmixed, changing parity and consecutive roof arguments.

[Complementary cycles](research/lemmas/pentagon-complementary-whole.md)
and the [five-distinct synthesis](research/lemmas/pentagons-distinct-whole.md)
are ready for review. They address every pair of pentagons with five
different lengths each having a whole-edge witness. Exploratory SMT
incidence probes discarded. The four-face gluing and counts are
direct, with no computation needed in the proof. Partial contacts
and repeated lengths remain open outside the cited results.

### All side counts with distinct lengths and the seven-length census

[Review of the complementary case](research/reviews/pentagons-distinct-whole.md)
passed and includes an independent eight-face gluing. The
[general distinct-length theorem](research/lemmas/distinct-whole.md)
extends this to any side counts under a whole-edge witness, with each
species having distinct lengths internally. The core new computation
is the [pentagon-partner search](research/searches/pentagon_high_partner.py)
and [transcript](research/certificates/pentagon-high-partner.txt).
It covers 48 and 86 orbits, with nine minimal supports needing maps.
[Independent checker](research/reviews/distinct-whole.py) passed.
No metrics are newly asserted. The preliminary gluing and orbit probes
were discarded.

[Four private sides and the census](research/lemmas/pentagon-rail-palette.md)
and [fixed block sizes](research/lemmas/row-carry-size.md) await review.
The [seven-length argument](research/lemmas/pentagons-seven-lengths.md)
addresses all thirteen remaining seven-length pentagon words from
that census. It needs independent review. An exploratory fractional
cover probe under searches has no proof status. Next test choosing
one corner per pentagon to meet all possible trivalent stars, then
prune quadruples and triples by simultaneous support. Other efforts
must address essential subdivisions and an independent construction.
No live exact candidate.

### Repeated lengths, partial contacts and new constructions

Independent audits passed for [all side counts](research/reviews/distinct-whole.md),
[the numerical census](research/reviews/pentagon-rail-palette.md),
[the thirteen remaining cases](research/reviews/pentagons-seven-lengths.md)
and [row codes](research/reviews/row-carry-size.md). Thus two pentagons
with at least seven lengths in total admit a periodic alternative
if they have a whole-edge witness. The census categories use the
first successful test on each canonical input.

Next test the six-length and smaller cases by angle and contact
balance plus explicit finite maps. The angle-free simultaneous
marks are a restriction and their absence does not preclude the
tiling. In parallel test partial banks and constructions outside
the aligned code and convex dissection hypotheses.

### Six numerical lengths over two pentagons

The [six-length draft](research/lemmas/pentagons-six-lengths.md)
uses [linear star balances](research/searches/pentagon_six_lengths.py)
including free ray counts at high vertices. The [certificate](research/certificates/pentagon-six-lengths.json)
records 29 conditional cells on 20 of the 127 remaining words. The
rest fail the relaxation directly. Awaiting independent verification.
No realizability claims. The earlier exploratory weighted marks,
misindexed ray attempt and threshold probes are discarded. The
retained test uses the two **different** ends of each sector and
has no angular thresholds for the unbounded-valence variables.
Smaller palettes remain active. Initial tests for five lengths
include solver timeouts and spurious supports. Work on partial
banks and irregular boundaries continues in parallel.

### Unrestricted contacts and additional construction checks

[Independent verification](research/reviews/pentagons-six-lengths.md)
confirmed all six-length implications and checked 29 cells. For
five lengths the whole-edge case with simultaneous marks has a
completed preliminary run. Tighten this to a certificate. No
metric realization follows from these cells.

[Aligned slots](research/lemmas/bank-marks.md) with no one-against-two
or one-against-three sums and index-preserving two-against-two sums
give a periodic alternative even with partial contacts. [Review](research/reviews/bank-marks.md)
passed, including triangle-free equivalence. For 01234 with 01562
a coherent orientation test and small gluing census is in progress.
Investigate different parities of the three shared paths separately.

[Persistent anchors in a seven-child hexagon tower](research/lemmas/jagged-gosper.md)
force an affine-regular member by differentiability. [Review](research/reviews/jagged-gosper.md)
passed. Changing anchors would evade the present proof.
[Nonaligned multipliers](research/lemmas/phase-multiplier.md) and
[review](research/reviews/phase-multiplier.md) bound offsets in one
stack unless a periodic alternative exists. Direct additive codes
need simultaneous angular and length conditions. Order codes remain open.

### Marked corners and short permutation blocks

[The marked corner test](research/lemmas/pentagon-marks.md) covers
the 154 remaining five-length whole-edge words admitting simultaneous
marks. [Review](research/reviews/pentagon-marks.md) passed, including
the early deletions and all 164 cells. Unmarked words with repeated
sides are still active. Test consistency of consecutive neighbours
around any proposed tile, especially near vertices of high valence.

[Displaced triple](research/lemmas/pentagon-bank-coherent.md) and
[review](research/reviews/pentagon-bank-coherent.md) give six minimal
supports in the coherent case. Corrected the prose count of nontrivial
blocks to six. [Mixed parity](research/lemmas/bank-parities.md)
gives 31 conditional cells, now in review. Early discovery probes
allowing a whole side to fold on itself are discarded. The retained
checker explicitly forbids this. The [monochrome repeated-length
argument](research/lemmas/rail-low-monochrome.md) awaits review.

For four or five shared sides test the signed equations, plus balance
of exact two-by-two swaps and counts of interior joins on larger
blocks. The two largest systems have 889 and 2110 stars before
projection. The complementary five-cycle pair lacks the same signed
constraints. These are exploratory computations. No claim follows
from a timeout, a local support or a conditional gluing alone.

### Four and five shared lengths, whole edges on smaller alphabets

[Monochrome rows](research/reviews/rail-low-monochrome.md) and
[mixed parities](research/reviews/bank-parities.md) passed independent
review. [Seven more short-sum cases](research/lemmas/pentagon-bank-more.md)
give 119 conditional cells and seven exact coverage results, in
review. The slowest case used separate support and frequency solvers.
The independent proof does not need the exploratory timeouts or the
method of selecting supports. For 01234 / 02415 the analogous search
found four supports inconsistent by a reflected vector-sum argument
and others with maps. Replay in progress. This case needs control of
unbounded banks, including faults with no mismatched ends. For
01234 / 02413 no ordinary four-change sign survives.

[Five lengths with four or more on each pentagon](research/lemmas/pentagons-five-more.md)
and [the pair inequality](research/lemmas/five-1134.md) now give
a full internal coverage check on the 19 remaining cases, pending
independent review. This uses a whole-edge witness. The other
five-length unmarked cases and the four-length analogues are open.
Test a first pass over all remaining five-length words with a
short timeout for discovery, then recheck candidate coverage without
heuristic limits.

[Variable roles](research/lemmas/fan-variable.md) in regular fans
is in review. A new search with a Penrose rhombus coarse map is
active. Explore a construction where the angle and length rank drops
allow a genuine two-dimensional interaction, with its own extension
proof. The unrestricted problem is still open.

### Completion of partial cases and the three-contact approach

The [seven overlap systems](research/reviews/pentagon-bank-more.md)
and [single-sign system](research/reviews/pentagon-bank-one.md)
passed independent review. The latter includes 39 maps, four
geometric exclusions and [mismatch density](research/reviews/mismatch-density.md).
These results cover every four-shared overlap under the respective
short-permutation bounds. One bound is computable but unevaluated.
The five-shared complementary case remains. Try transferred parity
signs under a weight-two discrepancy. Extra short equalities remain
outside the argument.

The [five pooled length review](research/reviews/pentagons-five-more.md)
and [paired corner review](research/reviews/five-1134.md) confirmed
all 83 final conditional cells. This covers at least four distinct
lengths per pentagon and five pooled, given one whole-edge witness.
The separate [three consecutive private slots](research/lemmas/three-private-outer.md)
and [variable fans](research/lemmas/private-wedges.md) give the
periodic implication for all angles in that scope. Both
[outer](research/reviews/three-private-outer.md) and
[variable](research/reviews/private-wedges.md) checks passed.

[Three nonparallel selected slots](research/lemmas/three-nonparallel.md)
now gives a periodic alternative for a uniformly present species in
any finite family, when all their positive-length contacts are
with the same respective slots of that species. [Review](research/reviews/three-nonparallel.md)
passed, including transfer of the physical fillings. This removes
the old exceptional-heading restrictions except for parallelism.
The proof uses [triangle stars](research/lemmas/triangle-right.md)
and [the equilateral case](research/lemmas/rainbow.md). Independent
[triangle](research/reviews/triangle-right.md) and
[lattice](research/reviews/rainbow.md) checks verified 35 maps and
all 16384 oriented lists. The [parallel argument](research/lemmas/parallel-three.md)
is in review. Try selected contacts that allow index changes across
a repeated length. The 140-word five-length pilot had 78 candidate
passes, nine local survivors and 53 timeouts. Discard these counts
as proof. Rerun with new structural restrictions and verify the
coverage from scratch. One early separate-solver probe missed
linking the active flags to corresponding angle equations and was
discarded before use.

[Fans with variable roles](research/reviews/fan-variable.md),
[Penrose hubs](research/reviews/penrose-hubs.md) and
[diagonal choices](research/reviews/flip-dual.md) passed their
checks. For omitted diagonals the pentagon with a heptagon or
octagon may meet the finite degree conditions, but an aperiodic
pair would need more than two angles in at least one species.
No extension is claimed. A new construction attempt uses two
species with equilateral selected directions.

### Any three matching indices and four consecutive slots

[Parallel sides](research/reviews/parallel-three.md) passed review.
The [three-index synthesis](research/lemmas/three-selected.md)
has no heading restriction. For any two polygons in a whole-edge
counterexample, in every limiting distribution at most two indices
per species may have only themselves as positive-frequency mates.
The [four-slot path](research/lemmas/four-private-path.md) rules out
a pentagon with four consecutive sides matching only within that
path and no consecutive repetition in it. [Review](research/reviews/four-private-path.md)
passed. Added the explicit singleton reference.

[Two sharp corners at different labels](research/lemmas/color-triangle.md)
passed [review](research/reviews/color-triangle.md). The same-label
case is under review. The [weight-two parity test](research/lemmas/parity-five.md)
on the remaining five-shared arrangement has a complete first run
under its own hypothesis, in review. Singleton parity and unrestricted
contacts remain open. Next strengthen the five-length relaxation by
forcing high-frequency matches and using convexity. Discard earlier
separate and direct solver passes as evidence. Retain their proposed
cells only if they pass a new complete checker.

### All nonzero parity discrepancies and whole pentagon links

[Two discrepant labels](research/reviews/parity-five.md) and
[one discrepant label](research/reviews/parity-five-one.md) passed
independent verification. For complementary cycles 01234 / 02413
any nonzero discrepancy space gives a periodic escape with no
nonpermutation identities through the stated bounds, 2500 for
weight two and 2^(10^7) for a singleton. The latter is a coarse
bound from a rational polyhedron, independent of physical lengths.
The zero space and short identities remain. [The same sharp corner](research/reviews/color-triangle-same.md)
also passed. Two sharp gaps on a single species remain open.
[Row order](research/lemmas/row-order.md) is in review. The
rotating triangle source is active with variable incidence.

Of 140 unmarked five-length whole-edge words with fewer than
four lengths on one pentagon, three matching indices cover 12.
A first no-timeout pass with the six-length method on 96 others
checked 80 proposed maps. Consolidation, further search and
independent review remain. Test the remaining 32 with necessary
inequalities from triangles on the five vertices, actual cyclic
arrangements of neighbors, and high-valence constraints. The
short runs with timeout and the exploratory separate solver
are discarded as evidence. In particular 00112 / 00314 and
00012 / 03044 admit small supports in a relaxation. No plane
tiling follows. A modular angular test that assigns positive
corner weights summing to one on each pentagon and integral
on all stars yields an immediate contradiction by star count,
but a full star count relaxation already detects this.

### Endpoint consistency and the rotating triangle dual

[Independent verification](research/reviews/sparse-tori.md) confirmed
[the two-endpoint test](research/lemmas/sparse-tori.md) on both sparse
examples and its use of one high ray at a time. Two individually
impossible lists can have a union forcing a ten-face torus. Thus
checking only separate lists can miss a periodic alternative.
The [order-code review](research/reviews/row-order.md) passed,
including the two-pentagon case. A four-pentagon block remains open.

The [rotating dual](research/lemmas/rotating-dual.md) and its
[review](research/reviews/rotating-dual.md) rule out uniform straight
dissections under the stated degree assumptions. The nonuniform
197 + 175 example is an incidence witness only. Test its metric fit
and possible extension. The complementary zero-discrepancy case
is active via matching and mismatch counts.

For the other 32 whole-edge inputs, tentative passes on 15 await
rechecking, including the anchor constraints. An early replay omitted
the anchor on five inputs, yielding SAT on 00012 / 01344 in the
weaker relaxation. That run and the version missing a Python import
are discarded. No claim follows from a high-valence pricing attempt
or any capped run. The latter is testing corner weights of at least
1/K at high stars, requiring total weight at least one unless a
shorter cyclic multiset passes its angle test.

### A forced square, 19 December, late evening

[Quarter notch](research/lemmas/quarter-notch.md) and its [two exact
drawings](research/certificates/quarter-notch.json) give an explicit
rational pair of pentagons with a 12-tile unrestricted repeat and
a 24-tile whole-side repeat. Both witnesses pass the [exact
check](research/searches/quarter_notch.py). The forcing and sharp
minimum proofs are in independent review. The tilings have IDs
`quarter-notch-square` and `quarter-notch-checkerboard`. Neither sorted
side-length list, normalized to its longest side, matches any pentagon
in the 712 earlier lattice records to within 0.00001 on each component.
The five special records use other shapes or non-lattice rules. The
example arose from a 24-face quotient for 00012 / 01134. Exploratory
rotation quotients, placements and numerical gap tests discarded.
A possible construction direction is to change the concave parent so
that it enforces a hierarchy. These squares themselves repeat freely.

[Zero discrepancy](research/lemmas/zero-g.md) and [equal outside
pair](research/lemmas/zero-g-equal.md) passed their [first
review](research/reviews/zero-g.md), with an index typo corrected.
The extra hand argument and [two join types](research/lemmas/zero-g-two.md)
await review. [Fitting the rotating dual](research/lemmas/rotating-fit.md)
and [an explicit partner bound](research/lemmas/partner-bound.md)
also await review. No pair accepted. The five-length search is still
in progress, with nine cases left for discovery or verification in the
smaller pentagon alphabet branch. A solver timeout has no force.

The [independent square audit](research/reviews/quarter-notch.md) passed
including both minima, all isometries, partial contacts and independent
flips. Both atlas records build and the new chapter is in preparation.
The [partner review](research/reviews/partner-bound.md) also passed,
including the 14,894 angle cells, eight exceptions and 96 ray tables.
Thus an unavoidable convex partner of a pentagon has at most 78 sides
even without contact restrictions. This is a necessary bound, with no
sharpness claim. The five-length work now tests projection of the link
equations onto aggregated angle counts.

[Two supplement types](research/reviews/zero-g-two.md) and
[the rotating fit](research/reviews/rotating-fit.md) passed independent
checks. There are 18 possible center supports in the two-join
projection. The rotating triangulation cannot be realized with at most
three angles overall or at most two on each shape. More angles and other
triangulations are open. Next test the dimension of remaining angle
variation with two or more L joins and zero discrepancy.

### Correcting the five-length test · 23:53 Madrid

The [five-length replay](research/searches/pentagon_five_short.py)
exposed a numbering error in the extensions beyond the earlier 96
unmarked short-alphabet cases. The underlying model assigns the high
ray variables in sorted order. The extension had rebuilt their names
in insertion order, including for the extra three-slot constraints.
An exploratory LP clause on 00012 / 00334 failed exactly on recheck.
Discard **all** outcomes relying on that extension. The model now
exports its ray dictionary directly. Anchor constraints generated
internally and using that dictionary now agree exactly. Recheck all
32 words, including any suggested cells and pricing clauses, from
the corrected model. The six-length and previous independent
five-length proofs do not use that reconstruction. The [square
proof](research/lemmas/quarter-notch.md) is entirely geometric.

[Common tips](research/lemmas/ammann-common-tip.md) gives a hand
obstruction for 17 faces with one indexed corner at all E and G
positions. In review. The common tip is slot 0. Earlier exploratory
comments identifying it as opposite c were wrong. Fixing slot 1
instead keeps c, tested separately on ten faces. The [changed
Hat orientations](research/lemmas/newparent.md) and [two pairs of
pieces](research/lemmas/newparent-four.md) are in review. Tests of
the general hexagon pair and complementary pentagon case are advancing.
Neither gives an answer for all polygon pairs.

### Dissections and exclusions · 20 December, 00:04 Madrid

[Four pooled lengths for hexagons](research/lemmas/hexall.md) passed
[independent review](research/reviews/hexall.md), including 2496
systems, 4091 conditional gluings, 239 patch exclusions and an analytic
case. The three-length investigation continues. This is unrestricted
in the tiling witness.

[Complementary pentagons](research/lemmas/zero-metric.md) passed the
[separate review](research/reviews/zero-metric.md), including all 370
linear combinations and 75 supports. The [synthesis for every overlap
order](research/lemmas/pentagons-short-permutations.md) is in review.
It requires five different lengths on each pentagon and forbids
nonpermutation identities through an absolute computable cutoff.
There is no gap from unknown real rank at larger cutoffs.

The [fresh second review](research/reviews/rereview-parents.md) passed for
the three repaired Hat and Ammann arguments. The fixed-slot solver on
the 80-face patch returned UNSAT in each of 25 assignments. Convert
that run to a self-contained test and free more positions. The two
independent search priorities are changing the forced parent assembly
and changing the hexagon length and angle orders.

The five-length checker rejected the old extension on 00102 / 00334.
The corrected search found a replacement with six maps. Retest it and
all other survivors. For 00012 / 01304 and 00012 / 01341 the projection
keeps reporting essentially identical multisets, with putative sixfold
corners. Test the actual five-sector links. Check separately the
18-face proposed cyclic gluing for 00112 / 02234. No conclusion yet
from these jobs or from failure to find gluings in small cyclic lifts.

### Preserving a nonperiodic tiling after a five-piece cut

[The new cut](research/lemmas/switch-hat.md) of Tile(2,√3) consists
of two congruent pentagons and three congruent hexagons. Its
[1156-parent drawing](research/searches/switch-drawing.md) has 5780
convex pieces, checked by 471648 triangles. Joining the middle
√3 sides and the unit sides respectively recovers dimers and triples.
A matching argument in the quotient by one period would turn any
period of the dissected tiling into a period of a Hat tiling. The
hexagon also tiles alone, with an explicit three-copy repeat. Thus
there is an aperiodic tiling in the ordinary sense of a tiling with
no period, but this pair is **not an aperiodic set**. [Fitting the
three hexagons](research/lemmas/switch-fit.md) appears to force this
escape even with free registrations. In review. No normalized length
list for either shape in the prior 714 lattice records. Pending
atlas IDs switch-hat and switch-h3. See [the comparison with
Jowers and Moat](research/literature/two-convex-primary-boundary-2026-10-19.md).

[Every pentagon overlap](research/reviews/pentagons-short-permutations.md)
passed the combined review. The cutoff is independent of geometry.
The [new projection](research/searches/pentagon_counts.py) has exact
passes for 13 five-length inputs, including the three for which the
old extension gave spurious passes, 0010200334, 0011203144 and
0012313134. All 13 together use 7631 count exclusions, some verified
by exact Z3 directly and the rest by integer combinations. The
remaining hard word is 0001200034. The fully unrestricted 128-input
claim is **not** established. The replay here only concerns whole-edge
witnesses. The other 114 are in a fresh replay. Earlier capped
active-support runs and affected pre-repair suggestions are discarded.

[The 80-face test](research/searches/ammann-register.py) also passed
for the ten-face case preserving c and all 25 fixed corner choices.
With each P2 free and any one P1 corner fixed, four cases passed a
time-limited probe, and the remaining slot 2 is being tested longer.
Allowing all P1 positions is a separate problem. No claim follows
from the timeouts. [Variable aligned strip blocks](research/lemmas/equimix-strip.md)
await review. [Three lengths](research/lemmas/hexall-three.md)
and [ordered turns](research/lemmas/hexall-equilateral.md) are in
development with independent audits to schedule.

### The regular pentagon and new vertex tests · 20 December, 00:40 Madrid

[Regular and equilateral pentagons](research/lemmas/regular-needle.md)
passed [independent review](research/reviews/regular-needle.md) including
a separate polyhedral test. With Q unable to tile alone, the only way
to tile with a regular pentagon and an equilateral Q is with equal
side lengths and Q the specified 36° tip pentagon. It has a four-face
rectangular repeat. Different scales, reflections and partial contacts
are included. The [exact drawing](research/certificates/regular-needle.json)
is in the atlas as regular-needle-pair. The Hat dissection and fitting
proofs passed review. The square, Hat and regular-pentagon additions
bring the local preview to 722 tilings and 33 experiments. The [necessary disjunction](research/lemmas/distinct-whole.md)
was selected for Overview and Results.

[Equilateral hexagons](research/reviews/hexall-equilateral.md) and
[three lengths on each](research/reviews/hexall-three.md) passed.
The remaining three-length inputs are in a separate replay.
The [free P2 test](research/lemmas/ammann-register.md) passed
including slot 2. A limited probe fixing P2 and freeing P1 left four
timeouts, without implications. The fixed P1 result and
[roof](research/lemmas/equimix-roof.md) and [strip](research/lemmas/equimix-strip.md)
tests are under review. The discarded numerical fitting attempts
supply no witness.

For the 128 five-length inputs the corrected direct replay passed
114 and the conditional projections another 13. For 0001200034
one symmetry run crashed inside Z3 and is discarded. Two fresh
discoveries produced UNSAT with 22 proposed cells each. Replay the
weaker system with only reversal and exchange symmetry, using
independently checked integer combinations for the count implications
where available. No conclusion yet for that last case.

### Smaller-side patches and the final five-length word · 00:53 Madrid

[Mixed T junctions](research/lemmas/mixed-half.md) and
[convex patches of the smaller shape](research/lemmas/shorter-islands.md)
passed [separate](research/reviews/mixed-half.md)
[checks](research/reviews/shorter-islands.md). The first forces a
three-term mixed side equality when all T fans consist of one A
and one B and the lengths are disjoint. The second assumes only
that all A sides are shorter than all B sides and that no list of
A angles sums to π, allowing repetitions. With neither singleton
tiling, B needs a corner ≤72° and an equilateral B needs a length
equal to two A lengths added together. The proof uses directed
arrows, convex components and the established block deformation.
Next investigate B angles in those convex components, especially
for B equilateral. [Ammann](research/reviews/ammann-register.md)
and [alternating roof](research/reviews/equimix-roof.md) and
[strip](research/reviews/equimix-strip.md) reviews passed.

The last five-length word 0001200034 passed the corrected exact
projection with 22 conditional gluings and 3180 exclusions, including
3173 integer combinations and three conditional tests of high
valence. The unnormalized pilot stopped at its cap and supplies no
evidence. The [proof and replay](research/lemmas/pentagons-five-short.md)
for all 128 words, with [certificate](research/certificates/pentagon-five-short.json.gz),
are in a combined rerun. Arithmetic replay and fresh independent review
of the complete synthesis are still needed. Use the existing discovery
log for older counts only in light of the corrected model.

The [lengths and contacts result](https://zweistein.arivibes.com/#results=contacts)
illustrates the necessary disjunction with a seam comparison. Cairo example and chapter checked on mobile and desktop,
source links and build tests passed.

## Handoff · 19 December 2026

**Unresolved.** All research sweeps are stopped. Resume at
[Where to resume](#where-to-resume). The website now includes 717 verified
tilings and 33 experiments. The 18 December notes below give the earlier
counts and mathematical status.

### Website and source checks

The [structural comparison](research/literature/priority-structural-2026-12-19.md)
and [construction comparison](research/literature/priority-constructions-2026-12-19.md)
identify earlier work behind the arithmetic of Golden stripes and
Multiplying rows. Both tilings remain in the atlas with attribution.
The [rank demonstration](research/lemmas/length-rank-demonstration.md)
and [independent verification](research/reviews/length-rank-demonstration.md)
show how a four-tile repeat breaks when the rational rank rises to nine.
The signed-area and staggered-seam examples now accompany that result.

The [additional source comparison](research/literature/website-additions-2026-12-19.md)
covers the [regular pentagon tests](research/lemmas/regular-multiple.md),
[hexagon length conditions](research/lemmas/hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md),
[finite tileability relations](research/lemmas/finite-tileability-relations.md)
and the [Y-pentagon obstruction](research/lemmas/pentagon-y-unrestricted-2026-10-15.md).
The [one-period theorem](research/lemmas/unrestricted-one-to-two-periods.md)
supplies a doubly periodic alternative in the six-distinct case.
The finite relation theorem gives no effective bound on the length tests.

## Handoff · 18 December 2026

**Unresolved.** Ariel stopped the session for the day before the 60%
weekly limit. The research workers have stopped all sweeps. No pair
has been proved aperiodic and no general impossibility proof is known
from this work. At that checkpoint the atlas had 717 verified tilings
and 32 experiments, including 32 new periodic examples in the tiling
count. Counts in individual sections record intermediate checks.

### Where to resume

1. Restart the [hexagon spacing test](research/lemmas/marked-hexagon-spacing.md)
   **from the beginning**. The first run used an incorrect reflection
   on side indices. Discard its counts. The corrected test stopped
   before completion. It needs a fresh review after replay. The
   [opposite-corner theorem](research/lemmas/opposite-mark-mixed.md)
   is separate and passed [review](research/reviews/opposite-mark-mixed.md).
2. The [fixed-midpoint checkpoint](research/searches/heading-affine-checkpoint.md)
   records an interrupted exploratory search. Justify the affine
   realization step and check completeness of the masks before drawing
   conclusions from the counts. The [array hypotheses](research/lemmas/heading-array-summary.md)
   are essential.
3. For pentagons the [two-angle case](research/lemmas/two-angle-pentagon-pairs.md)
   has a periodic alternative whenever tileable. For three angles,
   [finite reduction](research/lemmas/three-angle-pentagon-finite-reduction.md)
   uses an imported singleton classification. The samples still need
   classification. The 44 right-angle signatures below are one
   unresolved subproblem. Outside this branch the two-length obtuse
   pentagon–heptagon pilot still has 50 open rows.
4. Keep a direct construction effort independent of these exclusions.
   The prescribed Penrose expansion below has an audited negative
   result under its stated reductions. A new search needs a change
   of construction. The general [finite relation theorem](research/lemmas/finite-tileability-relations.md)
   supplies no effective length cutoff or general periodicity result.

Use the linked reviews for current verdicts and dependencies. Some
draft headers predate the independent check by another worker. Exploratory
counts and solver stops are not exclusions. No novelty claim is made.
The earlier restart brief describes only the state before this session.

The final handoff review found no blockers. The atlas build and all
three README tests passed, with embedded sources for all 32 additions.
The reviewer checked local links, archive manifests, Python compilation
and JSON parsing. This check did not rerun the large searches or
independently prove every result.

### Rank eight and Penrose expansion

* The [rank-eight draft](research/lemmas/coherent-rank-eight.md)
  applies the winding argument at q=8 with a rank-five pentagon and a
  partner of rank at least five. It claims that tileability without
  singleton tilings forces six or seven partner sides and a periodic
  alternative with four tiles per cell.
  [Review](research/reviews/coherent-rank-eight.md) passed.
  The [one-sided extension](research/lemmas/rank-eight-one-sided-winding.md)
  to partners of rank four with at least six sides and the
  [forced corner tests](research/lemmas/rank-eight-forced-corners.md)
  passed [independent review](research/reviews/rank-eight-forced.md).
  The remaining rank configurations include rank-three and rank-four
  pentagon cases and hexagon pairs.
* The [shared length draft](research/lemmas/golden-filler-shared-length-gate.md)
  treats the unequal-sided equiangular pentagon branch.
* A separate construction attempt splits vertices in a Penrose rhombus
  tiling. The [first search](research/searches/penrose-vertex-expand.md)
  leaves 5/5 among shapes with at least five sides each. The [reviewed](research/reviews/penrose-vertex-expand.md)
  modulo-four obstruction assumes one fixed new side per species.
  Variable new sides remain open. The
  [isolation draft](research/searches/penrose-vertex-isolation.md)
  forces all five corners of a thin face to meet only thick neighbors
  and rules out the π/5 and π/6 thick angle grids. An additional
  rank-four exclusion uses projection. [Independent review](research/reviews/penrose-vertex-isolation.md)
  confirmed the isolation and rank projection. Ranks one to three remain.
  The [palette draft](research/searches/penrose-vertex-palette.md)
  claims at most three lengths, with orders AAABC and AABAC if three.
  Both orders pass the level-six incidence test.
  [Independent review](research/reviews/penrose-vertex-palette.md)
  confirmed the palette tests.
  The [three-length reduction](research/searches/penrose-vertex-corona.md)
  and [all-real angle test](research/searches/penrose-vertex-lines.md)
  reject 11,080 and 26,848 cases in the two orders.
  [Review](research/reviews/penrose-vertex-corona.md) reproduced every
  contradiction with independent propagation and the same mask generator.
  The [one-length test](research/searches/penrose-vertex-equal.md) and
  [two-length incidence](research/searches/penrose-vertex-two.md)
  [passed review](research/reviews/penrose-vertex-equal.md). Only two
  lengths remain, with 12 of 24 word pairs passing incidence alone.
  The [binary rank-three argument](research/searches/penrose-vertex-binary-rank.md)
  rejects 680 projected cases. [Independent review](research/reviews/penrose-vertex-binary-rank.md)
  confirmed the 12 table inventories and repeated all 680 failures.
  A [Python integer replay](research/reviews/penrose_vertex_binary_rank_exact.py)
  and its [independent review](research/reviews/penrose-binary-pure.md)
  confirmed the rank-three exclusion without NumPy. Keep earlier NumPy
  [lower-rank](research/searches/penrose-vertex-binary-low-rank.md)
  results as reconnaissance under §10. The [exact archive](research/certificates/penrose-vertex-binary-low-rank-exact.zip)
  covers 8,225,430 roots. The [metric report](research/certificates/penrose-vertex-binary-low-rank-metrics.txt)
  records 70 unique representatives after inline checks. Of these 43
  force congruence, 24 fail exact line tests and three have constant
  closure gcds. [Independent archive audit](research/reviews/penrose-binary-archive.md)
  reproduced all 1,009 shard logs byte-for-byte, checked every orbit
  total and independently rejected the last 70 cases. This closes the
  prescribed 430-face expansion conditional on earlier geometric and
  CP-SAT reductions. Reopen only for a changed construction or new audit
  finding.

### Zero-perimeter assignments

The [four-change lemma](research/lemmas/zero-perimeter.md) passed
[independent review](research/reviews/zero-perimeter.md). Restriction
rank on each species is at most two. For d ≥ 5 this yields assignments
supported on each species separately. The span bound of two allows O(R)
exceptional blocks and walks, with O(R) exceptional walk incidences.
It does not bound the number of incidences on exceptional blocks.
Keep d ≥ 5 in the mixed-walk application.

The [mixed-block argument](research/lemmas/zero-perimeter-mixed.md)
passed [review](research/reviews/zero-perimeter-mixed.md). It gives Ω(R²)
mixed blocks and, when all slots are visible, Ω(R²) retained mixed walks.
The [perturbation draft](research/lemmas/zero-perimeter-perturbation.md)
aims at dim U ≤ 2 and d ≤ 4. [First review](research/reviews/zero-perimeter-perturbation.md)
flagged a quantifier gap for parallel lines appearing in a limit tiling.
The revision separates the case of a tileable strip before passing to
limits. [Fresh review](research/reviews/zero-perimeter-revised.md)
confirmed the revised theorem. For a tileable convex pair with neither
singleton tileable, W consists of rational-linear assignments on the
joint rational span of native side lengths closing both polygons in
their given unit directions. Its real dimension is at most four, and
its subspace U annihilating both perimeters has dimension at most two.
The four scalar closure equations give q ≤ 8, improving to q ≤ 7 for
rationally proportional perimeters. The lower-dimensional cases remain
open. [Cyclic moment tests](research/lemmas/cyclic-moment-rank.md),
[reviewed here](research/reviews/cyclic-moment-rank.md), give necessary
conditions at q = 8 and d = 4. They do not force periods for the survivors.

[Winding and blocks](research/lemmas/winding-and-blocks.md) passed
[independent review](research/reviews/winding-and-blocks.md). For a plane
of four-change assignments restricting with rank two on both species,
there is a tiling with fixed handedness per species, trivalent full
vertices, two-corner T junctions, no repeated native corner at a star,
and blocks bounded by twice the number of projective slot evaluations.
Rank-one restrictions remain outside this argument.

### Two-length pentagon–heptagon pilot

The [clipping prototype](research/searches/obtuse_binary_clip.py) row 7
smoke test reached a 120-second time limit without output. No exclusion.
The fallback pass on the 18 sixteen-face systems in the
[axis records](research/certificates/obtuse-binary-axis.jsonl) yielded
[verified periodic examples](research/lemmas/obtuse-binary-closure.md)
on rows 7 and 45. The [independent verifier](research/reviews/obtuse_binary_closure.py)
confirmed the two metrics. [Review](research/reviews/obtuse-binary-closure.md)
also confirms uniqueness up to isometry and a primitive 16-face translation
cell on row 45. Row 7 rigidity is open. Neither whole pattern is excluded.
[Drawing data](research/certificates/obtuse-binary-closure-drawings.json)
supports atlas entries `obtuse-binary-00101-0010111` and
`obtuse-binary-00001-0001011`.

### A2 construction

[Both junction ends](research/searches/a2-junction.md) permits either
or both cuts at junctions, all pairings and variable receiver counts.
On order nine the [search](research/searches/a2_junction.py) rejects
661 unequal-word 5/5 and 11,515 5/6 inputs for h=5…10, angles >60°,
no supplements. Three supplementary rows add 478 tests with possible
overlap. All 36 arc survivors fail simultaneous stars in the
[trees](research/certificates/a2-junction.json). [Independent review](research/reviews/a2-junction.md)
confirmed the finite model and reproduced the rejection trees. For
[coincident cuts](research/searches/a2-coincident.md), grids h=6,7 give
222 and 6,417 angle pairs, with 0 and 60 survivors of arc propagation.
All 60 fail simultaneous constraints in the
[trees](research/certificates/a2-coincident.json). One order-seven
incidence has a [six-face obstruction](research/reviews/a2_coincident_core_check.py)
over real angles. [Independent review](research/reviews/a2-coincident.md) confirmed
the six-face argument and both grid replays. The
[incidence-first pilots](research/searches/a2-incidence-learning.md)
rejected 256 proposals including 100 with angles above 45° and supplements
allowed. Order nine reached a solver limit. [Independent review](research/reviews/a2-incidence-learning.md)
confirmed the sharpness of 60° for the six-face projection. Reopen for a recurrent neighborhood
exclusion or an independently realized metric scaffold.

### Equiangular pentagon and 36° grid partners

[Boundary parity](research/lemmas/golden-filler-parity.md) and
[chain argument](research/lemmas/golden-filler-chains.md) passed
[review](research/reviews/golden-filler.md). The first excludes partners
with an acute angle and at least seven sides except for the heptagon
2,3,4⁵ (units of 36°). The second gives a periodic alternative in that
case if the pentagon is regular and a whole-edge tiling exists.
[Partial contacts](research/lemmas/golden-filler-partial.md) passed
[review](research/reviews/golden-filler-partial.md). The corrected
[search](research/searches/filler_probe.py) leaves two metrics at j=2,3.
[Six-face cells](research/certificates/golden-filler-cells.json) appear
in the atlas as `golden-filler-2` and `golden-filler-3`. [Independent verification](research/reviews/golden-filler-realization.md)
confirmed both realizations by disjoint interiors and area. For nonregular
pentagons, [two periodic deformations](research/reviews/golden-filler-deformation.md)
and their [drawing geometry](research/certificates/golden-filler-deformed.json)
passed [review](research/reviews/golden-filler-gate.md), as did the
shared-length argument. There are 64 nonregular registrations per origin
among 1,000 tested, with possible equivalences. Atlas IDs are
`golden-filler-deformed-2` and `golden-filler-deformed-3`.
The [short-carrier lemma](research/lemmas/golden-filler-short-carriers.md)
gives at most three native sides per bank and finitely many relative
poses. [Review](research/reviews/golden-filler-short-carriers.md) passed
and proposes a stronger bound of two. The [corona replay](research/searches/golden-filler-corona-replay.md)
tests 20 one-dimensional systems, keeping four known controls. It
rejects 511 open intervals and 436 isolated cut appearances, with 39
distinct points locally supported across all four bases. [Independent review](research/reviews/golden-filler-corona.md)
checks these tests. Do not rely on the ancillary claim excluding
a divided heptagon side next to the 72° endpoint. The replay does
not use it. The [extension test](research/searches/golden-filler-corona-extension.md)
reports 25 exclusions among the 26 additional points on ten nonregular
lines. The last has a [six-tile repeat](research/certificates/golden-filler-short-side-3.json)
with ID `golden-filler-short-side-3`. The independent check confirmed 25 exclusions and the repeat.
[Review](research/reviews/golden-filler-corona-extension.md) confirmed
the corrected counts. Duplicated appearances of the two controls count
once per base, giving 13 and 15 distinct metrics including those controls.
The [full metric cone of this motif](research/searches/golden-filler-short-motif-family.md)
passed [review](research/reviews/golden-filler-short-motif-family.md).
[Heptagon chains](research/lemmas/golden-filler-three-run-q-chains.md)
give a periodic alternative for three shared heptagon slots,
for whole-edge realizations with up to five shared heptagon slots,
and in some further cases. [Review](research/reviews/golden-filler-three-run-q-chains.md)
passed. The [equal-tip dimer case](research/lemmas/golden-filler-equal-tip-dimers.md)
at distance three [passed review](research/reviews/golden-filler-equal-tip-dimers.md)
under the whole-edge hypothesis. Other unresolved cases include distances
one and two with six or seven shared slots and essential partial contacts.

### Angular variation

The [spin bound](research/lemmas/angular-spin-budget.md) passed
[independent review](research/reviews/angular-spin-budget.md).
[Dissection rigidity](research/lemmas/angular-dissection-rigidity.md)
and the [contact period criterion](research/lemmas/angular-contact-period.md)
passed [review](research/reviews/angular-dissection-contact.md).
The latter supplies a lattice alternative for
strictly obtuse pentagon–heptagon pairs when compatible side-length
variations distinguish at least three classes.
The [formal contact extension](research/lemmas/obtuse-formal-contact.md)
and [row 55 zigzag](research/lemmas/obtuse-55-zigzag.md) passed
[review](research/reviews/obtuse-formal-contact.md).
The [dimer argument](research/lemmas/obtuse-55-dimer.md) gives a
periodic alternative for row 55, using a strip or six checked quotients
and a 192-variable model. [Review](research/reviews/obtuse-55-dimer.md)
checked all six gluings. The [flow pilot](research/searches/obtuse_binary_flow.py)
adds contact connectivity to signed-star frequency searches on the 57
remaining rows. The original [flow search](research/lemmas/obtuse-binary-flow.md)
and [first review](research/reviews/obtuse-binary-flow.md) missed the
offset of a pentagon reflection axis. Discard the first-pass results.
[Independent review of the correction](research/reviews/obtuse-binary-flow-fixed.md)
replayed rows 13, 14, 16 and 53, relying on Z3 without an independent
UNSAT proof trace. Rows 22, 34 and 35 use the formal contact theorem
directly. The corrected pass leaves 50 rows, comprising 23 feasible
relaxations and 27 solver stops. Feasibility does not give a tiling.

### Partner size and angular data

The [uniform partner bound](research/lemmas/uniform-partner-bound.md)
and [finite angular signatures](research/lemmas/finite-angular-signatures.md)
passed [size review](research/reviews/uniform-partner-bound.md)
and [signature review](research/reviews/finite-angular-signatures.md).
The partner bound holds when the fixed shape cannot tile alone. Applying
it to every aperiodic pair uses Rao’s pentagon classification as an
external assumption. The signature result gives a finite list for
whole-edge witnesses. For unrestricted witnesses a degree bound alone
does not bound rational relation coefficients. The
[semidecision draft](research/lemmas/impossibility-semidecision.md)
passed [review](research/reviews/impossibility-semidecision.md).
The existential argument avoids the classification dependency through
an unused heptagon. The [finite tileability theorem](research/lemmas/finite-tileability-relations.md)
also [passed review](research/reviews/finite-tileability-relations.md).
For fixed side counts, tileability is described by finitely many
systems of angle and length equations. The proof gives no computable
cutoff for the length equations. [Finite port graphs](research/reviews/finite-port-periods.md)
recognize periods without a universal graph-size bound. The procedure
has not been run to termination and gives no decision on the target.

### Fixed number of shapes and forcing a period

The [literature comparison](research/literature/fixed-cardinality-2026-12-18.md)
distinguishes optional use from requiring every shape to occur. For
algebraic vertices there is a separate proposed decision procedure
for each fixed number of shapes, without a uniform construction of
the procedures. The [translation-only variant](research/literature/fixed-cardinality-translations-2026-12-18.md)
passed [review](research/reviews/fixed-cardinality.md) under optional
use and algebraic inputs. Neither question is the target here.
[Finite-bank purification](research/reviews/finite-bank-purification.md)
implies that if there is no periodic alternative one can choose a tiling
with only finite banks. This gives no common bound on their lengths.
The [straight-run strengthening](research/lemmas/straight-run-purification.md)
passed [review](research/reviews/straight-run-purification.md).
The [half-plane draft](research/lemmas/half-plane-collars.md) now
requires a tiled half-plane in statement 2. The [revised claim](research/reviews/half-plane-collars-revised.md) passed review. A common bound on the number
of vertical completions for arbitrarily deep bands would force a period.
The [closed side groups argument](research/lemmas/closed-side-groups.md)
passed [review](research/reviews/closed-side-groups.md). It requires
colors to agree across contacts and every
color present on a tile to give a noncollinear closed vector sum.
[Uniform collapse](research/lemmas/closed-side-collapse.md) and
[hexagon stripes](research/lemmas/closed-side-hexagon-stripes.md)
passed [review](research/reviews/closed-side-collapse.md).
A periodic color field alone does not force a periodic tiling.
The [same-order, equal-spread lift](research/lemmas/closed-side-stripe-lift.md)
passed [review](research/reviews/closed-side-stripe-lift.md). Two
different encodings used Z3 4.16.0 for the branching exclusion. No
independent UNSAT proof trace. Opposite orders, factor-two spreads and
arbitrary hexagons remain open.

### Substitution and contact constraints

The [area multiplier](research/lemmas/substitution-angle-field.md)
and [linear multiplier](research/lemmas/substitution-linear-angle-field.md)
restrictions for primitive substitutions passed
[review](research/reviews/substitution-angle-field.md), including 67
rational-angle exclusions in the small two-size census. The
[similar-pentagon dissection theorem](research/lemmas/similar-pentagon-rational-angles.md)
passed [fresh review](research/reviews/similar-pentagon-revised.md)
after repair of an angle-counting step. Its substitution corollary
concerns the one-child irrational-area case.
The [three-edge path argument](research/lemmas/closed-side-three-edge-paths.md)
gives a periodic alternative for equal spreads when short monochromatic
paths are excluded. It and the [short-path tests](research/lemmas/closed-side-short-path-tests.md)
passed [review](research/reviews/closed-side-paths.md). Opposite orders
with persistent short paths remain open.

### Wang encodings and pentagon fans

[Fixed-role binary fans](research/searches/fan-wang.md) passed
[independent review](research/reviews/fan-wang.md). For triangular,
square and honeycomb incidences the prescribed sector model admits a
periodic alternative whenever it tiles. The [Cairo extension](research/searches/fan-cairo.md)
allows the two right angles to exchange roles. It tests 8,280 length
patterns. [Independent review](research/reviews/fan-cairo.md)
confirmed 6,818 failures and 1,462 periodic alternatives. Partial
contacts disrupt the square-grid reduction.
The [six-child dissection](research/lemmas/wheel-pair.md) passed
[review](research/reviews/wheel-pair.md). The [seven-child draft](research/lemmas/ear-pair.md)
passed [review](research/reviews/ear-pair.md). The [mixed extension](research/lemmas/mixed-return.md)
claims eight or more children in each image for a pentagon and an
n-gon with n ≥ 6 when each image uses both shapes and no singleton has
the specified periodic escape. [Review](research/reviews/mixed-return.md)
confirmed the claim under its solver assumptions.
Six [Cairo ring representatives](research/certificates/cairo-ring-drawings.json)
passed [independent review](research/reviews/cairo-rings.md), covering
the six residual targets of the [two shared arm analysis](research/lemmas/cairo-ring.md).
Atlas IDs are `cairo-ring-239`, `cairo-ring-575`, `cairo-ring-759`,
`cairo-ring-906`, `cairo-ring-46` and `cairo-ring-49`. All 13 new
entries passed the atlas regression and offline link checks. No site
publication. The [three- and four-arm proof](research/lemmas/cairo-dense.md)
passed [review](research/reviews/cairo-dense.md). The independent
checker found the same 11 orbits, 324 subspaces, 142 periodic carriers
and 224 rejected chambers. The [repeated-arm argument](research/lemmas/cairo-repeated.md)
uses 14 [additional atlas representatives](research/certificates/cairo-repeated-drawings.json)
covering 125 chambers and excludes eight more by local tests. [Independent replay](research/reviews/cairo-repeated.md)
confirmed all 133 final domains, including the 14 exact drawing
motifs. Together with the reductions these give the
[combined two-angle theorem](research/lemmas/two-angle-pentagon-pairs.md).
The [final dependency audit](research/reviews/two-angle-pentagons-final.md)
and [independent checker](research/reviews/two-angle-pentagons-final.py)
confirmed the doubly periodic alternative whenever such a pair tiles. Atlas build and all three regression suites passed
with 712 tilings and 32 experiments. All 27 new entries have checked
offline proof links.

### Angle sums by species

[Mixed angle sums](research/lemmas/species-angle-intersection.md)
passed [review](research/reviews/species-angle-intersection.md).
In a tileable pair with neither singleton tileable, mixed points where
one species contributes less than π have positive density. In particular
the groups generated by the species' angles and π must intersect beyond
the integer multiples of π.
The [interface turn constraints](research/lemmas/species-interface-turns.md)
passed [independent review](research/reviews/species-interface-turns.md).

### Partner angles and three-angle pentagons

The [lone-corner theorem](research/lemmas/species-lone-corners.md)
passed [review](research/reviews/species-lone-corners.md).
When a tiling needs both shapes, at least ⌈(3n−20)/7⌉ native slots
of an n-sided partner have angles in the other shape's angle group.
For half-integer mixed totals and native angles above π/4 it excludes
n ≥ 8. The n = 7 equality case remains open.

The [three-angle inventory](research/lemmas/three-angle-pentagon-star-inventory.md)
separates unequal multiplicities (95 rational triples) from equal ones
(31 rational segments before purification). Transfer requires fixed
indexed cyclic words. The [exact inventory](research/searches/three-angle-pentagon-star-inventory.py)
passed [review](research/reviews/three-angle-pentagon-star-inventory.md).
Eight continuous equal-multiplicity segments survive the first filters.
[Bounded banks](research/lemmas/three-angle-pentagon-bounded-banks.md)
passed [review](research/reviews/three-angle-pentagon-bounded-banks.md),
including bidirectional transfer for exact short-sum signatures.
The [exceptional word](research/lemmas/double-acute-bank-cancellation.md)
with two adjacent 60° corners permits cancellation down to six
entries per side even on arbitrarily long banks. [Review](research/reviews/double-acute-bank-cancellation.md)
passed. The [area test](research/lemmas/three-angle-bank-area-test.md)
also [passed review](research/reviews/three-angle-bank-area-test.md).
The [transverse-equation draft](research/lemmas/three-angle-right-bank-transverse-equations.md)
adds restrictions on a two-side bank at a right-angle junction.
[Review](research/reviews/three-angle-right-transverse.md) passed.
The [unequal-bank estimates](research/lemmas/three-angle-unequal-banks.md)
passed [review](research/reviews/three-angle-unequal-banks.md).
[Case 6](research/lemmas/three-angle-case-six.md) and
[case 5](research/lemmas/three-angle-case-five.md) have exceptional
low-dimensional subspaces. The [tip propagation argument](research/lemmas/three-angle-tip-propagation.md)
for cases 0 and 2 [passed review](research/reviews/three-angle-tip-propagation.md). The [weighted host deficit](research/lemmas/three-angle-right-alpha-host-deficit.md)
and [single-alias exclusions](research/lemmas/three-angle-right-single-alias-01202.md)
passed [review](research/reviews/three-angle-right-alias.md).
For unequal multiplicities the [whole-edge argument](research/lemmas/three-angle-whole.md)
addresses 26 word pairs, 18 without possible T junctions. The other
eight need separate consideration when partial contacts are essential.
[Independent review](research/reviews/three-angle-whole.md) checked
all 1,865 roots and confirmed the whole-edge alternative.

The [three-neighbor result](research/lemmas/three-forced-neighbors.md)
gives a periodic alternative for three fixed indexed same-species
neighbor placements outside a zero-density set.
[Independent review](research/reviews/three-forced-neighbors.md) passed.

### Joint angular rank of pentagons

The [rank-seven argument](research/lemmas/pentagon-angle-rank-seven.md)
gives a lattice alternative at equality and an upper bound of seven
if neither pentagon tiles alone. The [rank-six note](research/lemmas/pentagon-angle-rank-six-mixed.md)
treats a restricted mixed case. Both [passed review](research/reviews/pentagon-angle-rank-seven.md).
The [higher-rank bound](research/lemmas/high-angular-rank-pairs.md)
and [eleven-corner equality case](research/lemmas/angular-rank-seven-eleven.md)
also [passed review](research/reviews/high-angular-rank-pairs.md).
The latter gives three triples and a supplementary pair. The
[extremal synthesis](research/lemmas/angular-rank-extremal-summary.md)
passed [review](research/reviews/angular-rank-extremal-summary.md),
including [all eleven-corner cases](research/reviews/angular-rank-seven-eleven.md).
For genuine convex m- and n-gons with m,n ≥ 5 admitting a tiling and
neither singleton tileable, the joint rational angle rank is at most
⌊(m+n)/2⌋ + 2. Equality requires m+n ∈ {10,11,12} and implies a doubly
periodic alternative with at most eight tiles per translation cell.
No attainment claim. Lower ranks remain open.

### Three-angle follow-up

The [case 5 completion](research/lemmas/three-angle-case-five-complete.md)
passed [independent review](research/reviews/three-angle-case-five-complete.md).
Its 61-term bound and the other cases give a uniform cutoff of 75 in
the [three-angle synthesis](research/lemmas/three-angle-pentagon-finite-reduction.md).
[Review](research/reviews/three-angle-pentagon-finite-reduction.md)
accepts this finite reduction with the imported singleton theorem.
The finite samples still need classification.

The [case 5 propagation](research/lemmas/three-angle-case-five-propagation.md)
and [case 6 body test](research/lemmas/three-angle-case-six-body.md)
reduce exceptional sets to dimension at most three and two respectively.
[Case 6 completion](research/lemmas/three-angle-case-six-complete.md)
passed [review](research/reviews/three-angle-case-six-complete.md),
including an independent contact test at all 522 points. The resulting
75-term cutoff applies to all positive metrics in this case.
The [right-angle flow](research/searches/three-angle-right-oriented-flow.md)
initially selected incorrect slots for two profiles. The independent
model initially omitted repeated occurrences. Discard both early runs.
The [corrected independent model](research/reviews/three-angle-right-oriented-flow.md)
rejects all 60 single-equality cases. At two equalities 426 fail and
124 pass the relaxation. Both implementations agree on all 529
conclusive common decisions. The 124 signatures still need geometric
realization or elimination. Both use Z3.
The [continuous test](research/searches/three-angle-right-continuous-flow.md)
is preliminary. Do not count solver cancellations as exclusions.
A [four-tile periodic cell](research/lemmas/three-angle-right-glide-strips.md)
is in the atlas as `right-pentagon-mixed-glide-strips`. [Independent review](research/reviews/three-angle-right-glide-strips.md)
confirmed the periodic example and reconciled the provisional counts.
Among 124 signatures, 15 closure exclusions and 37 singleton escapes
overlap in six, leaving 78 signatures. Of these nine pass the relaxation,
64 are unknown, three reached limits and two hit solver errors.
Atlas checks now cover all 28 entries and their offline proof links.

The [body review](research/reviews/three-angle-body.md) identified
an omitted case 5 fan and a sign error in the case 6 projection.
A [fresh review](research/reviews/three-angle-body-revised.md)
confirmed the revised arguments. Both checkers processed 130 rows
and found no survivors of the auxiliary rank test.

### Supplementary pairs at angular rank six

[Separated labels](research/lemmas/rank-six-separated-supplementary.md)
and [adjacent labels](research/lemmas/rank-six-adjacent-supplementary.md)
give a periodic alternative for the disjoint half-weight branch with
four mixed rows. The [first review](research/reviews/rank-six-supplementary.md)
identified a double seam. The [revised proof](research/reviews/rank-six-supplementary-revised.md)
uses a sheet change on the X seam to obtain the required link parity.
Overlapping rows and pure support cases remain open.

### Effective side relations

[Short-rank draft](research/lemmas/effective-short-rank.md),
[initial review](research/reviews/effective-short-rank-metric.md).
The corrected denominator and [short sign cutoff](research/lemmas/short-sign-cutoff.md)
passed [independent review](research/reviews/short-sign-cutoff.md). The argument for the effective
dimension bound imports the singleton classification.

In the right-angle families the [reduced closure sweep](research/searches/three-angle-right-reduced-closure.md)
reports 30 further solver exclusions and 48 remaining signatures.
The [crossed annulus](research/lemmas/three-angle-right-crossed-annulus.md)
gives a periodic alternative on a subfamily of one signature.
[Independent review](research/reviews/three-angle-right-reduced.md)
checked the mixed annulus and reduced closure logic. The 30 exclusions
rely on solver decisions without standalone traces. The [univariate follow-up](research/searches/three-angle-right-univariate.md)
reports four more exclusions and an isolated-angle solution of the
relaxation. [Review](research/reviews/three-angle-right-univariate.md)
confirmed all four additional exclusions. The 44 surviving rank-two
signatures have not been classified for plane tilability.
One [isolated metric](research/searches/three-angle-right-isolated-corona.md)
admits an eight-tile repeat. The atlas entry `right-pentagon-isolated-angle`
and all 29 earlier entries have offline proof links. [Independent reconstruction](research/reviews/three-angle-right-isolated.md)
confirmed the eight-tile example. The [area-support test](research/searches/three-angle-right-support-area.md)
[passed review](research/reviews/three-angle-right-support-area.md)
without excluding additional signatures.
The atlas now includes `right-pentagon-mixed-crossed-annulus` and
the corresponding offline proof. All three atlas tests passed.
A [cycle argument](research/lemmas/bank-cycle-drift.md) can handle long
banks if projected cycle increments have one common direction and bounded
scale ratios. [Section packing](research/lemmas/bank-section-packing.md)
uses a separate condition and [passed review](research/reviews/bank-section-packing.md).

### Pentagon contact paths

[Strip transfer](research/lemmas/bank-strip-transfer.md) and the
[three-shared-length cutoff](research/lemmas/pentagon-three-shared-cutoff.md)
passed [strip](research/reviews/bank-strip-transfer.md) and
[cutoff](research/reviews/pentagon-three-shared-cutoff.md) review.
The latter gives a 160-incidence cutoff for five distinct lengths
per pentagon, three shared, formal rank seven at the cutoff and no
consecutive supplementary corners. It does not decide the samples.

### Further formal length reductions

The [common flanks argument](research/lemmas/pentagon-common-flanks-cutoff.md)
passed [review](research/reviews/pentagon-common-flanks-cutoff.md)
after a sign correction. [Two shared lengths plus a relation](research/lemmas/pentagon-extra-metric.md)
has six remaining signed exceptions in the 8,538-case test.
[Independent checker](research/reviews/pentagon-extra-metric-check.py).
The [flank swap](research/lemmas/pentagon-flank-swap.md) passed
review. Subsequent [two-shared cutoff](research/lemmas/pentagon-two-shared-cutoff.md)
arguments cover the six exceptions, giving a 50,000-incidence cutoff
for one additional mixed short relation. Other rank-seven families
remain open.

### Crown propagation

The [directed center test](research/lemmas/directed-corona-centers.md)
and [subset paths](research/lemmas/corona-subset-paths.md) passed
[review](research/reviews/directed-corona-centers.md).
The first right-angle crown computation omitted transverse blocks as
possible third rays. Discard its conclusions. After repair the isolated
eight-tile control and all five tested profile 00 signatures survive.
[Review](research/reviews/three-angle-right-crowns.md) confirmed
both control tests and the local tables. The corrected sweep left
32 feasible relaxations and 12 timeouts, no exclusions.
The [XABDC test](research/lemmas/pentagon-flank-depth.md)
passed [independent review](research/reviews/pentagon-flank-depth.md)
under its short-relation assumptions and Z3 dependency.
[YCABD](research/lemmas/pentagon-complement-cycle.md) passed
[review](research/reviews/pentagon-complement-cycle.md) under the
short permutation hypothesis. The cutoff is computable but unevaluated.

### Five distinct lengths

[Overlap synthesis](research/lemmas/pentagon-five-distinct-overlaps.md)
and [corner parity](research/lemmas/pentagon-corner-parity.md) passed
[synthesis review](research/reviews/pentagon-five-distinct-overlaps.md)
and [parity review](research/reviews/pentagon-corner-parity.md). Under the short permutation assumptions the remaining flexible
order is AXBCD / XCABD with zero or singleton discrepancy. No finite
signature classification follows automatically.

### Continuous right-angle packing

[One-ring packing](research/searches/three-angle-right-symbolic-packing.md)
accepted both periodic controls. At (cos b,sin b) = (3/5,4/5) all 44
signatures passed packing alone. Mixed flow rejected 14, none due to
packing alone. The continuous search has 21 feasible relaxations and
23 inconclusive outcomes. The [rotation-order test](research/lemmas/right-corona-rotation-order.md)
requires a forced walk. [Review](research/reviews/three-angle-right-symbolic-packing.md)
confirmed the two controls and scope. No independent SAT certificates.

The [private triple heading test](research/lemmas/private-triple-heading-period.md)
and [overhang extension](research/lemmas/private-triple-heading-overhang.md)
passed [heading](research/reviews/private-triple-heading-period.md)
and [overhang](research/reviews/private-triple-heading-overhang.md) reviews.
[Contact connectivity](research/lemmas/heading-contact-connectivity.md)
also [passed review](research/reviews/heading-contact-connectivity.md)
and removes one direction condition. Arbitrary contacts remain open.

### Shared slot headings

The [two-species heading argument](research/lemmas/heading-two-species.md)
permits specified shared side positions under a common frame condition.
Its triangle-strip extension [passed review](research/reviews/heading-two-species.md).
The [singleton discrepancy cutoff](research/lemmas/pentagon-singleton-rays.md)
[passed review](research/reviews/pentagon-singleton-rays.md) for all
six masks. A [modular extension](research/lemmas/pentagon-modular-gains.md)
addresses some zero discrepancy cases and [passed review](research/reviews/pentagon-modular-gains.md).
The [row shift result](research/lemmas/heading-species-row-shifts.md)
[passed review](research/reviews/heading-species-row-shifts.md) with
its short angle nonresonance hypothesis. The [midpoint variant](research/lemmas/heading-species-midpoints.md)
uses relative displacements and [passed review](research/reviews/heading-species-midpoints.md).
The [exact seam turn](research/lemmas/heading-exact-seam-turn.md)
also [passed review](research/reviews/heading-exact-seam-turn.md).
One fixed slot is treated in [a separate argument](research/lemmas/heading-one-fixed-slot.md).
The tests do not handle all degenerate displacements. The
[heading-weighted census](research/searches/right-heading-moments.md)
is a necessary test for mixed periodic witnesses at irrational angle
parameters. [Review](research/reviews/right-heading-moments.md) found
no decisive disagreements. It produced no new exclusions in the sweep.

### Symbolic resection

A [finite-radius conversion of independent product words](research/lemmas/local-product-resection-periodic-escape.md)
has a doubly periodic alternative whenever it tiles.
[Review](research/reviews/local-product-resection-periodic-escape.md)
passed. The [coupled torus extension](research/lemmas/coupled-torus-resection-periodic-escape.md)
[passed review](research/reviews/coupled-torus-resection-periodic-escape.md).
A separate [half-phase transfer](research/searches/golden-half-phase-transfer.md)
[passed review](research/reviews/golden-half-phase-transfer.md)
with all 187 radius-32 branches excluded by singleton escapes.

### Paired rows and source geometry

The [repaired transverse cut](research/lemmas/heading-transverse-columns.md)
[passed review](research/reviews/heading-transverse-columns.md).
[Aligned transport](research/lemmas/heading-aligned-transport.md) also
[passed review](research/reviews/heading-aligned-transport.md).
The [identical-cap argument](research/lemmas/heading-identical-cap.md)
[passed review](research/reviews/heading-identical-cap.md).
The remaining geometric degeneracies require
control of how species can vary along a row.

[Crossing original hexagon seams](research/searches/golden-seam-trimers.md)
is obstructed for dimers, with 38,025 candidate trimer partitions
rejected in each of two phases. [Independent review](research/reviews/golden-seam-trimers.md)
passed. The [opposite-cut hexagon result](research/lemmas/opposite-cut-axis-swap.md)
[passed review](research/reviews/opposite-cut-axis-swap.md) for disjoint
axial and slanted length pools. The sweep pruned 6,206 patterns and
found periodic alternatives for 22,418 survivors. Overlapping pools
need separate analysis.

### Opposite cuts with overlapping lengths

The [mixed contact filter](research/lemmas/opposite-cut-mixed-contact-filter.md)
passed [review](research/reviews/opposite-cut-mixed-contact-filter.md)
after the original disjoint control was correctly identified. In the
[overlap example](research/certificates/opposite-cut-overlapping-lengths.json)
the four-tile translation cell has area 280. [Independent edge cancellation](research/reviews/opposite-cut-overlapping-lengths.py)
confirmed the repeat. A [hexagonal labeling reduction](research/lemmas/opposite-cut-symbolic-hexagonal-reduction.md)
[passed review](research/reviews/opposite-cut-symbolic-hexagonal-reduction.md).
A [second example](research/certificates/opposite-cut-singleton-wheel.json)
uses only one of the two species. Atlas IDs `opposite-cut-overlapping-lengths`
and `opposite-cut-singleton-wheel` bring the catalog to 717 tilings and
32 experiments. All 32 additions have offline proofs.

For the separate heading arguments, see the [heading synthesis](research/lemmas/heading-array-summary.md).
The [repaired balanced projection](research/reviews/heading-balanced-revised.md)
passed review. The common frame and indexed contact hypotheses still
restrict the scope.

### Opposite cuts and marked corners

The [row theorem](research/lemmas/opposite-cut-rows.md) proves a
doubly periodic alternative with at most twelve tiles per cell for
opposite-cut rectangle pairs, without disjoint length pools.
[Independent review](research/reviews/opposite-cut-rows.md) and an
[alternate solver](research/reviews/opposite-cut-rows-check.py)
confirmed the mixed cases. Of 1,532 systems, 1,524 have small tori,
and eight fail a 5 × 5 patch. The review also covers opposite parallelogram
cuts with a shared marked exterior angle α if π−2α is absent among
all twelve slots. [Unequal angles](research/lemmas/opposite-cut-unequal-marked-angles.md)
[passed initial review](research/reviews/opposite-cut-unequal-marked-angles.md).
The [uniform-row test](research/lemmas/opposite-cut-unequal-uniform.md)
[passed review](research/reviews/opposite-cut-unequal-uniform.md).

The [odd](research/lemmas/heading-central-odd.md) and
[even](research/lemmas/heading-central-even.md) central heading cases
[passed review](research/reviews/heading-central.md). The
[mixed column argument](research/lemmas/heading-mixed-j-columns.md)
also [passed review](research/reviews/heading-mixed-j-columns.md).

### Hexagons with a common marked angle

For hexagons with opposite marked corners of common angle and at
most one mark per trivalent vertex (in particular, opposite right
angles), the [mixed row proof](research/lemmas/opposite-mark-mixed.md)
[passed review](research/reviews/opposite-mark-mixed.md). Of 7,673,902
residual tables, ten fail even a 5 × 5 patch and the rest have small
periods. The [unequal uniform-row review](research/reviews/opposite-cut-unequal-uniform.md)
confirms the separate 8-tile alternative in its stated scope.
[Angular normalization](research/lemmas/opposite-cut-unequal-angular-grid.md)
and [exact traversal](research/searches/opposite-cut-unequal-angular-flats.py)
give 40,564 angle patterns for the unequal mixed case.

### Unequal opposite cuts and fixed midpoints

For two parallelograms each truncated at opposite corners, with
distinct uncut exterior angles both at least π/2, the
[mixed-row result](research/lemmas/opposite-cut-unequal-mixed.md)
and uniform-row test give a doubly periodic alternative with at most
eight tiles per cell whenever tileable. The
[retained run](research/searches/opposite-cut-unequal-mixed.stdout)
covered all 189,407,730 surviving table and signature pairs on 6,344
length tables. These are formal tests, not separate realized tilings.
[Independent review](research/reviews/opposite-cut-unequal-mixed.md)
checked the source and retained output without a second full replay.

The [anchored columns](research/reviews/heading-anchored-j-columns.md),
[straight midpoints](research/reviews/heading-straight-midpoints.md)
and [switch argument](research/reviews/heading-switch-determination.md)
passed review under their stated contact and frame hypotheses. For
coincident midpoints the [mask checkpoint](research/searches/heading-affine-checkpoint.md)
reports 3,588 abstract pairs surviving through open width nine in
earlier reconnaissance. No realizability or exclusion follows.

## Earlier restart brief · 18 December 2026

**Unresolved.** No sweep is running. The published research is at
`6c43c8e`, renamed [The Zweistein Project](https://zweistein.arivibes.com/)
at `8ab498a`. The two leads below are **unverified**. They change no
classification or dashboard claim. Read the [problem](research-problem.md)
and [protocol](research-protocol.md), then the checkpoint directly below.
The root coordinates fresh investigators and independent checks. Keep
the dashboard under its designated editor. The [priority audit](research/literature/2026-12-18-one-period-priority.md)
is complete for present purposes. Make no priority claim.

### 1. Restart the two-length pentagon–heptagon pilot

For strictly obtuse pairs, the [reviewed index](research/lemmas/obtuse-binary-axis.md)
has 70 shared-label patterns, numbered from zero. Skip 0–6, 33, 36, 40,
41 and 51. The [clipping prototype](research/searches/obtuse_binary_clip.py)
stopped during row **7** (`00101 / 0010111`). No clip output survived.
All **58** remain open. The [older axis records](research/certificates/obtuse-binary-axis.jsonl)
are independent bounded searches. Preserve them.

First inspect the simplex cuts, equality cases, coverage masks and the
eight-change filter. Compare pruning against small known cases before
trusting an exclusion. Run this one-row smoke test from the repository
root with assertions enabled. It writes no certificate.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
import sys
sys.path.insert(0, "research/searches")
import obtuse_binary_clip as clip
row = clip.A.domain()[7]
assert row == (7, ["00101", "0010111"])
result = clip.job(row)
print(result["status"], result["counts"], len(result["pending"]), len(result["quotients"]))
PY
```

If justified, run the pilot with `--write` first. The same command resumes
by skipping indices already saved in `research/certificates/obtuse-binary-clip.jsonl`.
Without the flag it recomputes and compares against a complete file.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_clip.py --write
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_clip.py
```

The driver uses four workers. A saved row can still have a budget stop
or pending paths. Use a fresh output name after changing limits or logic.
The clipping step checks a 10,000-visit threshold and inherited searches
have their own limits. Require independent replay and a completeness
argument for exclusions. Check actual polygon closure for formal gluings.
If pruning stalls, examine the 18 sixteen-face systems in the earlier
axis run instead of repeating longer prefixes.

### 2. Try to falsify the zero-perimeter argument

Keep joint rational length rank **q** separate from the real dimension
**d** of the [closed length assignments W](research/lemmas/periodic-area-pencil.md).
The reviewed bound is q ≤ 8 when neither shape tiles alone. The new
question is whether a tileable pair needing both shapes can have d ≥ 5.
[Even one bounded-block tiling](research/lemmas/bank-basis-endpoints.md#passing-to-bounded-blocks)
would rule that out. Proving d ≤ 4 would close this approach only.

* Inside W let U impose zero sum of assigned side values on each
  prototype. If d ≥ 5 then dim U ≥ 3. Test the claim that every active
  prototype has at least four cyclic sign changes after deleting zeros.
  For one species also kill its two moments against cos(2θ) and sin(2θ),
  with θ the side direction. Try separating the signs by a trigonometric
  polynomial of degree two to force at least six changes if still active.
  Check the density hypotheses of [block sign variation](research/lemmas/block-sign-variation.md).
  The proposed consequence is restriction rank at most two on each
  species, hence nonzero assignments supported on each species alone.
* Next test whether equality in the graph count forces the side
  evaluations in U* around almost every complete block and face walk
  to span at most two dimensions. For a block, try cumulative sums with
  bank signs. For a face, track sign reversals across opposite banks.
  Justify any exceptional-set bound uniformly over assignments, including
  zeros, repeated edges and unbounded seams.
* The missing step is to exclude coexistence of distinct evaluation
  planes. Start with a rank-two pentagon restriction and adjacent
  independent evaluations. Can a mixed block connect the two species
  without violating the face constraints? A small counterexample to
  this inference would be useful. Few exceptional walks alone do not
  control the area they enclose. No proof of this step was saved.

In parallel, keep one fresh construction attempt on the [A2 contact
problem](research/searches/a2-routing.md), allowing changes at both seam
ends. That branch paused before any new search. The separate
[five projected lengths draft](research/lemmas/five-projected-lengths.md)
still needs independent review before use.

## 18 December 2026 checkpoint · What survives

**Unresolved.** There is no verified pair forcing aperiodicity and no
general impossibility proof. Independent reviews in this checkpoint are
separate project agent checks. They do not establish publication priority
or external peer review.

* **General obstruction.** If neither convex polygon tiles alone, every
  tileable pair has [joint rational side-length rank at most eight](research/lemmas/eight-length-rank.md).
  The [sign bound](research/lemmas/block-sign-variation.md) treats partial
  contacts. The [audit](research/reviews/block-sign-and-eight-independent.md)
  checked the unrestricted graph argument. The proposed
  [five-dimensional projection argument](research/lemmas/five-projected-lengths.md)
  is an unreviewed draft. Challenge the face extraction and the reassembly
  of strip ends before relying on it.
* **Strictly obtuse pentagon and heptagon.** For [one](research/lemmas/unit-census.md),
  [three](research/lemmas/obtuse-three-final.md), [four](research/lemmas/obtuse-four.md)
  and [at least five](research/lemmas/unrestricted-obtuse.md) distinct side
  lengths, every tileable pair has a periodic alternative. **Two lengths**
  remain. Of 70 shared-length patterns, [seven](research/lemmas/obtuse-two-short.md)
  and [five more](research/lemmas/obtuse-binary-six.md) are closed.
  Resume at [the 58 remaining patterns](research/lemmas/obtuse-binary-axis.md).
  The bounded prefixes do not exclude unvisited solutions.
* **Other constructions.** The [octagon reduction](research/lemmas/obtuse-octagon.md)
  requires strict obtuseness and at least five lengths. For a compulsory
  decomposition, address changing contacts at both ends of a seam in the
  [A2 routing test](research/searches/a2-routing.md), or allow direction
  changes beyond the [movable Penrose gate](research/searches/penrose-movable-chord-gate.md).
  Recutting only bounded neighborhoods of the unmarked Sphinx cannot work.
  Its [periodic approximants](research/lemmas/sphinx-periodic-approximants.md)
  reproduce those neighborhoods. Additional matching information must be
  enforced by the shapes themselves.

The [dashboard build](atlas/README.md) contains 685 verified arrangements
and 32 experiments. Counts refer to entries, not distinct candidate pairs.
The following dated notes record the course of the search, including earlier
provisional statements superseded by these reviews.

### Rank-nine strategy closed · 18 December

[Block sign variation](research/lemmas/block-sign-variation.md) and
[joint length rank](research/lemmas/eight-length-rank.md) passed
[independent review](research/reviews/block-sign-and-eight-independent.md).
For every plane-tileable pair of convex polygons with neither member
capable of tiling alone, joint rational side-length rank is at most eight.
This covers arbitrary orientations, hands, side counts and partial contacts.
Retire the search for rank-nine examples as a route to the target. The
condition on neither singleton must be proved, not inferred from a failed
bounded search. Prioritize reductions below rank nine, and the role of
shared lengths in compulsory contacts.

### Main-goal reset · 18 December

The [one-period source check](research/literature/2026-12-18-one-period-priority.md)
is closed. No priority claim, outreach or further historical detour. The main
target remains the unrestricted pair or a general impossibility proof.

[Projection review](research/reviews/unit-projection-independent.md) verifies
the four concrete equilateral examples. The [multiple-lift proof](research/lemmas/unit-projection-multiple.md)
has since passed [review](research/reviews/unit-projection-multiple-independent.md).
The later unit census treats ranks eight and nine. [A2 routing](research/searches/a2-routing.md) is a
finite test. [Sliding audit](research/reviews/sphinx-slots-independent.md)
confirms the pentagon singleton exclusions and the periodic escape.
[Gap support draft](research/lemmas/sphinx-gap-supports.md) extends the
sector calculations. The portfolio now includes a global block-incidence
argument, a positive overlapping-cluster search and the equilateral case.

### Sliding pentagons and rank checks · 18 December

[Sliding contact](research/counterexamples/sphinx-sliding-slot.md) gives
a periodic assembly from two pentagons. Its singleton exclusions and the
[off-axis](research/lemmas/sphinx-chiral-hubs.md) and
[multiple-hub](research/lemmas/sphinx-multihub-metric.md) extensions are
being audited. Atlas `sphinx-sliding-slot`, experiment `sliding-contact`.
[Acute review](research/reviews/a2-acute-independent.md) and
[inventory review](research/reviews/unit-planes-independent.md) accept
their stated domains. Test the changed receive counts and remaining low
angle dimensions before reopening the same grid.

### A2 angle grid and equal-sided pairs · 18 December

[A2 seam review](research/reviews/a2-seam-chord-independent.md) accepts
both prior arguments. The [acute change](research/searches/a2-acute.md)
finds 17,809 angle pairs satisfying bare gap conditions on the stated 15°
grid but none pass the order-eight junction tests. Seven physical local
packings for one pair do not extend. Test continuous angles separately.
[Unit seven audit](research/reviews/unit-seven-independent.md) accepts the
seven-row branch. The [inventory extension](research/lemmas/unit-planes.md)
claims a periodic alternative for a positive limiting inventory of rank
at most seven. Low rational angle dimension remains open.

### Dashboard comprehension audit · 18 December

The visual editor and an independent reviewer assessed the desktop and
mobile journeys. The gallery now precedes experiment details, and Back
preserves the position. Results distinguish research consequences from
precedents, including the general method of periodic approximants prior
to the six Sphinx matches. Rebuilt snapshot includes 680 verified tilings,
29 experiments and 129 offline Markdown documents. External primary
papers and code or certificate links are separate from the local snapshot.
[Sphinx signal audit](research/reviews/sphinx-signals-independent.md)
accepts the two restricted sector arguments. [Flat hub draft](research/lemmas/sphinx-flat-hubs.md)
concerns a further geometric case. [A2 contact proof](research/lemmas/a2-chord-contacts.md)
is under independent audit.

### Recuts and a higher-sided partner · 18 December

[Full-neighborhood review](research/reviews/sphinx-approximants-equality-review.md)
accepts eventual equality at each fixed radius and ancestry depth. A
translation-equivariant local transformation of the unmarked hierarchy
therefore cannot force aperiodicity. [Octagon audit](research/reviews/obtuse-octagon-hostile.md)
accepts all four minimum cells and the strictly obtuse five-or-more length
reduction. [Two triangular registrations](research/lemmas/sphinx-dual-registration.md)
and [A2 transfer](research/lemmas/a2-seam-exchange.md) use different models
and need their own checks. The [chord metric data](research/certificates/a2-chord-metrics.json)
include local assemblies, not plane solutions.

### Clean replay and independent recut audit · 18 December

[Missing replays](research/reviews/obtuse-three-replay-supplement.md)
completed successfully, including 829,854 and 4,140,618 visits and the
twelve-face check. The [Sphinx audit](research/reviews/sphinx-approximants-independent.md)
confirms the fixed-radius obstruction with finitely many ancestor levels.
It does not cover nonlocal wires. The stronger neighborhood equality
observation awaits separate review. The [triangular signal proof](research/lemmas/sphinx-sector-subsets.md)
claims a periodic escape with up to 18 lattice sites when only one face
registration orbit is available. The [A2 exchange](research/certificates/a2-seam-exchange.json)
is a separate contact mechanism using a marked source.

### Sources, attribution and Sphinx obstruction · 18 December

[Sources and priority](research/literature/results-priority-2026-12-18.md)
is embedded in the Results page and downloadable there. No priority claim
is made. Classical ingredients and preceding statements are identified by
chapter, separately from the precise claims checked in the repository.
The 1972 article was not read directly. The book exercise relies on prior OCR.
[Periodic Sphinx approximants](research/lemmas/sphinx-periodic-approximants.md)
target any bounded local recut of the unmarked system, by inflating a
two-Sphinx cell whose six vertex stars occur by translation. Independent
audit in progress. Test additional matching information of unbounded
depth and a genuinely enforced source, preserving the five requirements.
[Octagon proof](research/lemmas/obtuse-octagon.md) awaits review.

### All three-length patterns and compulsory clusters · 18 December

[Three-length synthesis](research/lemmas/obtuse-three-final.md) and
[hostile review](research/reviews/obtuse_three_final_audit.md) confirm the sharp
16-face upper bound, with independent checks of all 1,239 palette orbits and
replay of all 45 terminal branches. The earlier order argument was corrected
for 217 and [rechecked without the unsupported assumption](research/searches/obtuse_three_217.py).
The old extension and twelve producer repeats from an inaccessible session
need a clean replay. [Pentagon–octagon draft](research/lemmas/obtuse-octagon.md)
reports 3-, 6-, 9- and 12-face cells for strictly obtuse pairs with at least
five lengths. Review pending.

New priority from Ariel: start with an enforced substitution. Use only convex
pieces with at least five sides each and test independence, compulsory
complementary contacts, recognizable clusters, legality of every cluster
and forced hierarchy. Keep a separate whole-plane existence proof. A fresh
Sphinx resection sweep and literature priority audit are running.

### Binary and multiplier audits · 18 December

[Junction and binary independent review](research/reviews/junction-binary-independent.md)
confirms the four-shape arrangement, the restricted seam repair obstruction,
the new six-face example and the five binary palette proofs. Of the 70
two-length patterns, 58 still require classification. The 63 prefixes are
bounded computations. The Results page includes `#results=junctions`.
Other active investigations are the last three ternary palettes and
a sweep of strictly obtuse pentagon–octagon pairs.

### Three final ternary cases and binary classification · 18 December

[Three-length continuation](research/lemmas/obtuse-three-completion.md)
adds 29 cases, bringing the provisional count to 1,236 of 1,239.
Indices 270,271,272 exceeded branch budgets. Recheck the 29 cases
and attempt an independent completion. [Binary pilot review](research/reviews/obtuse-two-short-independent.md)
confirms seven of 70. [Axis](research/lemmas/obtuse-binary-axis.md)
and [six-face](research/lemmas/obtuse-binary-six.md) proofs claim five
more, pending review. [Changing row densities](research/searches/multiplier-junctions.md)
give a four-shape plane arrangement and a potential obstruction for two
restricted encoding families. One hexagon tiles periodically by itself.
Review in progress.

### Corrected checks and open targets · 18 December

[Unit-star fresh audit](research/reviews/unit-star-rank-fresh-2026-12-18.md)
accepts both size-four exclusions with the zero-row guard fixed.
[Cairo audit](research/reviews/cairo-bank-basis-fresh-2026-12-18.md) checks
the mixed T subcase and the 84-tile exact seam. The rank-four exception is
closed in the stated rank-nine setting. [Three-length balance audit](research/reviews/obtuse-three-balance-independent.md)
confirms 242 additional palettes, hence 1,207 reviewed. A further partial
sweep needs review separately. [Seven-row unit support](research/lemmas/unit-seven.md)
awaits audit. New work also tests changing-density strip assemblies and
binary length palettes.

### Low-length follow-up and bank reviews · 18 December

[Balance extension](research/lemmas/obtuse-three-balance.md) reduces the
three-length tail to 32 cases, including four explicit metric questions.
Fresh review and continuation in progress. [Regular classification audit](research/reviews/rank-regular-independent.md)
confirms the regular-pentagon reduction. A zero-row issue in the secondary
unit-star check was repaired. Fresh review requested for both affected cases.
[Resonant seam](research/searches/cairo-resonant-seam.md) demonstrates an
infinite staggered contact with an 84-face finite window. Do not equate this
packing with plane coverage. Independent audit of the Cairo charge is pending.

### Remaining low-length and high-rank cases · 18 December

[Three-length independent check](research/reviews/obtuse-three-independent.md)
confirms the original 965 palettes and the sextic example. The additional
balance-filtered batches need separate reporting. [Two-length pilot](research/lemmas/obtuse-two-short.md)
covers seven of 70 palettes, excluding the two timed-out probes. The
[regular pentagon extension](research/lemmas/regular-multiple.md) and
[unit star rank](research/lemmas/unit-star-rank.md) are awaiting review.
[Bank basis audit](research/reviews/bank-basis-independent.md) checks two
earlier endpoint arguments. [Cairo extension](research/lemmas/bank-basis-cairo.md)
is a new draft requiring review.

### Three-length checkpoint and completed dashboard · 18 December

[Three lengths](research/lemmas/obtuse-three.md) has replayed 965 of 1,239
palettes and 2,183 quotients. The [tail](research/certificates/obtuse-three-tail.json)
contains 274 **untargeted** palettes, not known exclusions. The partial result
and sextic 16-face example await hostile review. [Independent review](research/reviews/regular-heptagons-independent.md)
accepts the rooted mixed regular cases and the rational-angle equilateral
exclusion. The nonregular irrational equilateral case remains open.

The local atlas has seven interactive Results sections, 668 verified plane
arrangements and 26 experimental records. The oblique-grid failure, period
controls and 12/16 cells are included. Rebuild as in [atlas README](atlas/README.md).
The offline snapshot is static.

### Four-length theorem reviewed · 18 December

[Independent verification](research/reviews/obtuse-four-independent.md)
checks 859,671 angular branches in its own order, all 6,355 palettes and
3,542 quotients. The 12- and 16-face minima both hold. Thus for strictly
obtuse pentagon–heptagon pairs, any remaining aperiodic candidate must
use **at most three** distinct lengths. One, two and three are separate
investigations. No claim follows for other side counts or a right or acute
corner. The dashboard Results page now explains the reviewed bounds.

### Four lengths and larger growth sweep · 18 December

[Four-length result](research/lemmas/obtuse-four.md) has internal coverage of
6,355 palettes with 3,542 quotients and [12](research/certificates/obtuse-four-motif.json)
and [16](research/certificates/obtuse-four-cubic.json) face minima. The
consolidated certificate reproduced twice. Independent review is in progress.
[Regular case](research/lemmas/mixed-regular-heptagons.md) and
[equilateral rational angles](research/lemmas/rational-equilateral-heptagons.md)
are independent drafts requiring separate review.

[Oblique large sweep](research/searches/oblique-frontier-large.md) tested
1,494 pairs, recovered 85 distinct periodic witnesses and ruled out the
five leading unclassified placements as seeds. Three periodic controls
reached 180 tiles. For [1,7], only tiles 13,18,22 are needed to force overlap
at (−9,19/4) in every one of eight first corner fits. No conclusion for
all placements of those shapes.

### Oblique-grid benchmark and equal-length targets · 18 December

[Growth and matched replays](research/searches/oblique-joint-frontier.md)
and [independent clipping](research/reviews/oblique-frontier-verify.py).
The 66-tile pentagon–heptagon example repeats with six tiles. On the
286-pair stratified sweep the early probe found 23 additional periodic
pairs, saving 2,139 growth nodes on matched runs without counting probe
cost. The largest undecided 23-face placement uses **two pentagons**,
not the calibration shapes. The [gap check](research/searches/oblique-frontier-exact-extension.py)
at (−7,3) finds angular fits but overlaps for every first placement.
This refutes the placement only. Follow up its pair, integrate lookahead.
Strictly obtuse one- and four-length investigations are running separately.

### Sharp eight-face theorem and early period recovery · 18 December

[Theorem](research/lemmas/unrestricted-obtuse.md), [independent review](research/reviews/unrestricted-obtuse-independent.md)
and [sharp examples](research/certificates/unrestricted-obtuse-motifs.json).
Strictly obtuse pentagon–heptagon pairs with at least five distinct side lengths
admit a 4-, 6- or 8-face periodic cell if tileable. Both the upper bound of
eight lengths and the eight-face cell bound are sharp. No mirror condition.
The check covers 31,516 palettes, 16,164 adjacent pairs and 1,994 quotients.
Four lengths are under separate investigation.

[Deformation](research/reviews/bank-length-deformation-independent.md),
[deletion](research/reviews/bank-slot-deletion-independent.md) and
[corrected Cairo payment](research/reviews/cairo-one-shared-side-fresh.md)
passed review. The [high-rank handoff](research/discovery/bank-deformation-handoff.md)
identifies the unreviewed basis endpoint extensions and remaining gaps.

[Dimer review](research/reviews/dimer-inflation-hostile-2026-12-18.md) accepts
the scoped finite experiment. A different [oblique growth trial](research/certificates/oblique-joint-frontier.json)
reaches 66 tiles before a separate six-face repeat rules out the pair.
Test earlier period recovery on a larger oblique-grid cohort.

### Dimer hierarchy and switching seams · 18 December

[Mirror heptagon audit](research/reviews/mirror-heptagon-independent.md)
accepts the reversed-mirror result. Test asymmetric pairs in the same angle
domain before widening length and contact hypotheses.

[Dimer inflation](research/searches/dimer-inflation.md) starts with 67,110
post-screen pairs, not 68,110. At scales √3, 2 and 3 none of the final 9,366
tests covered the parent. Whole and partial examples reach eight children.
The negative computation awaits review. Stepped boundaries can evade the
straight exposed parent condition.

[Shared connectors](research/searches/cairo-shared-connectors.md) have 1,996
exact rank-nine choices with long switching banks among 2,016 angular slots.
[Side deletion](research/lemmas/bank-slot-deletion.md), [Cairo charge](research/lemmas/cairo-one-shared-side.md)
and the general deformation proof are under independent review.

### Higher-sided and reversed-mirror tests · 18 December

[Pentagon bank review](research/reviews/pentagon-fault-budget-independent.md)
confirms the rank-nine obstruction for two pentagons when neither tiles alone.
The general [deformation argument](research/lemmas/bank-length-deformation.md)
is pending independent review. It attempts to preserve tilings by changing
positive lengths and rejoining opposite lists of whole sides, including shifts
in the order of the contacts.

[Mirror pentagon review](research/reviews/mirror-pentagon-heptagon-independent-2026-12-18.md)
passed. The [mirror heptagon sweep](research/lemmas/mirror-heptagon-pentagon.md)
reverses the condition and reaches five shared-union length classes, with
19 periodic alternatives among 20 maximal spaces. One space fails closure.
Independent review remains due. Two display rows for 00121/3402043 coincide.
Select only the direct version in the atlas.

### Reviews and new targets · 18 December

[Source review](research/reviews/sphinx-plane-hostile-2026-12-18.md) validates
both nonperiodic plane examples after correcting the intrinsic anchor.
[Rotor](research/reviews/irrational-period-hostile-2026-12-18.md),
[pinwheel](research/reviews/pinwheel-sweep-hostile-2026-12-18.md) and
[conditional orientation bound](research/reviews/logarithmic-orientation-hostile-2026-12-18.md)
passed scoped audits. The pinwheel conflict has independent geometric replay.

[Mirror pentagon](research/lemmas/mirror-pentagon-heptagon.md) gives six
periodic alternatives from 2,140 strictly obtuse candidate palettes in its
six-or-more-length domain. Review pending. Reverse the mirror condition for
the next constructive test. [High-rank bank construction](research/searches/fault-bank-words.md)
has arbitrarily long seams, including a 32-face packing. The proposed
[pentagon obstruction](research/lemmas/pentagon-fault-budget.md) awaits
review. Seek a higher-sided partner that avoids the endpoint budget.

### Corrected pinwheel sweep and odd forms · 18 December

[Rotation sweep](research/searches/irrational-rotation.md) and
[corrected pinwheel report](research/searches/pinwheel-sweep.md).
The mixed-hand domains produced 682,992 convex subsets. Three domains failed
pooled coverage. In the other ten, 412,447 pairs miss an atom and the last
nine force overlaps. Use [spin data](research/certificates/pinwheel-spin.json)
for the true rotating example, retaining 487,722 only as control. Review queued
for this, the Sphinx examples and the three four-tile orientation escapes.
[Independent odd forms review](research/reviews/odd-area-independent.md)
accepts the stronger necessary tests, including the nonsquare test.
Look for a mirrored pentagon and asymmetric heptagon with a forced species ratio
and independent freedom in the handedness ratio.

### Correction to the pinwheel domain · 18 December

The first 487,722 count below concerns a **finite-direction control**.
The middle diagonal of the historical five-child subdivision reverses all
children. Do not treat those counts as an irrational-orientation source.
Recompute all 13 domains with two direct and three reversed children.
This issue is separate from the direct 275,653-pair orientation sweep.

### Second-round results · 18 December

[Periodic pencil review](research/reviews/periodic-area-pencil-independent.md)
confirms that if neither shape tiles alone, rational length rank ≥9 precludes
every period. A positive construction would still need to tile. Test unbounded
side contacts and the resonance conditions they need. The stronger
[odd area forms](research/lemmas/odd-area-forms.md) need independent audit
before the proposed nonsquare reflected-count test can be used.

[Sphinx sweep](research/searches/sphinx-fusion-sweep-2026-12-18.md) enumerated
29,282 placements. The 326 pair/core records of the split domains have
singleton escapes. [Triangle–trapezoid refinement](research/lemmas/sphinx-triangle-trapezoid-plane.md)
gives a specific translation-free plane arrangement subject to review. Both
shapes admit periodic alternatives.

[Pinwheel sweep data](research/certificates/pinwheel-sweep.json) report
487,722 piece sets in 13 domains. Each tested cover fails on a protected
interior. The [orientation-growth bound](research/lemmas/logarithmic-orientation.md)
needs review. Of 275,653 tested pairs, 11 had nonconstant orientation transport
before context, eight lose it after context and three have a [common four-tile
periodic construction](research/searches/irrational-period.md). A local cycle
of rotations is insufficient for a forced hierarchy.

### Rotation and second construction round · 18 December

[Golden transfer](research/lemmas/golden-hexagon-transfer.md) and
[review](research/reviews/golden-hexagon-transfer-independent.md) exclude
the tested deterministic 36-symbol honeycomb recoding. The
[inverse pilot](research/discovery/staggered-seam-inverse.md) has a four-case
prefix, one angular failure and three solver unknowns. The [periodic area
pencil](research/lemmas/periodic-area-pencil.md) is a draft under fresh audit.
Do not use it to eliminate candidates pending review.

Two fresh constructive sweeps start from Sphinx substitution recomposition
and orientation propagation respectively. Track effective domains, geometric
witnesses and complete vs partial coverage. A dedicated mathematics visualization
editor now curates the dashboard separately from the investigators.

### Structural filters · 18 December

[Staggered audit](research/reviews/staggered-pilot-independent.md) accepts
the retained geometry only. [Opposite cuts](research/lemmas/opposite-cut-hexagons.md)
and [audit](research/reviews/opposite-cut-independent.md) close two hexagons
cut from opposite corners of rectangles with unequal opposite axial sides
and disjoint horizontal, vertical and slant length pools. All 48 supported
patterns of 343 admit four-face tori. See atlas `opposite-cut-skew-hexagons`.
[Recognition](research/discovery/clipped_boxes.py) targets rational coordinates.
[Area gate](research/discovery/area_signature.py) and
[example](research/searches/area_signature_example.py) implement a separate
necessary condition. Test whether removing the cycle restriction on a torus
yields a rank criterion strong enough to rule out all periods.

### Staggered seams and area restriction · 18 December

[Staggered pilot](research/discovery/staggered-seam-pilot.md) built 24 connected
patches from 26 joint systems. The [screen](research/reviews/preflight-independent.md)
identified 13 pentagon singleton matches, five exclusions, three duplicates and
a hexagon repeat (atlas `staggered-seam-hexagon-alone`). The [two remaining
six-face placements](research/certificates/staggered-seam-closure-2026-12-18.json)
fail complete proper-sector expansion in 28 and 33 states. This kills the saved
placements only. Move the simultaneous-fan condition into generation.

[Area restriction](research/lemmas/area-signature-obstruction.md) and
[review](research/reviews/area-signature-independent.md). If neither shape
tiles alone, the dimension of closed side deformations proportional on cycle
lengths is at most four for a tileable pair. This motivates an early filter
on sufficiently independent lengths. Verify the singleton assumption before
using it. The result is a necessary condition, not a classification.

### Crossing golden stripes reviewed · 18 December

[Independent check](research/reviews/golden-stripe-independent.md) accepts
the nonperiodic plane example and the at-least-three-shapes obstruction for
the specified geometry and bounded flows. Atlas ID `golden-stripe-hexagons`.
The [renderer](atlas/golden.js) and [replay](atlas/golden-test.cjs) compare
400 cells with 67 distinct shapes in that sample. This is a property of a
particular arrangement. It gives no universal forcing by an unmarked pair.
Next test whether separate pools of edge lengths force a small periodic
alternative across the broader clipped-rectangle family.
[Preflight replay and scope](research/discovery/preflight.md) are now available.

### One period implies a periodic alternative · 18 December

[Proof](research/lemmas/unrestricted-one-to-two-periods.md) and
[hostile review](research/reviews/unrestricted-one-to-two-periods-review.md).
For finite convex polygon families, partial contacts included, one translational
period in any tiling implies existence of some doubly periodic tiling. A complete
straight-sided tiled strip also suffices. Finite boundary runs give finite relative
offsets. Long runs either split a strip or lead to the exceptional-line argument,
leaving repeatable collars. This is an existence reduction. It supplies neither
a first period nor a universal bound on its size. No priority claim. Seek an
obstruction for **all** torus sizes, e.g. through directional flows.

Preflight regression: all fourteen previously grown failures were eliminated
before growth (13 individual side failures, one cyclic). Four archived controls
were recognized. With archive recognition off, two singleton families and
two patch-derived mixed periods were recovered. This only tests those controls.
The rational staggered-seam pilot is next.

### Transverse stripe construction and early filters · 18 December

[Three-role review](research/reviews/penrose-spoke-independent.md) confirms the
four-neighborhood exclusion. Stop at three roles unless there is a new way to
constrain the geometric coincidences of distinct ears on one pentagon.

[Crossing golden stripes](research/searches/golden-stripe-hexagons.md) places
bounded seam displacements on a grid of convex hexagons. Its two binary
sequences have a common density satisfying x²+x=1. The constructed tiling has
no translational symmetry, subject to independent review of the geometry.
Two possible total spans do not suffice for two shapes. The proposed obstruction
for all allowed flows is under review. No forcing of the rules by bare shapes
has been established.

[Preflight](research/discovery/preflight.py) targets rational Cartesian input.
The proposed inverse experiment uses quarter turns and (3+4i)/5, two staggered
partial-side junctions on a common pentagon–hexagon seam, matched flanks and
jointly solved endpoint caps. Check simultaneous placement before growth.

### Allowing a second triangle on one shape · 18 December

[Three distinguished roles](research/searches/penrose-three-roles.md) uses the
same source, counting a pentagon with its distinguished seam up to isometry.
A local reflected assembly would already give a periodic tiling. Avoiding that
assembly while satisfying four source neighborhoods gives successive counts
498,351 → 2,499 → 14 → 4 → 0. This restricted argument awaits independent
review. It leaves the case of two roles on each shape open.
The separate stripe construction is testing a coupled density rule against
the number of distinct convex shapes required to implement it.

### Fixed-ear review · 18 December

[Independent review](research/reviews/penrose-spoke-independent.md) confirms the
obstruction for the specified edge-to-edge rhomb source. A broader enumeration
of 861,983 matrices leaves eight, all with the common isosceles triangle.
Close this restricted construction. Multiple ear roles change the label count
and are outside this conclusion.

### Penrose cross-seam transfer · first checkpoint, 18 December

[Exact search and geometry](research/searches/penrose-spoke-transfer.md) and
[certificate](research/certificates/penrose-spoke-transfer.json).
On a 430-rhomb source the proposed transfer alternates triangular and
quadrilateral sectors and fuses them across the original edges. With a fixed
triangle role in each pentagon class, the spoke enumeration leaves only a shared
isosceles triangle and a periodic escape by either pentagon alone. Author
cross-check complete, independent review pending. The 815-face finite example
is a control. Investigate different unit diagonals on congruent pentagons
before extending the scope of the exclusion.

## 18 December 2026 · Mechanism-first campaign

**Unresolved.** Suspend Q6 metric continuation. Preserve the December classifications
below as regression cases. A candidate now needs a proposed source of long-range
order and a connected realization before an expensive individual investigation.
For each domain, test known equivalences and single-species repeats, local feasibility
including side contacts, and small mixed repeats as early as the representation permits.
Look for periods again inside grown patches. A heuristic failure only changes priority.
A positive repeating cell requires verification. A finite patch only proves finite existence.

* **Active construction.** Inverse geometry from irregular patches or hierarchical
  sources. Require actual coexistence of proposed joints. Record reasons the shapes
  could enforce the mechanism, plus unconstrained alternatives.
* **Independent construction to test.** Interacting irrational spacings. The
  staggered Fibonacci control still has a vertical period. Require a second
  transverse constraint and test the possibility of periodic rearrangement.
* **Independent obstruction to test.** Seek an argument covering whole families
  without assuming edge matching or compulsory use of both shapes. Check against
  the existing family exclusions before extending one.
* **Evidence.** Historical finite patches and their outcomes are being indexed
  separately from verified plane tilings. Preserve source, scope and measured
  geometry for new experiments in the same format.

## Overnight convex-pair search — 2026-12-01/02

The run ended at 05:00 Madrid on 2 December. The unrestricted problem remains open.
The [final Q6 classification](research/reviews/slot-034-q6-row10-and-triple-cut-hostile.md)
settles the 45 saved pentagon–heptagon records: 39 cannot tile the plane and six
have verified doubly periodic tilings. The ten records deferred by the whole-edge
screen are included in the 39. The [allocation ledger](research/reviews/convex-pair-overnight-allocations-2026-12-01.md)
records the decisions behind these and the earlier exclusions.

To resume, set `p1 = p2 = L` and `q1 = 2L` in the proposed Q6 side cut.
Solve for positive closed lengths outside the known periodic families, then test
whether all four remote caps fit simultaneously. This proposed metric changes
the equality that excluded the ten deferred records.

The [arbitrary-overhang side test](research/lemmas/native-side-cover-with-arbitrary-overhangs-2026-12-01.md)
excludes 13 of the fourteen earlier Smith pairs from any plane tiling.
For the last pair, free-0-2743, the [cyclic endpoint test](research/searches/cyclic-side-cover-2026-12-01.py)
finds zero ways to join the individual side covers around either polygon.
Together these necessary tests exclude all fourteen earlier pairs from tiling. A separate [corner-charge calculation](research/searches/corner-charge-mixed-candidates-2026-12-01.md)
rejected three of the thirteen without using lengths. Use these exact
filters when building new connected patches.

The [complete-corona rank audit](research/searches/voronoi-control-corona-ranks-2026-12-01.md)
preserves a reference torus, even when angles vary, for unchanged indexed
coronas from the two main Voronoi controls. For those two fixed *angle*
words the [far-end compatibility theorem](research/lemmas/voronoi-angle-word-pair-neighbor-closure.md)
gives a periodic escape at any tileable metric. Vary native angles and
topology together to explore beyond these controls.

## Smith heuristic transfer test — 2026-12-01

**Retain the refined test; close the current candidate batch.** On
three held-out periodic pairs, the refined growth worker reached 1.5
diameters with both species buried on all four starts for two pairs.
The standalone period search missed one mixed period, failing the
first combined benchmark. A supplementary detector recovered that
period directly from the blind-grown patches. After freezing the
detector, a fresh four-tile two-hexagon control passed growth and
period recovery on all four starts.

All 14 original omission-resistant pairs then received the same four
growth starts. All 56 exhausted sampled contacts; maximum clearance
was 0.368 diameters. None qualifies for individual escalation.
If generation resumes, require proposed junctions to coexist in a
single demonstrated patch before growing the catalogue.
[Criteria, exact controls, limitations and replay](research/discovery/smith-refinement-2026-12-01.md)

## Smith-style discovery pilot — 2026-12-01

**No live convex pair.** In an outline-only kite-mesh calibration, the Hat
ranked first among 11 controls. It grew a 49-tile patch with a demonstrated
disk radius of 2.006 tile diameters. Two one-kite additions also grew deeply,
but the period hunter found repeating cells of six and four tiles.

On 1,000 generated convex pairs, 126 passed the joint corner test and 14 of
those failed both singleton tests. All 14 and eight baseline pairs received
growth and period searches. The greatest demonstrated depth was 0.428 tile
diameters. The same Cartesian growth engine reached only 0.880 even on the
periodic house control. Improve growth on such controls before treating a
shallow run as evidence against a geometry.
[Report, patch galleries and replay](research/discovery/smith-pilot-2026-12-01.md)

## Four-right design cycle — 2026-12-01

**Closed for this design.** The November restart test asked whether the two
ways of matching the ends of heptagon sides 3 and 5 could constrain choices
on neighboring chains. With the original side lengths, the reversed match
needs a corner flanked by two sides of length m. Neither tile has one.

One repair sets c = m on the pentagon and heptagon. The
[metric and four-tile patches](research/searches/p5q7-dual-endpoint-metric-2026-12-01.md)
realize both endpoint orders exactly, with two interior-disjoint placements
per order. The reversed order leaves a 104° gap at the next heptagon corner.
No available corner fits it. More generally, completing the prescribed
crosses on both sides of that order would require sides 1 and 3 of a single
pentagon to share a vertex. The [port obstruction](research/searches/p5q7-dual-endpoint-angle-cycle-2026-12-01.md)
holds for any metric retaining full-side contact and these two cross roles,
including reflected placements.

The proposed two-chain, two-cross patch therefore cannot exhibit both
choices with the prescribed ports completed. For the exact repair, the
[chain proof](research/searches/p5q7-dual-endpoint-chain-2026-12-01.md)
shows that every plane tiling, if one exists, has a common nonzero translation.
The [Sage check](research/searches/p5q7-dual-endpoint-metric-2026-12-01.sage)
replays the metric, corner census and finite patches. Independent review
checked the far-end obstruction and the passage from one periodic chain to
a period of the whole tiling. The next design would need to change a port
role or the contact topology. The unrestricted convex-pair problem remains open.

## Restart checkpoint — 2026-11-21

**Unresolved.** No tested pair currently qualifies as a live aperiodic
candidate. The audited results are restricted construction obstructions
and exact periodic escapes. In particular a compatible local patch,
or exclusion of the smallest translation quotients, does not establish
plane existence or universal aperiodicity.

- **Directed contacts.** The
  [four-right return report](research/searches/p5q7-four-right-cross-return-2026-11-21.md)
  records the finite-window incidence failures, an exact same-index
  4P+2Q torus, and the different cross-index pair. The latter has
  16 exact eight-tile patches, one aligned 14-tile two-cross patch and
  no six- or twelve-face quotient under its forced roles. Its
  independently reviewed reflected Q chains impose a common nonzero
  translation in every admitted tiling. The review checked full-side
  mating under the no-T proof and unique P attachment for both Q poses.
  This closes the exact cross-index palette for aperiodicity. Plane
  existence and a rank-two period for this fixed pair remain unresolved.
  The earlier periodic
  [pentagon–heptagon families](research/searches/pentagon-heptagon-first-metric-torus-2026-11-21.md),
  [two-star P5/Q8](research/searches/p5q8-two-star-periodic-family-2026-11-21.md)
  and [blocked-port variant](research/searches/p5q8-blocked-port-word-periodic-carrier-2026-11-21.md)
  supply positive controls. The [P6/Q6 endpoint test](research/searches/p6q6-fixed-S-role-endpoint-gate-luna-2026-11-21.py)
  excludes the fixed S-role cover with even side-class multiplicities in a
  one-P/one-Q inventory. Dropping that parity condition admits an endpoint
  assignment. Metric closure and larger covers remain open.
- **Hosted junctions.** The audited [three-pentagon cap gate](research/searches/p5q7-hosted-three-pentagon-cap-gate-2026-11-21.md)
  has 64 first-cap states, eight with individual outward domains,
  and zero simultaneous completions. Its two seven-tile witnesses
  differ at one outward site only. The [hosted right pair](research/searches/p5q7-hosted-right-pair-2026-11-21.md)
  establishes compulsory host splitting. The [resonance cap report](research/searches/p5q7-hosted-resonance-cap-obstruction-2026-11-21.md)
  identifies the simultaneous-cap failure in the preceding fixture. The exact
  [y=112 check](research/searches/p5q7-hosted-y112-angle-gate-2026-11-21.md)
  closes the final nonbaseline test at a compulsory outward angle.
- **Source compilers.** The reviewed
  [Sturmian whole-cell and small-cut gate](research/literature/sturmian-lattice-convex-cut-2026-11-21.md)
  and [four-cell marked macro](research/searches/sturmian-four-cell-chord-gate-2026-11-21.md)
  preserve actual source coordinates and incident bars. The recurrent
  S–S–M–L macro excludes chord-only cuts and seam forests that use only
  its four existing reflex endpoints. The
  [Penrose midpoint dual audit](research/searches/penrose-edge-midpoint-dual-periodic-omissions-2026-11-21.md)
  supplies periodic quadrilateral omissions for the two fixed rules.
  The [Penrose branch-edge fusion gate](research/searches/penrose-branch-edge-fusion-2026-11-21.md)
  closes the symmetric complementary-inset rule for common and
  independently fixed source insets. Arbitrarily placed junctions
  remain outside that gate.
- **Crossing heights and side labels.** The [intrinsic height fixture](research/searches/p5q8-intrinsic-crossing-height-2026-11-21.md)
  forces a horizontal period. Its [asymmetric variant](research/searches/p5q8-asymmetric-crossing-height-2026-11-21.md)
  has a six-face torus and a forced two-step translation of length 6.
  The [equiangular singleton report](research/searches/equiangular-singleton-same-species-gate-2026-11-21.md)
  identifies the native seam and incidence assumptions behind its exclusions.
- **Dissections.** The [six-spoke Hat report](research/searches/hat-six-spoke-inner-hexagon-obstruction-2026-11-21.md)
  treats a genuine inner hexagon with at most one new outer endpoint and a
  pentagonal core with six original anchors. The [bare Ammann A outline](research/searches/ammann-a4-unmarked-a-periodic-compiler-gate-2026-11-21.md)
  admits a periodic tiling that any fixed dissection inherits. The
  [acute-free parent lemma](research/searches/acute-free-convex-parent-seam-forest-2026-11-21.md)
  rules out a convex parent with a right corner in a proper finite partition
  when each piece has at most two right angles and all its other angles are obtuse.
- **Row multipliers.** The [density argument](research/searches/row-multiplier-density-gate-luna-2026-11-21.md)
  requires intrinsically ordered rows, coherent orientation and discrete marks.
  The tested [strip and rail geometries](research/searches/row-profile-reflection-and-rail-obstructions-2026-11-21.md)
  have periodic escapes or fail the required joins. A geometric realization of
  both update branches remains open.

**First restart test.** Keep the no-T four-right P5/Q7 incidence,
and design two distinct geometric continuations across the Q3–Q5
seam by allowing both native endpoint orders. The previous
cross-index fixture permits only one. First compare two-step
isometries for a common forced axis or translation. Then require
one exact 2×2 patch joining two neighboring chains at two
consecutive crosses. Both continuation choices must occur locally,
and their allowed joint states must form a proper subset of the
product of the individual state sets, including mirrored
placements. Advance only on exact positive coupled patches.
Stop the design if the endpoints collapse the two choices,
every continuation forces a common period, or the cross-chain
choices are independent. There is no candidate metric for this
restart test.

A proposed alternative pairs each Q with exactly one Q neighbor along a
whole side. Under the same edge-to-edge four-right incidence, the bulk
ratio is four P per Q dimer. Its 12 exposed Q sides consume all 12
non-arm P sides. At each of the ten Q corners away from the dimer seam,
the two neighboring P must share a P–P seam. The four P–P arm seams
per dimer supply only four endpoints away from right crosses. This
bulk deficit rules out the dimer alternative.

The alternative source routes require genuinely nonsymmetric
or context-dependent Penrose junctions, or a new outer leaf or
internal cycle in the Sturmian macro with an intrinsic source-bar
decoder.

For a focused replay of the latest contact and source evidence:

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q7-four-right-cross-return-2026-11-21.sage
mise exec -- conda run --no-capture-output -n arisearch python research/searches/p5q7-cross-index-12-face-gate-2026-11-21.py
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/sturmian-four-cell-chord-gate-2026-11-21.sage
```

All 16 standalone Python and Sage checkers in the November additions passed
during pre-commit review. The separate
`mise run discovery-checkpoint` verifies the retained discovery bundles
and tests. The historical registry has its own replay via `mise run replay`.

## Next-session recommendation — 2026-10-25

**Unresolved; zero live leads. Work backward from a forcing mechanism.** This
refines the contact-first proposal below: joint geometry should support an
explicit mechanism, rather than another standalone shape catalogue. No new
research run is started by this recommendation.

1. **Choose a precise proof target:** every admitted tiling must form
   intrinsically recognizable clusters that regroup indefinitely. One sufficient
   nonperiodicity criterion is nonempty, translation-equivariant marker sets
   whose minimum separation tends to infinity; these properties require proof.
2. **Design one actual parent/contact scheme:** draw the two proposed convex
   shapes and parent clusters; write boundary equations, identify the junction
   that could force grouping, and explain how recognition could recur at larger
   scales. An unspecified hierarchy does not justify enumeration.
3. **Attack it before metric search:** test reflected alternatives, partial
   contacts, species omission and periodic strips. Compare stopped routes and
   state exactly which obstruction premise changes.
4. **Use exact joint geometry to realize a surviving scheme.** Prove infinite
   extension and compulsory recognition separately; compatible rings or large
   finite patches establish neither.
5. **Bound the design cycle:** one session, one explicit scheme, at most one
   justified repair. Measure progress by an existence construction, a proved
   recognition step or a scheme-level obstruction. If no concrete mechanism
   emerges, record that design remains blocked; do not expand a catalogue.

## Pre-commit review completed 2026-10-25

**Unresolved; zero live leads; no new research search started.** Reviewed all
tracked changes and all 64 new discovery files. The standalone mixed catalogue
checker accepted incorrect species labels, unchecked aggregate counts and
duplicate support definitions. Those checks are now enforced; three regression
cases failed before the fix and pass afterwards. Retained evidence has the
correct data, and scientific engine/source hashes remain unchanged.

Post-fix full checkpoint validation **PASSED**: locked environment, **95 tests**,
all five fresh finite-bundle replays, all seven checks returning 0, and no
source/evidence changes during validation. The
[validation record](research/discovery/checkpoint-validation-2026-10-25.json)
was saved after checks completed; final documentation records this outcome.
The separate historical replay registry was not rerun.

The [review and file audit](research/discovery/commit-review-2026-10-25.md)
recommends retaining every original diff file, including exact negative evidence
and linked diagnostic galleries; no disposable or unrelated files were found.
No commit has been created. Progress is bounded elimination, reproducibility
and earlier angular rejection; no candidate with a plane-existence or universal
forcing proof emerged. The joint contact/metric pilot remains proposed only,
with extension and recognition obligations unchanged.

## Discovery checkpoint prepared 2026-10-24

**Unresolved; zero live leads; all declared experiments complete.** Start at
[CHECKPOINT.md](research/discovery/CHECKPOINT.md) for the current inventory,
replay commands, independent review, effective runtime limits, and bounded
next proposal. The experiment entries below preserve their individual scopes.

A fresh Astra diff review found no retained-result correctness defect. It
identified unsafe historical generator defaults, ambiguous replay scope, and
differing CPU-limit meanings. New guarded fresh-output generation, a small
consolidated checkpoint driver, mise tasks, and clearer documentation address
those workflow issues without modifying hash-pinned scientific engines or
retained evidence. Direct historical generator defaults remain unsafe; use the
guarded entry point. No data deletion or broad refactor was undertaken.

Full checkpoint validation **PASSED**: locked environment, 92 discovery tests,
all five fresh finite-bundle replays, and unchanged source/evidence during
validation. The [validation record](research/discovery/checkpoint-validation-2026-10-24.json)
contains all seven check outcomes. Historical `mise run replay` is separate;
use `mise run discovery-checkpoint` or `mise run discovery-replay` for this work.
The user's older October 20 strategy text and all prior research remain intact.

**Next direction proposed, not started:** contact-first joint geometry. Generate
complete reflected first-neighborhood templates around both species, then
solve their shared native edge equalities and polygon closures with exact
positive lengths. This changes candidate construction rather than merely
adding independent support metrics. Include Q105 in a declared complete
strictly-obtuse 15-degree word domain, compare templates with stopped routes,
and verify actual exact rings before extension/period challenges. Cap the pilot
at one implementation session, 5,000 canonical paired templates, 20 realized
representatives and ten search CPU minutes. One structurally interesting
realized survivor can justify follow-up; there is no fixed minimum lead count.
Full obligations, controls and stop/go conditions are in the checkpoint.


## Angular-first ordering completed 2026-10-24

**Optimization complete; globally unresolved, zero final leads.** At the
user's request, a new entry point applies the necessary angular first-surround
check before constructing support polygons or screening metric contacts.
The nominal finite domain is unchanged: P105^4/120, all 16 Q angle words,
unit-normal support offsets `{1,2}`, all mixed-edge relative scales. Prior
source files, scientific hashes and retained evidence remain unchanged.

Both root-species angle proofs reject two Q words before geometry, covering
256 raw support assignments. The remaining 1,824 assignments yield 502 active
definitions, 20 P + 371 Q = 391 classes. Metric work covers 7,420 shape pairs,
150,102 raw scales, 7,526 common-scale duplicates and 142,576 unique cases, all failing
native-corner support. All 357 star geometry checks and 14 incidence solves from
the previous order are avoided. The new catalogue is explicitly filtered;
angle certificates cover the rest of the original 2,080-assignment domain.

A fresh full baseline and angular-first pass ran in separate cold Python
processes. The full baseline matches the original catalogue/preflight/gzip
fingerprints. Measured total CPU 66.09 -> 49.46 seconds (~25% less); metric phase
56.71 -> 41.15 seconds. These are single-run measurements, not a general benchmark.
Work removed is independently reproducible: 256 support constructions,
43 active-signature computations,27 Q classes, 540 shape pairs, 8,162 raw scales,
7,650 unique metric cases, 357 star checks and 14 LPs. Final leads/gate remain 0/false.

Independent audit rechecks all 16 angular proof traces, exact reduced-catalogue
identity/defining-data equality, complete 2080 = 1824 + 256 coverage, and every 150,102
remaining scale row against the accepted-Q subset of the original audit,
including common-scale references. A fresh optimized-only replay matches all
scientific hashes. **84 discovery tests passed**, including early-order,
output-reuse and adversarial evidence checks. Historical replay unchanged.

The [comparison report](research/discovery/angular-first-report-2026-10-24.md)
records all phases, work counters, scope and commands. The
[manifest](research/discovery/runs/mixed-angular-first-2026-10-24/manifest.json)
binds early proofs, filtered catalogue, scale audit, old fingerprints and
measurements. Standalone verification through the required mise/conda wrapper:
`python -m research.discovery.angular_first_verify --replay`.
Use the new `angular_first` entry point for this ordering; the old pipeline
remains the immutable replay baseline. No larger library or growth engine
was run as part of this optimization.

## Astra-directed follow-up completed 2026-10-24

**Unresolved globally; both bounded experiments complete, zero final leads.**
The user explicitly authorized following fresh Astra recommendations: one
cheap length-eight calibration and a gated mixed-angle contact audit. Sol
agents separately implemented and independently reviewed both experiments.
No growth engine was built because the gate failed. Earlier source hashes,
retained evidence, and the user's older log edits are preserved.

**Length-eight calibration:** complete 330-class hexagon catalogue, 120 central
monohedral omissions, 210 noncentral shapes, all 21,945 pairs. With an early
eight-face periodic cutoff and native radii 1/2/4, outcomes are 21,660 local
finite failures, 55 larger finite failures, 230 periodic witnesses, zero
survivors/UNKNOWNs/unfinished cases. Core search took 4.52 CPU seconds within
the 600-second cap. No stronger follow-up or M9 ran. This extends the M6
census; those pair counts are not disjoint. Independent enumeration, 273
patch checks, 230 periodic checks and fresh nonwriting replay all pass.
Evidence: `research/discovery/runs/boundary-m8-2026-10-24/`.

**Mixed-angle preflight:** P5 angles `(105,105,105,105,120)`, all 16 Q7 cyclic
words from `(120^3,135^4)`, `(120^4,135^2,150)`, `(120^5,150^2)`; exact unit-normal
support offsets `{1,2}` over Q(sqrt(2),sqrt(3)). Of 2,080 raw definitions,
545 active definitions give 20 P + 398 Q congruence classes. The P palette
has a prior regular-dodecagon source route; this different Q7 experiment has
no novelty claim. Complete contact census: 7,960 shape pairs, 158,264 mixed-edge
ratio cases, 8,038 common-scale duplicates, 150,226 inequivalent cases. Exactly
14 pass every-native-corner star support; seven fail rational incidence with
Farkas certificates, seven pass incidence, and all seven then fail the cheap
angular first-surround endpoint-cycle check. Final strong survivors: zero.
Final preflight used 62.45 CPU seconds under its 540-second cap; no larger
support domain or other angle family was searched.

Both angle-only root-cycle failures are Q words with nonadjacent 150-degree
corners and no 135. Each P105 corner needs P105 + Q150. A Q neighbor along
a P105-to-P105 side would need adjacent Q150 corners; without those, all
three consecutive such P sides force P neighbors, contradicting the required
P/Q star at the middle P105. The finite reflected endpoint-cycle traces
independently confirm this. All 14 corner-supported cases use these two
patterns, so run this cheap angle test before metric enumeration next time.

The full [combined report](research/discovery/astra-followup-report-2026-10-24.md)
records exact bounds, counts, allocation gates, certificates, hashes and
limitations. [M8 gallery](research/discovery/runs/boundary-m8-2026-10-24/gallery.html)
and [mixed catalogue sample](research/discovery/runs/mixed-obtuse-2026-10-24/gallery.svg)
show the searched geometry. Mixed exact records and the compressed complete
scale audit live in `research/discovery/runs/mixed-obtuse-2026-10-24/`.

Verification: **74 discovery tests passed**. Independent mixed rational-field
arithmetic checks the full catalogue/scale domain, all 357 star geometries,
seven primal and seven Farkas certificates, and all 16 angle-cycle traces.
Fresh scientific regeneration matches catalogue/preflight/gzip hashes;
gzip timestamp and filename are fixed for deterministic replay. Standalone
replays through the required mise/conda wrapper:
`python -m research.discovery.calibration_verify --replay` and
`python -m research.discovery.mixed_verify --replay`.
The historical replay registry is unchanged.

**Stop/go decision:** stop both declared domains. The practical engine gate
(at least ten inequivalent pairs across at least three Q words) failed even
before the angular obstruction removed the last seven. Thresholds remain
allocation heuristics, not a tiling theorem. Do not automatically expand M9,
support offsets or patch radii. A next mixed-angle proposal should pass a
cyclic-neighborhood check early and offer an actual first-surround mechanism
before engine investment. These empty finite censuses do not resolve the
unrestricted convex-pair problem or weaken its proof/review criteria.

## Exact boundary-word comparison completed 2026-10-24

**Unresolved globally; bounded experiment complete.** At the user's request,
separate Sol agents implemented and audited a finite exact boundary-length
library, fast native-edge solver, static patch/period galleries, and independent
geometric verification. Root integrated full replay and retained records.

Scope: all closed convex equiangular 120-degree hexagon words with integer lengths
1 through 6, modulo cyclic shifts/reversal, absolute sizes preserved. Coordinates
`(x,y)` mean `(x,y*sqrt(3))`; exact edge vectors are
`(2,0),(1,1),(-1,1),(-2,0),(-1,-1),(1,-1)`. Complete catalogue 126 classes;
56 central monohedral omissions; 70 noncentral shapes; all 2,415 unordered pairs.
This broadens length coverage in a known 120-degree angle family, not the angle family
or a new forcing mechanism. Known fixtures are marked as prior work.

Baseline: 2,328 seeded radius-one failures, 62 periodic tilings through four
honeycomb faces, 21 radius-two failures, 4 initial survivors with exact native
radius-four 61-tile patches at each seed. Deterministic finite solver outcomes,
not proofs of unrestricted nontilability. Root then authorized a targeted
challenge on exactly those four survivors, HNF index <= 16 and radius cap eight, with
10,000 nodes / 500,000 revisions per solve and 60 CPU seconds per pair, within the
original ten CPU minute cap. **All four yielded eight-face periodic witnesses**
at HNF`(2,0,4)` before radius-eight growth. Final: 2,328 local failures, 21 deeper
finite failures, 66 independently checked periodic pairs, **zero surviving
leads, zero UNKNOWNs**. No length>6 or other direction library was searched.
No absence-of-period or infinite-extension claim is made.

The [self-contained report](research/discovery/boundary-report-2026-10-24.md)
records bounds, exhaustive generator checks, both-stage funnels, exact four
false positives, resource measurements and next allocation. The
[manifest](research/discovery/runs/boundary-m6-2026-10-24/manifest.json) binds all
five evidence bundles. [Initial patch gallery](research/discovery/runs/boundary-m6-2026-10-24/gallery.html)
and [first stronger periodic resolution](research/discovery/runs/boundary-m6-2026-10-24/followup-01/gallery.html)
are inspectable; the report links all four resolutions.

Verification: locked environment passed; 57 discovery tests passed; independent
six-loop enumeration reproduces the full 126-class length-six library; all 103
retained patches and 66 periodic certificates pass exact seam/holonomy,
no-overlap/contact, area and lattice-translate checks. Fresh nonwriting replay
reproduces all five result hashes, with complete or explicitly focused pair coverage.
Manifest SHA-256:`3436cdfbc9fb2c4f702087b2395772424cd68a8586b53ed621483c23e76bb0bc`. The previous kite pilot and historical replay
registry remain unchanged. Standalone command:

`mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.boundary_replay`

**Stop/go decision:** stop this declared length-six experiment. Initial shallow
period budgets created four false positives despite deep local growth; use an
eight-face periodic cutoff early for another campaign in this family. A new
comparison should vary exact angle/direction sequences rather than enlarge
length bounds automatically. Fixed-patch interaction was deferred after all
leads resolved; `--pair`/`--grow` produce fresh bounded patches and do not claim
to extend a particular saved assignment. This empty census does not rule out
larger integer, noninteger, or other-angle pairs. Existing proof criteria are
unchanged.

## Convex-polykite discovery pilot completed 2026-10-24

**Unresolved globally; bounded pilot complete.** The user authorized discovery-first
screening after an independent Astra ROI review, superseding the historical
pause/proof-first allocation below for this experiment. Separate Sol agents
implemented exact catalogue generation, bounded screening, and independent
witness verification. Existing user edits below are preserved.

The six-cell preflight and the complete eight-cell follow-up each contain
six convex congruence classes. Exact per-size counts for 1 through 8 kites:
`1,1,2,0,0,2,0,0`. All six shapes have explicit index-one periodic monohedral
tilings, independently checked for congruence, exact coverage, and all
potential overlapping lattice translates. Thus all 15 unordered pairs are
excluded by singletons; **zero eligible pairs, zero flags, zero UNKNOWNs**.
No mixed-pair or patch-growth search was necessary. This is not an exclusion
of larger convex-polykite families or a result on the unrestricted problem.

The [self-contained finite report](research/discovery/pilot-report-2026-10-24.md)
records the domain, safe convex-closure completeness argument, witnesses,
resource decisions, and limitations. [Exact records](research/discovery/runs/kite-n8-2026-10-24/screen.json)
and [gallery](research/discovery/runs/kite-n8-2026-10-24/gallery.html) are retained.
The [pilot README](research/discovery/README.md) gives standalone commands.

Verification: locked environment passed; 27 new tests passed; unpruned connected
polyforms independently agree through eight cells; independent witness audit
passed; fresh catalogue/solver replay reproduces stable hash
`92e423c7ba3986fce16009f99916895df625679c1489fdc4f6ca761b86bd5ea5` without rewriting evidence.
The existing historical replay registry is unchanged.

**Stop/go decision:** stop this declared small-area catalogue rather than
increase its size automatically. No survivors justify general placement,
complete-corona scoring, or a polished workbench yet. Next high-ROI comparison:
a finite exact boundary-direction/length library conditioned on plausible
contact compatibility; state its own bounds and compare geometric diversity
and nontrivial growth yield. That comparison is complete in the newer entry above. The scientific
acceptance criteria remain unchanged, and finite patches or bounded period
failures will not be presented as aperiodicity.

**End-of-day checkpoint, 2026-10-20:** **Unresolved.** No pair of distinct
unmarked convex polygons has both an established plane tiling and a proof
that every such tiling is nonperiodic. Today's reviewed results close the
specific four-congruent-pentagon convex-hexagon first parent by a periodic
pentagon-only omission and prove the latest fixed tangential P5/Q7 trial
plane-nontilable. Research exploration is stopped for today at the user's
request. The next-direction recommendation below applies when research resumes;
the subsequent findings and replay pointers preserve the historical state.

## Next research direction: a bounded trial of a new construction mechanism

**Recommendation recorded at the user's request, 2026-10-20.** Continue concrete
shape exploration, with a stricter threshold for sustained investment. The
latest rounds produced useful structural exclusions but no surviving pair
with both plane existence and unrestricted aperiodicity established. Several
pairs fail within a few contacts; others have periodic escapes or no global
extension mechanism. Nearby metric variants and larger inventories now show
diminishing returns. These restricted failures do not establish impossibility
for arbitrary convex pairs.

The next session should test **one substantially different construction
mechanism in a bounded design cycle**. Compare it against the existing
mechanism registry and stopped routes before implementation. State what new
contact, extension, or recognition mechanism justifies the trial; a changed
angle word, area eigenvalue, metric, or child count alone is insufficient.
This recommendation governs the next allocation of effort and refines the
historical shape-first priority below. It does not resume exploration today.

1. **Run structural preflight before metric fitting.** Apply the existing
   partition bounds, admissible topology and angle conditions, and sufficient
   periodic omission tests. In particular, use the reviewed
   [seven-child exclusion](research/lemmas/seven-child-convex-pentagon-all-pentagons-2026-10-20.md),
   [eight-child classification](research/lemmas/eight-child-pentagon-one-hexagon-2026-10-20.md),
   and [four-P/hexagon omission theorem](research/reviews/four-pentagon-hexagon-hostile-2026-10-20.md)
   wherever their hypotheses apply. Keep their scopes explicit. A zero-hit
   pentagon-family filter does not prove monohedral non-tilability.
2. **Make infinite extension the first constructive milestone.** Early
   sketches and finite patches may guide discovery. Before substantial patch
   growth or parameter search, supply a specific proposed extension mechanism:
   for example, a complete admissible substitution design or a repeatable
   extension rule with explicit coverage and nonoverlap obligations. Work
   toward an exact full-plane existence proof. Larger patches and negative
   finite quotient searches do not discharge that obligation.
3. **Identify how the shapes could force the proposed structure.** State a
   concrete intrinsic recognition mechanism or another route to universal
   aperiodicity, including reflections, partial contacts, and tilings using
   only one species. Attack whole-side alternatives and mixed periodic
   carriers early. A valid substitution alone does not force arbitrary
   tilings to follow it; an equally broad unproved recognition conjecture is
   a blocker, not a near-complete construction.

Before starting the cycle, record its finite scope, resource cap, and first
falsifiable milestone. Early sketches need not already solve extension and
recognition, but continued investment requires concrete progress on those
obligations. Stop at the declared cap or a decisive obstruction; preserve the
exact result and missing lemma. Do not extend the cycle by growing patches,
increasing child counts, or retuning a stopped metric without new mathematics.
If no new mechanism survives, record that outcome and reconsider the strategy
before another construction round. Judge progress by a genuine extension or
forcing mechanism, or a reusable family-level theorem, rather than the number
of exact failed fixtures.


**P5/Q7 tangential fixed trial (15:57 UTC, independently reviewed):** The
[exact construction and replay](research/searches/p5q7-fresh-build-2026-10-20.md)
produce a genuine three-tile T-contact patch, but the
[hostile review](research/reviews/p5q7-fresh-hostile-2026-10-20.md) proves this
fixed pair **cannot tile the plane**. Every completion of P's 80-degree corner
is either one of two four-corner stars or an `80+100+180` T contact. At a
P80/P100 adjacency, the P100 side ends inside the longer P80 side and leaves
an unfillable 60- or 70-degree wedge. The other four-star has the same
short-side obstruction; Q-only tiling is impossible at its 130-degree
corners. The earlier zero-hit Rao-family diagnostic is not a proof of
P-only non-tilability: the repository's primary literature audit does not
establish completeness of the fifteen-family list. This trial is stopped.

**Four-P/hexagon first-parent theorem (15:58 UTC, independently reviewed):**
The [exact topology and 1,000-template census](research/searches/astra-four-pentagon-hexagon-obstruction-2026-10-20.md)
and [hostile independent replay](research/reviews/four-pentagon-hexagon-hostile-2026-10-20.md)
show that a genuine convex hexagon partitioned into four congruent genuine
convex pentagons forces a positive periodic P-only Type 1, 2, or 4
construction. The independent checker reproduces the `668/260/50/22`
angle-template census and verifies sufficient Type 2/4 equations in every
surviving template, including reflected side indexing. Thus the direct
`4P -> H` first-parent route is closed by omission before a second parent
is considered. This relies only on sufficient periodic pentagon families,
not on an exhaustive classification.

**2026-10-20 radial three-child checkpoint: Unresolved globally.** A changed
second-parent inventory, `sqrt(3) P = 2P + H` with the same direct radial
`sqrt(3) H = 3P` first parent, has been tested. Its initial claimed corner
obstruction was wrong: the vertical pentagon has three 120-degree corners,
not just the unit-unit corner. The corrected [exact boundary gate](research/searches/triarm-threechild-gate-2026-10-20.md)
and [replay](research/searches/triarm-threechild-gate-2026-10-20.sage)
leave nine convex metrics after scalar arithmetic, then find no complete
second-parent placement for any of them. Three vertical metrics pass a native
side allocation but have specific interior-H or edge-direction obstructions;
the other six fail the global native-side inventory. The
[independent hostile review](research/reviews/triarm-threechild-hostile-2026-10-20.md)
replayed the corrected script and checked all nine exclusions separately.
One of the six vertical metrics has a
periodic pentagon-only Rao Type 3 tiling and a regular-hexagon honeycomb; the
[independent omission audit](research/reviews/triarm-threechild-hostile-2026-10-20.md)
records this. This is a restricted substitution gate, not a plane-tiling
result. A separate shape-first pair search was tested and is recorded below.
The 15:19 UTC Astra assessment is archived. Do not retry either fixed failed inventory without
new mathematics.

**Preflight correction (15:24 UTC):** The [previously reviewed convex
partition theorem](research/lemmas/six-child-topology-substitution-consequences.md)
already excludes a nontrivial convex pentagon parent with fewer than six
children when all children have at least five sides. Its six-child wheel
theorem further requires all six children to be pentagons. Thus both radial
`2P+H` (three children) and `4P+H` (five children) second-parent proposals,
and the just-proposed `3P+H` (four children), were topologically impossible
before any metric search. Their exact gates are retained as redundant
independent checks, not as new frontier results. An H-bearing pentagon parent
needs at least seven children in any ordinary whole-polygon dissection.

**Seven-child topology gate (15:30 UTC, independently reviewed):** The
[extracted theorem](research/lemmas/seven-child-convex-pentagon-all-pentagons-2026-10-20.md),
[Astra proof](research/searches/astra-seven-child-mixed-obstruction-2026-10-20.md),
and [hostile review](research/reviews/seven-child-mixed-hostile-2026-10-20.md)
strengthen that minimum to **eight** for a convex pentagon parent
containing any child with six or more sides. A planar augmentation around the
exterior vertex excludes three or more interior children in a seven-child
partition; the older K3,3 argument excludes two; the exact boundary-defect
identity then forces all seven children to be pentagons in the sole remaining
one-interior case. The proposed `6P+H` and `5P+2H` seven-child radial
inventories are therefore stopped without a metric search. This is a finite
partition theorem, not a plane-tiling or aperiodicity result.

**New equiangular H6/H6 shape-first trials (15:39 UTC, independently reviewed):**
The [three-pair report and replay](research/searches/shape-first-fresh-2026-10-20.md)
[and hostile review](research/reviews/shape-first-fresh-hostile-2026-10-20.md)
record two exact fixed pairs with local plane-untileability obstructions and
one changed metric with an explicit four-face periodic carrier. An
independent checker confirmed the verdicts and caught a closure-difference
typo, now corrected. The third all-shared-length pair has a corner-demand
contradiction: every `(1,4)` corner star
consumes a `(1,2)` and a `(2,4)` corner, forcing both tile species to have
only boundary-order counts in a large disk. No fixed pair from that round
survives as a candidate.

**Eight-child parent preflight (15:42 UTC, independently reviewed):** The
[topology report and finite cross-check](research/searches/eight-child-radial-topology-2026-10-20.md)
[and hostile review](research/reviews/eight-child-radial-topology-hostile-2026-10-20.md)
exclude the `6P+2H` parent. For `7P+H`, only a two-interior-pentagon map
survives: the two P children share a side, six boundary children form a cycle,
and the single H has either a shared-boundary position with one parent corner
or an exclusive position with two parent corners. The review caught an
off-by-one defect-total error in the draft; the corrected proof and conclusions
passed. Astra's [exact angle gate](research/searches/astra-eight-child-angle-gate-2026-10-20.py)
and an [independent reconstruction](research/reviews/eight-child-angle-hostile-2026-10-20.md)
both return UNSAT for the two H placements, including unequal radial arms.
The independent encoding remains UNSAT even without the parent-corner equations;
interior-only and boundary-only controls are SAT. This closes the specified
all-positive three-P first parent with `7P+H` second parent at the angle level.
The independently replayed [100-template first-parent census and mixed-parity audit](research/reviews/eight-child-angle-hostile-2026-10-20.md)
find that the other Y junction templates fail strict angles or force a periodic
P-only omission. Thus the `[[7,3],[1,0]]` three-P first-parent mechanism is
stopped at its specified finite topology and angle gates. No unrestricted
pair result follows.

**Three-convex source exchange audit (15:48 UTC):** The
[direct reduction audit](research/searches/three-convex-exchange-2026-10-20.md)
found no new valid two-convex exchange: the exact Ammann direct routes repeat
prior area, incidence, or parity obstructions, and Sugimoto degeneracies have
periodic escapes. A branching cross-seam rule remains unspecified, so this
route is stopped pending an explicit new exchange mechanism.

**Restart state at 15:49 UTC (historical):** A fresh Astra assessor was
launched to steer beyond the closed radial scheme. The separate changed
P5/Q7 shape-first pair is now stopped by the reviewed local obstruction at
the top of this log. Neither lane produced a tiling proof.

**Universal eight-child bound (15:53 UTC, independently reviewed):** The
[extracted theorem](research/lemmas/eight-child-pentagon-one-hexagon-2026-10-20.md)
and [hostile review](research/reviews/eight-child-pentagon-one-hexagon-hostile-2026-10-20.md)
show that a convex pentagon partition into eight convex children, all with at
least five sides, can contain a higher-sided child only as **exactly one
hexagon** alongside seven pentagons. Its two-interior-pentagon topology is the
one above. Therefore a pentagon parent containing a heptagon or higher-sided
child needs at least nine children under these hypotheses. This is a finite
partition lower bound, not a tiling theorem.

**2026-10-20 third shape-first round: Unresolved.** The 13:49
[Astra assessment](research/searches/astra-shape-first-assessment-2026-10-20-1349.md)
supplied two new exact candidates. The principal P5/Q9 hub was initially
reported to admit 64 nonoverlapping sixteen-tile cap-and-owner patches, but
that claim was **false**: its cyclotomic-field collision test ordered values
before embedding them in the real algebraic field and used an 84-degree
direction as a 90-degree normal. The
[independent attack](research/searches/q9-periodic-attack-2026-10-20.md),
[hostile review](research/reviews/p5q9-hub-hostile-2026-10-20.md), and
[independent exact checker](research/reviews/p5q9-hub-hostile-check-2026-10-20.py)
establish that this **fixed pair is plane-nontilable**. All corners exceed
90 degrees, so every tiling would be edge-to-edge; each Q unit side forces
the prescribed P arm; and two compulsory hub caps and their Q owners cannot
coexist. P cannot tile alone. The earlier
[hub report](research/searches/p5q9-hub-gate-2026-10-20.md) is marked
superseded, and its historical 64-owner assertion must not be reused.

The second 13:49 candidate, a [mixed P/Q midpoint split](research/searches/mixed-midpoint-route-b-2026-10-20.md),
has an exact locally completed short outgoing contact, but the host Q side
also admits complete whole-side Q/Q alternatives. Its fixed metric is stopped
without a forcing distinction. The 14:19
[Astra assessment](research/searches/astra-shape-first-assessment-2026-10-20-1419.md)
tested a different P5/H6 partial-contact mechanism. Its first equal-unit
[fixture](research/searches/p5h6-complementary-t-gate-2026-10-20.md) is
already falsified by a periodic P-only Rao Type 2 tiling, so no patch growth
was assigned to that metric. The changed 14:19
[offset pair](research/searches/astra-shape-first-assessment-2026-10-20-1419.md)
passes exact P/H omission gates and has two legal named H0 splits, but both
split orders are **impossible in a plane tiling**: their compulsory P80 cap
has side length either `q<1/2` or `1>1/2` against the remaining half-unit
of the long P seam; the next endpoint leaves an unfillable 50-degree sector.
The [constructor report](research/searches/p5h6-offset-t-gate-2026-10-20.md)
and [independent attack](research/searches/p5h6-offset-escape-attack-2026-10-20.md)
record exact scopes. Other H0 coverings remain unclassified, though the
attack excludes both whole-side H0/H0 placements and an H3 single-side
cover. The exact `q=1/2`
[resonance](research/searches/p5h6-resonant-offset-gate-2026-10-20.md)
is killed by a periodic P-only Rao Type 2 tiling. A changed unequal
[resonance](research/searches/p5h6-unequal-resonance-gate-2026-10-20.md)
passes both omission gates and closes the second seam, but all eight next
100-degree caps lead to an unfillable 50-degree gap within two contacts;
see the [independent exact attack](research/searches/p5h6-resonant-escape-attack-2026-10-20.md).
Its named split is also impossible in a plane tiling; other multipiece H0
covers remain unclassified. These fixed split fixtures are stopped. None of
these results proves plane existence and unrestricted aperiodicity for a pair.

The 14:49 [Astra assessment](research/searches/astra-shape-first-assessment-2026-10-20-1449.md)
found a direct radial three-pentagon dissection of a convex hexagon. For its
fixed exact P5/H6 pair, `lambda H = 3P` holds, both species fail monohedral
tiling, and the proposed second substitution parent has the required area.
But an exact [105-sum boundary gate](research/searches/astra-shape-first-assessment-2026-10-20-1449.py)
shows the fixed metric's proposed `lambda P = 4P + H` cannot cover even a
unit parent side. The subsequent metric-design gate solved all three
simultaneous boundary-length equations before any five-child packing.
The [complete metric gate](research/searches/triarm-metric-compatibility-gate-2026-10-20.md)
has now closed that proposed `lambda P = 4P + H` inventory for **every
strictly convex metric in this radial family**. Exact simultaneous edge
arithmetic leaves eight positive circle-feasible metrics, only two of which
are convex; in both, the parent 120-degree corner forces a P child with a
unit side, while the only unit-parent-edge length equation contains no unit
child side. The [exact replay](research/searches/triarm-metric-compatibility-gate-2026-10-20.sage)
certifies this restricted substitution obstruction. Do not vary this radial
metric again under the same five-child inventory; a new topology or
substitution matrix is required.

**2026-10-20 continued shape-first search: Unresolved.** A fresh
[Astra assessment](research/searches/astra-shape-first-assessment-2026-10-20-1259.md)
steered two changed gates after the first round below. None has produced a
pair satisfying the unrestricted objective. A further fresh Astra assessment
was launched at 13:49 UTC; its direction should supersede any default return
to these fixed fixtures.

* **Obtuse P5/Q8 six-template gate.** With angle words
  `P=(100,110,100,120,110)` and
  `Q=(150,130,140,130,140,120,140,130)`, all six prescribed two-end
  templates have exact positive metrics and legal four-tile patches. Every
  actual tiling would be edge-to-edge and trivalent. For **four specific
  representative metrics**, private P seams force a closed 12-P ring, and an
  exact 4096-choice Q-placement check proves the ring cannot be filled. The
  [producer report](research/searches/astra-obtuse-p5q8-six-template-gate-2026-10-20.md),
  [hostile review](research/reviews/shape-first-second-round-hostile-2026-10-20.md),
  and [independent exact verifier](research/reviews/p5q8-ring-independent-2026-10-20.py)
  establish untileability for those four metrics. The remaining **two
  specific representatives** permit extra P0/P0 and P3/P3 seams, but every
  one-P neighborhood fails an exact reflected/unreflected completion test;
  their [local obstruction](research/searches/branching-p5q8-local-obstruction-2026-10-20.md)
  [hostile review](research/reviews/branching-p5q8-hostile-2026-10-20.md),
  and [independent exact verifier](research/reviews/branching-p5q8-independent-2026-10-20.sage)
  establish untileability. All six fixed representatives are stopped. No
  claim extends to every metric in the continuous template families. The
  complete 2P+Q torus search was negative only in that finite quotient and
  was not used as a global aperiodicity inference.
* **Changed P5/Q7 150-degree seam.** The first exact
  [cap trial](research/searches/p5q7-adjacent-150-caps-2026-10-20.md)
  has a periodic P-only omission and is killed. The changed
  [self-cap pair](research/searches/p5q7-selfcap-2026-10-20.md) has legal
  four-tile patches and a complete 16-case local orientation table; an
  independently reviewed exact gate excludes a 2P+2Q **edge-to-edge**
  translational torus only. Plane existence, unrestricted partial contacts,
  and larger periodic carriers remain unknown, with no global continuation
  mechanism. Stop this fixed metric absent such a mechanism.
* **Changed P5/P5 splits.** A rational
  [double-adjacent split](research/searches/double-adjacent-split-2026-10-20.md)
  has a legal five-tile patch but an exposed Q side with no full-edge
  continuation. Astra's [asymmetric 1:2 split](research/searches/asymmetric-complementary-gate-2026-10-20.md)
  has exact positive metrics and complete host endpoints, but both competing
  P/P host attachments also complete. Both fixed constructions are stopped
  at their documented missing forcing/extension mechanisms.

These results are distinct from prior recorded shape words and mechanisms
within the [deduplication audit](research/searches/shape-first-dedup-audit-2026-10-20.md),
but the audit is not a literature novelty proof. Keep the fixed pairs closed;
the next constructive experiment needs a new infinite-extension and
shape-only forcing mechanism, not a larger patch or quotient of them.

**2026-10-20 shape-first round: Unresolved.** Three distinct geometry lanes
were explored after a [deduplication audit](research/searches/shape-first-dedup-audit-2026-10-20.md)
of the recorded construction families. No pair satisfying the unrestricted
objective emerged. The [independent hostile review](research/reviews/shape-first-2026-10-20-hostile-review.md)
checked the material local and periodic claims below. Exact source definitions,
patch placements, scripts, and replay commands are in the linked reports.

* **Two pentagons, half-side contacts.** The first [rational fixture](research/searches/terra-p5p5-halfside-2026-10-20.md)
  has six legal three-tile P/Q/Q split branches, but Q also attaches along the
  whole host side. The changed [closed-midpoint fixture](research/searches/terra-p5p5-closed-midpoint-2026-10-20.md)
  has exactly one collision-free P/Q/Q split among its 16 prescribed placements;
  the two Q right angles complete the midpoint star. Reflecting P across its
  host side gives a legal whole-side P/P alternative. These are exact local
  observations, with neither plane tilability nor global forcing established.
  Stop these particular split fixtures absent a new endpoint mechanism that
  excludes the P/P alternative in every admitted tiling.
* **Two noncentral equiangular hexagons.** A new direct native-word pair
  `A=(1,3,2,3,1,4)`, `B=(2,5,3,4,3,5)` has a unique complete six-neighbor
  ring around either fixed seed in the edge-to-edge honeycomb model and a
  19-face patch. The same shapes have a reviewed exact four-face rank-two
  [periodic carrier](research/searches/hexagon-shape-first-patches-2026-10-20.md),
  so they are falsified for aperiodicity. A second, new-metric triangular
  power-cell pair was immediately periodic and repeats a stopped source
  mechanism; it is retained only as a negative triage in that report.
* **Nonregular P5/Q6.** The exact [mixed-side-count star](research/searches/shape-first-p5q6-star-2026-10-20.md)
  conditionally forces a length-1 bridge at a full-edge 120-degree P/Q/Q
  vertex. Eight reflected/unreflected fourth-Q branches are legal; the initial
  four-branch count omitted reflections and was corrected after hostile
  review. A private P side forces a P/P seam whose 135-degree endpoint cannot
  be completed with full native sides, so this pair admits no edge-to-edge
  tiling. The reviewed monohedral checks exclude P-only tilings conditional
  on the imported pentagon classification and exclude Q-only tilings by a
  direct corner-pair obstruction. Partial-contact mixed plane existence and
  periodic escape were not settled. Do not grow full-edge patches on this
  fixture; a new explicit partial-contact continuation would be required.

The shape-first priority below remains useful as a discovery procedure, but
these fixed fixtures are stopped at their recorded counterexamples or global
gaps. A future round should start with a genuinely new contact mechanism and
compare exact angle/side words and construction topology against the audit
before patch growth. No bounded patch or quotient result here is evidence of
unrestricted aperiodicity.

**Historical end-of-day checkpoint (2026-10-19): Unresolved.** The user
requested a stop that day; its scheduled reset times and active-gate
instructions below are historical. At that checkpoint no pair satisfying the
original unrestricted objective, and no unrestricted impossibility proof, had
been found.

## Shape-first exploration priority (set 2026-10-19)

**Historical priority; refined by the next research direction at the top of this log.**

The user wants the next research session to focus on **hands-on exploration
of concrete pairs of convex shapes and the patches they make**. Spend the
main constructive effort drawing, cutting, or interactively assembling
candidate pairs and recording unusual growth: patches that extend in several
ways but repeatedly develop a recognizable hierarchy, sparse special
placements, or other nonperiodic-looking constraints. Preserve the exact
shape definitions and patch configurations for any promising lead. Use
quick checks of convexity, edge compatibility, species omission, and obvious
periodic carriers to triage candidates, then bring formal computation and
proof to a lead with a specific observed forcing mechanism. A large patch or
failure to spot a period is a discovery signal, **not** evidence of
aperiodicity or plane existence; those still need exact proofs and hostile
review. Keep the §5 stopped routes closed unless this exploration supplies a
materially new construction or invariant. This priority replaces another
standalone angle-grid or bounded negative sweep as the default first move.

The latest nonregular P5/Q7 fixed metric has a
[reviewed exact 2P+2Q periodic torus](research/searches/nonregular-p5q7-minimal-torus-sol-2026-10-19.md)
and [independent exact checker](research/reviews/nonregular-p5q7-torus-hostile-sol-2026-10-19.py).
It tiles periodically and is killed for aperiodicity. The structural
dimer/defect reduction remains valid but its proposed return invariant stopped.
The subsequent [alternate 919-palette gate](research/searches/alternate-obtuse-p5q7-palette-cycle-2026-10-19.md)
is [hostile-reviewed valid within its finite scope](research/reviews/alternate-obtuse-p5q7-palette-cycle-hostile-2026-10-19.md):
266 palettes fail participation, 200 fail rational balance, and 453 pass;
all 453 pass the formal 2P+2Q corner-count test. Its one unit-incircle metric
pair is untileable by disjoint side-length sets. This supplies no alternate
plane tiling and no aperiodicity result. Both fixed design cycles are stopped.

Other preserved gaps include the four mixed balanced-heptagon words, the
one-T system with UNKNOWN feasibility and failed first-cut compression,
and the corrected private-dimer hexagon pair with neither plane existence nor
periodic escape proved. Their specified cocycle, aggregate-SMT, recursion,
bounded-quotient and charge mechanisms remain stopped under §5. Reopening
requires a materially new invariant or explicit global construction, rather
than another bounded negative search. The restricted five/four hexagon,
regular-pentagon/126–144, and two-length equiangular-hexagon theorems remain
partial results. Detailed mechanism records and the end-of-day handoff are
retained below.

## 2026-10-19 research restart: two changed gates

**Main objective remains unresolved.** The requested fresh Astra assessment
selected two independent mechanisms from the prior checkpoint. Neither has
produced a pair or an unrestricted impossibility proof. The finite results
below have fresh hostile reviews and are checkpoints, not final deliverables.

**Latest restricted theorem:** for the fixed A native word
`(0,1,2,0,3,4)` and **every** one of the 180 B words formed by permuting
`(0,0,1,1,2,3)`, with five pairwise distinct side-length parameters across
the pair (A uses five values; B uses four), a tileable pair admits a doubly
periodic tiling even when the original tiling uses partial contacts or
reflections. See the
[complete synthesis](research/lemmas/hexagon-five-four-all-words-periodicity-synthesis-sol-2026-10-19.md)
and [independent whole-proof hostile review](research/reviews/hexagon-five-four-all-words-synthesis-hostile-sol-2026-10-19.md).
The original two-convex-polygon objective is still unresolved.
The subsequent changed-word gates have now closed all seven
full-cover B dihedral orbits for this fixed A word (84 of 84 B words),
each at its own reviewed dependency level. A synthesis over all 180 B
words has passed [independent whole-proof hostile review](research/reviews/hexagon-five-four-all-words-synthesis-hostile-sol-2026-10-19.md); the 96
other words lack necessary full corner cover for a mixed edge-to-edge
source and use the reviewed monohedral escape after defect removal.
See the [synthesis](research/lemmas/hexagon-five-four-all-words-periodicity-synthesis-sol-2026-10-19.md)
and [exact orbit certificate](research/certificates/hexagon-five-four-all-words-orbits-sol-2026-10-19.json).
The resulting restricted theorem says every tileable pair in this fixed
A/multiset-B family has a doubly periodic tiling, including partial contacts,
reflections, and species omission in the original tiling. The original
arbitrary two-convex-polygon problem remains unresolved.

**§17 portfolio reset after the 180-word theorem.** The fixed five/four
hexagon family is a proved restricted structural exclusion, not an active
candidate. The one-chirality Hat and one-type Ammann Voronoi rules are
reviewed exact construction failures and stopped under §5. Wider hexagon
periodicity, generic source-to-two-convex decoding, and unrestricted
pair classification retain theorem-strength gaps; do not extend bounded
quotients or local coronas without a changed invariant. Current active
construction probes instead test new pentagon/heptagon angle palettes with
exact geometry and immediate periodic-escape audits. The global objective
is still open; negative restricted results do not justify stopping under
§19.

* **Five/four-color hexagon forced dimer.** Fix native length word
  `A=(0,1,2,0,3,4)` and let `B` range over all 180 permutations of
  `(0,0,1,1,2,3)`, with distinct numerical lengths across colors. In a
  trivalent edge-to-edge source containing both types, A's unique color-4
  side (native slot 5) must face another A color-4 side. Reflection across
  that side would require a third
  `(3,3)` corner at its side-3 endpoint, absent in both prototypes; hence
  every A has a unique midpoint-halfturn A mate. The complete **necessary
  native upper atlas** retains 84 B words with all 12 indexed corners
  covered; 96 lack that necessary cover. A full ten-edge combinatorial dimer
  boundary corona was enumerated. For `B=(0,1,1,0,2,3)`, seven upper-corona
  states remain and only the AA seam is certain. This does **not** exhibit a
  realizable polygon metric or a plane tiling, and it yields no global
  periodicity theorem. Stop this atlas at the missing angle/metric feasibility
  and certain-transition mechanism; do not enlarge quotient searches by
  default. [Finite record](research/searches/hexagon-five-four-forced-dimer-2026-10-19.md),
  [producer](research/searches/hexagon-five-four-forced-dimer-2026-10-19.py),
  [certificate](research/certificates/hexagon-five-four-forced-dimer-2026-10-19.json),
  [independent hostile review](research/reviews/hexagon-five-four-forced-dimer-hostile-review-2026-10-19.md).
* **Hat metatile whole-kite repartition.** In the exact assigned hat unions
  for initial H/T/P/F (32/8/16/16 kites), every connected union of at most
  eight full kites was checked for a strict convex five- or six-gon, and
  common two-class exact covers were enumerated. There are 98 eligible
  placements, three congruence classes, and 3,304 cover products using two
  classes globally with at least one cross-hat piece. Each of the three
  classes has a monohedral periodic carrier, so **every palette found is
  killed**. The initial metatile polygon outlines in the source script are
  area-mismatched proxies; no plane-source transfer is claimed for these
  assigned unions. The bounded exact gate is complete and independently
  hostile-reviewed valid. Stop this atomic bound absent a changed cut or
  source incidence. [Finite record](research/searches/hat-metatile-repartition-gate.md),
  [producer](research/searches/hat-metatile-repartition-gate.py),
  [certificate](research/certificates/hat-metatile-repartition-gate.json),
  [review](research/reviews/hat-metatile-repartition-hostile-review.md).

The bounded current primary-source check is in
[research/literature/two-convex-primary-boundary-2026-10-19.md](research/literature/two-convex-primary-boundary-2026-10-19.md).
It does not establish novelty of a future solution. The fresh Astra progress
assessment selected the exact metric gate described next.

**Second Astra steering and current metric gate.** A fresh progress assessor
observed that all-120-degree corners pass the fixture's native stars, yet
exact closure for both polygons forces `l1=l2=l3=l4`, violating the five
distinct-length hypothesis. This is a proved exact restriction of the
equiangular locus, not a general metric exclusion. The subsequent finite
support gate exhausted all `2^22` subsets of the signed-star atlas:
446 passed twelve-corner cover, seam continuation and one of the seven
dimer-corona cycles; seven were inclusion-minimal. Its first exact nonlinear
metric query, mask `33416`, returned **UNKNOWN** after its declared
30-second cap. The six other minimal supports were not queried. No
nonequiangular support was eliminated, and no local polygon witness was
found. [Gate record](research/searches/hexagon-five-four-metric-gate-2026-10-19.md),
[producer](research/searches/hexagon-five-four-metric-gate-2026-10-19.py),
[certificate](research/certificates/hexagon-five-four-metric-gate-2026-10-19.json).
The finite classification and nonlinear encoding passed
[fresh Sol hostile review](research/reviews/hexagon-five-four-metric-hostile-review-2026-10-19.md),
including an independent all-mask reconstruction. The UNKNOWN is not UNSAT;
the longer-timeout continuation remains stopped. The small exact-angle
witness hunt below supplied a new route around this solver block. An actual
plane tiling remains a much stronger separate obligation.

**Exact local metric witnesses and immediate periodic-escape audit.** A
changed exact experiment restricted each of the twelve native interior
angles to `{90,120,150}` degrees under the first minimal support's four star
equations and both polygon totals. It completed the whole declared domain:
609 angle assignments, 76 positive common closure cones and 39 cones with
five pairwise distinct side lengths. The first witness has shared lengths
`(1,2,3,sqrt(3),4)` and strictly convex A/B coordinates recorded in the
[grid record](research/searches/hexagon-five-four-angle-grid-2026-10-19.md)
and [exact certificate](research/certificates/hexagon-five-four-angle-grid-2026-10-19.json).
All seven formal dimer coronas for this metric embed as exact finite patches,
but A alone has a doubly periodic tiling. That periodic escape is an exact
[counterexample artifact](research/counterexamples/hexagon-five-four-angle-fixture-periodic-2026-10-19.md)
with [fresh Sol hostile review](research/reviews/hexagon-five-four-periodic-fixture-sol-review-2026-10-19.md).
Therefore the first pair is **falsified** for the main objective despite its
local geometry. The finite corona patches do not imply plane extension.

The other 39 exact cone representatives have a reviewed monohedral audit:
21 admit an explicit H1 periodic omission; the remaining 18 fail all three
Reinhardt types H1/H2/H3, and hence neither member tiles alone by the
[unrestricted monohedral hexagon classification](https://arxiv.org/abs/2508.01404).
[Classification record](research/searches/hexagon-five-four-39-omissions-2026-10-19.md),
[39-case certificate](research/certificates/hexagon-five-four-39-omissions-2026-10-19.json),
[fresh Sol hostile review](research/reviews/hexagon-five-four-39-omissions-hostile-review-2026-10-19.md).
The first of these 18 nevertheless has an exact **2A+2B doubly periodic
carrier**, so it too is falsified for the main objective. Its
[counterexample](research/counterexamples/hexagon-five-four-second-periodic-2026-10-19.md)
and [certificate](research/certificates/hexagon-five-four-second-periodic-2026-10-19.json)
passed [fresh Sol hostile review](research/reviews/hexagon-five-four-second-periodic-hostile-sol-2026-10-19.md).
The exact periods are `h=(1+sqrt(3)/2, 13/2-3sqrt(3))` and
`t=(4-4sqrt(3), 8-4sqrt(3))`; the four placements give 24 reversed
native-edge matches, and total area equals the positive lattice covolume.
The scheduled fresh Astra progress assessor recommended an exact rational
row-span test to determine whether this four-face carrier transfers from one
metric to the entire first-support angle family. The exact test found that
the proposed broad transfer **fails**: support rank 5, combined rank 6.
The carrier needs one extra independent angle relation, equivalently
`a2=b3` in native end-side corner indexing. Do not silently impose this on
every first-support realization. A conditional flat-torus theorem for this
codimension-one locus is in [the new lemma](research/lemmas/hexagon-five-four-conditional-family-transfer-2026-10-19.md),
with [exact computation](research/searches/hexagon-five-four-family-transfer-2026-10-19.py)
and [certificate](research/certificates/hexagon-five-four-family-transfer-2026-10-19.json).
It covers 18 of the retained 39 metrics, including 13 from the nonmonohedral
subset, and passed [fresh Sol hostile review](research/reviews/hexagon-five-four-conditional-family-transfer-hostile-sol-2026-10-19.md).
At this checkpoint five exact local metric representatives remained without
a known periodic escape. Their mandatory color-4 AA dimer coronas then
received the narrow geometry audit below; all five are now closed by the
[later conditional periodic-escape theorem](research/lemmas/hexagon-five-four-ete-chain-periodic-escape-2026-10-19.md).

**Five residual mandatory-corona gate.** For exactly retained grid rows
`15,16,23,26,31`, every one of the seven formal ten-edge color-4 AA dimer
coronas was tested with its own exact metric, for 35 closed cases. Each row
admits exactly formal corona 6 as an exact gap-free, nonoverlapping ten-tile
patch; the other 30 fail exact identity, angle or overlap tests. The five
survivors share native contacts `A0/B0, A1/B2, A2/B4, A3/A3, A4/B5` and
`B5/B0` at the central junction, with the AA private slot-5 halfturn seam.
[Finite record](research/searches/hexagon-five-four-five-residual-coronas-2026-10-19.md),
[producer](research/searches/hexagon-five-four-five-residual-coronas-2026-10-19.py),
[certificate](research/certificates/hexagon-five-four-five-residual-coronas-2026-10-19.json).
The whole 35-case gate passed [fresh Sol hostile review](research/reviews/hexagon-five-four-five-residual-sol-review-2026-10-19.md),
including independent exact polygon-intersection reconstruction. The shared
contacts motivate one exact propagation/holonomy attempt. The two forced
AA halfturn seams at native A slots 3 and 5 compose to a fixed translation;
the translated ten-tile coronas form a compatible, nonoverlapping
bi-infinite strip for all five exact metrics in a bounded projection check.
[Strip computation](research/searches/hexagon-five-four-corona-translation-2026-10-19.py),
[certificate](research/certificates/hexagon-five-four-corona-translation-2026-10-19.json),
and [fresh Sol hostile review](research/reviews/hexagon-five-four-translation-strip-review-2026-10-19.md).
This is a connected bounded-width periodic **packing**; its hole-free or
two-boundary topology is not proved. It is not a plane tiling or a periodic
escape. A finite exact comparison of same-strip boundary chains found both
have ordered native word `B2,B0,B5,B4` with four distinct lengths and
termwise opposite vectors. No direct whole-boundary match exists under the
160 tested translation/halfturn/reflection/glide correspondences across the
five rows. [Exact obstruction record](research/searches/hexagon-five-four-strip-boundary-completion-2026-10-19.md),
[certificate](research/certificates/hexagon-five-four-strip-boundary-completion-2026-10-19.json),
[diagnostic SVG](research/figures/hexagon-five-four-strip-boundaries-row15-2026-10-19.svg).
This same-strip obstruction passed [fresh Sol hostile review](research/reviews/hexagon-five-four-boundary-completion-sol-review-2026-10-19.md).
Connector
bands, alternative strip types and arbitrary plane tilings remain outside;
do not enlarge patches or torus searches by default.

**One-B collar completion gate.** Because all eight exposed strip edge
orbits are B sides, a single periodic layer of B polygons matched full-edge
to them was exhaustively tested with both endpoint assignments and both
orientation determinants. Rows 15 and 16 had respectively 576 and 64
complete attachment assignments, all with exact overlaps. Rows 23,26,31
have at least one exposed orbit with no compatible B placement even before
combining attachments. No one-layer B collar survives. [Finite
record](research/searches/hexagon-five-four-one-b-collar-2026-10-19.md),
[producer](research/searches/hexagon-five-four-one-b-collar-2026-10-19.py),
[certificate](research/certificates/hexagon-five-four-one-b-collar-2026-10-19.json).
Sol's independent hostile review reproduced every compatibility flag and
the 576 and 64 complete assignments, and validated the finite gate's
periodic overlap and transverse-wrap checks.
[Review](research/reviews/hexagon-five-four-one-b-collar-hostile-sol-review-2026-10-19.md),
[independent verifier](research/reviews/verify_hexagon_five_four_one_b_collar_sol.py).
A collar failure does not exclude
other species, partial contacts, multiple layers, a different strip, or
arbitrary plane tilings. Reopen only with a concrete changed interface
mechanism, not a larger layer count by default.

**Five/four residual hexagon branch stopped as blocked by the 16:22 UTC
Astra assessment.** The exact missing step is an unrestricted plane
extension or exclusion mechanism for the five retained local metrics.
The corona, strip packing, direct strip matching, and one-B collar gates
prove neither. No current invariant supplies global forcing, and deeper
finite collars would repeat bounded evidence. Preserve the results above;
reopen only for a materially new theorem or construction. This is a
branch stop under protocol §5, while the overall search continues under
§19.

**Changed Hat atom construction gate.** To change the old whole-kite atom
model, each of the eight exact kites in one Hat was split along its symmetry
diagonal, giving sixteen exact triangular atoms. All `2^16-1=65,535`
nonempty atom subsets were tested for connected strict convex five- or
six-gon shape, then every two-class exact partition of the single Hat was
tested. The completed finite domain has 13 eligible pentagons in five
congruence classes, no hexagons, and **no two-class cover**.
[Gate record](research/searches/hat-halfkite-convex-partition-gate.md),
[producer](research/searches/hat-halfkite-convex-partition-gate.py),
[certificate](research/certificates/hat-halfkite-convex-partition-gate.json),
[independent boundary checker](research/searches/check-hat-halfkite-convex-partition-gate.py).
[fresh Sol hostile review](research/reviews/hat-halfkite-convex-partition-hostile-review.md).
The review found the only complete cover uses one class and whole kites.
This excludes only the exact half-kite
atomic partition, not arbitrary cuts or cross-hat partitions. Do not
refine the grid by default.

**Hat original-boundary-vertex chord gate, independently Sol-reviewed.** A changed-cut
test permits straight noncrossing chords between the 13 genuine vertices
of the exact Hat outline, without retaining kite or half-kite atom edges.
For a dissection by `d` such chords, total face-side incidence is
`13+2d`; if every face is a strict convex five- or six-gon then
`13+2d >= 5(d+1)`, forcing `d<=2`. The producer exhausted all
`1+65+1365` zero-, one-, and two-chord combinatorial choices and found
**no** complete convex five/six partition, hence no two-class cover in
this exact domain. The independent review checked the creator-source
coordinates, direct chord-pair enumeration and the short four-reflex-corner
obstruction. Arbitrary cut endpoints and cross-Hat partitions remain outside.
[Producer](research/searches/hat-original-vertex-chord-gate.py),
[certificate](research/certificates/hat-original-vertex-chord-gate.json),
[record](research/searches/hat-original-vertex-chord-gate.md),
[independent checker](research/searches/check-hat-original-vertex-chord-gate.py),
[hostile review](research/reviews/hat-original-vertex-chord-gate-sol-review.md).

**Hat one-junction four-spoke gate, independently Sol-reviewed.** A second changed-cut
topology places one arbitrary interior Steiner point `O` and joins it to
the four original reflex vertices `0,4,8,11`. The four sectors have at
most `6,6,5,4` genuine sides, since the boundary arcs contain
`4,4,3,2` edges. The short sector `[11,12,0,O]` is always a quadrilateral
or simpler, so this topology cannot yield a partition entirely into
convex five/six-gons. Any convex quadrilateral would also have a periodic
monohedral tiling. The checker derives the exact convexity region for `O`
and passes; [Sol's independent hostile review](research/reviews/hat-four-spoke-junction-sol-hostile-review-2026-10-19.md)
confirms the side-count and convexity claims. This closes the specified
one-junction fan for all real `O`, not arbitrary Steiner networks.
[Gate record](research/searches/hat-four-spoke-junction.md),
[checker](research/searches/check-hat-four-spoke-junction.py).

**Hat two-junction changed-cut incidence, corrected and Sol-reviewed.**
A cut tree with four reflex-vertex boundary leaves and two interior trivalent
junctions has two noncrossing planar topologies. The first enumeration
wrongly disallowed flat sectors at reflex boundary leaves and failed
Sol review. Sol gave an exact flat split at Hat vertex 8: its 270-degree
angle becomes 180 and 90 degrees. The corrected abstract domain has
`2 * 16 * 3^4 = 2592` cases and 32 passing signatures in one topology;
ten do not need the originally claimed forced interior flat. The other
topology still has a sector with at most four sides. A subsequent exact
real-polynomial convexity gate has 11 SAT and 21 UNSAT sector systems;
all 11 SAT systems are UNSAT under at-most-two congruence classes, with
all cyclic and reversed vertex bijections. This is a solver-backed
exclusion of this specified topology, not a proof about arbitrary cuts
or plane tilings. Independent Sol replay and graph review passed.
Stop this topology; do not grow Steiner count
without a new incidence mechanism. [Corrected incidence record](research/searches/hat-two-junction-incidence-gate-2026-10-19.md),
[producer](research/searches/hat-two-junction-incidence-gate-2026-10-19.py),
[certificate](research/certificates/hat-two-junction-incidence-gate-2026-10-19.json),
[original Sol hostile review](research/reviews/hat-two-junction-incidence-sol-review-2026-10-19.md),
[geometry gate](research/searches/hat-two-junction-geometry-2026-10-19.md),
[geometry producer](research/searches/hat-two-junction-geometry-2026-10-19.py),
[geometry certificate](research/certificates/hat-two-junction-geometry-2026-10-19.json),
[fresh Sol hostile review](research/reviews/hat-two-junction-geometry-sol-review-2026-10-19.md).

**17:22 UTC fresh Astra progress assessment.** The assessor found no surviving
construction satisfying both plane existence and unrestricted shape-only
forcing. It recommended two new first gates, now assigned to separate Sol
workers: test whether the five residual exact hexagon metrics have a
universally defined, nonbranching, noncrossing AA dimer chain in every
unrestricted tiling, starting with exact local counterexamples; and test a
declared finite affine contact-charge ansatz uniformly over the continuous
offset intervals of the fixed pentagon/heptagon metric. These reopenings
are justified only by a concrete chain-topology invariant or an offset-uniform
inequality, respectively. Stop the first if propagation is undefined or
branching/crossing is possible; stop the second if contact enumeration is
incomplete, the ansatz is infeasible, or boundary control fails. Do not
replace either with deeper finite collars or increasing polynomial degree.
Neither recommendation itself establishes a pair or an impossibility theorem.

**Spectre corner-mean Voronoi changed-source gate, Sol-reviewed.**
Use the genuine smooth, strictly chiral Spectre source with the exact
placements of its Tile(1,1) skeleton from the primary substitution.
Place one site at the mean of the 14 fixed template points. A level-3
Delta supertile has 559 supports; exact separation and covering bounds
give site separation at least `1/2` and covering radius `5/2`.
Three complete interior Voronoi cells, with source-boundary margin
greater than 13 and cell radius below 4, have respectively 7, 5, and
6 sides. Thus this fixed one-site rule yields at least three convex
congruence classes in a genuine plane source; it cannot supply the pair.
The independent Sol review replayed the recurrence and certified the
complete-neighbor argument, including checks against all 558 other sites.
Other site rules and shape-only forcing
remain open. [Report](research/searches/spectre-voronoi-first-gate-2026-10-19.md),
[producer](research/searches/spectre-voronoi-first-gate-2026-10-19.py),
[certificate](research/certificates/spectre-voronoi-first-gate-2026-10-19.json),
[retained author source](research/sources/spectre-author-2026-10-19.js),
[Sol hostile review](research/reviews/spectre-voronoi-first-gate-sol-review-2026-10-19.md).

**Offset-uniform P/Q first gate stopped, Sol-reviewed.** A declared
two-tile conservative affine-flux ansatz on the complete pairwise sliding
contact domains cannot have a positive surplus on every independent-side
product state: a reflected same-species full-side contact fixes the rooted
state under exchange and forces its antisymmetric scalar flux to zero.
Assigning such a formal contact independently to every side leaves zero
surplus. The formal coronas need not satisfy joint corner angles, so this
does not rule out mixed tilings or a discharging rule on jointly realizable
states. Resume only with explicit simultaneous corner and side-partition
constraints and a changed formula, not a larger pairwise LP.
[Gate](research/searches/pentagon-heptagon-offset-affine-gate-2026-10-19.md),
[verifier](research/searches/pentagon-heptagon-offset-affine-gate-2026-10-19.py),
[Sol review](research/reviews/pentagon-heptagon-offset-affine-sol-review-2026-10-19.md).

**Unrestricted AA-chain first gate: recognition blocked.** All five residual
metrics admit exact three-tile, disk-complete flat-host patches splitting
an interior point of A5 between two right-corner exterior tiles. All four
ordered AA/AB/BA/BB exterior species assignments pass in every row (20 exact
patches). Thus the edge-to-edge atlas's mandatory full-side AA5 mate is
not an unrestricted local rule. These patches are not proved plane-extendible
and do not refute universal chains in actual plane tilings. The precise gap
is exclusion of all split-side alternatives, or a new unique noncrossing
chain decoder through them. A defect-free limit supplies a different tiling
and does not transfer a universal chain to every original tiling. Stop this
route before collars. [Scoped record and proof](research/searches/hexagon-five-four-unrestricted-chain-gate-2026-10-19.md),
[producer](research/searches/hexagon-five-four-unrestricted-chain-gate-2026-10-19.py),
[exact certificate](research/certificates/hexagon-five-four-unrestricted-chain-gate-2026-10-19.json),
[independent Sol hostile review](research/reviews/hexagon-five-four-unrestricted-chain-sol-review-2026-10-19.md).
The review passed the local claim and preserved the plane-extension gap.

**17:52 Astra steering: edge-to-edge periodic escape closes five exact
hexagon metrics, Sol-reviewed.** The unrestricted split-side patches above
block universal recognition in every tiling, but the main objective is
already falsified by the existence of any periodic admitted tiling. For
each residual row 15,16,23,26,31, assume a plane tiling and pass to the
reviewed defect-free edge-to-edge trivalent limit. The complete necessary
native atlas has seven A5 dimer coronas; exact geometry eliminates six,
forcing corona6 at every A, including reflected placements. It gives
same-slot midpoint-halfturn AA seams at both A3 and A5. Their degree-two
proper chains have a common A-carrier period; uniform A occurrence bounds
complementary band widths. The reviewed finite-placement/one-dimensional
SFT argument supplies periodic B fillings with one synchronized nonzero
period. Thus each of these five pairs, **if tileable**, has a periodic
escape. No plane existence is inferred. The Sol review independently
regenerated the atlas and all 35 exact corona checks, then audited the
chain and band proof. These five metrics are no longer candidate pairs.
[Theorem](research/lemmas/hexagon-five-four-ete-chain-periodic-escape-2026-10-19.md),
[Sol hostile review](research/reviews/hexagon-five-four-ete-chain-sol-review-2026-10-19.md).

**16:52 UTC fresh Astra steering and branch stops.** The second scheduled
30-minute progress assessor found theorem-strength gaps in the
pentagon/heptagon, directed Penrose inventory, Method 3 cross-parent, and
Hat dissection branches. The first has no mixed plane-extension mechanism;
the second has no geometric substitution-compatible partition or intrinsic
decoder; the third has a reflected periodic parent escape and no global
cross-parent saturation theorem; the fourth has closed specific cut
topologies but no unrestricted shape decoder. These branches are stopped
under protocol §5. Their exact restricted results remain above. Do not
increase finite patch, collar, atom, Steiner, or source radius by default.
The overall objective remains active under §19.

Two genuinely changed gates are assigned to separate Sol developers.
First, place one site near native kite 0 in every occurrence of a genuine
infinite Hat substitution tiling and use its unweighted Voronoi cells.
Convex plane existence follows from a Delone source, but the first gate
requires a **proved complete substitution collar** for all possible cell
neighbors and a two-congruence-class test over the specified two-parameter
site disk. Periodic omission and an intrinsic decoder for every output
tiling remain separate. Second, seek an unbounded bounded-distance
corner-transport certificate on the fixed tangential pentagon/heptagon
metric. Local contact states must include reflections and partial
contacts, and be complete before an LP or flow claim. A rational positive
surplus would contradict plane existence by disk amenability; a feasible
stationary balance or unproved state completeness stops this gate. Neither
direction currently supplies the requested pair or a universal theorem.

**Corner-transport exact blocker, independently Sol-reviewed.** For the
fixed tangential pentagon/heptagon metric, a complete two-tile segment
contact needs a real sliding offset in addition to native sides,
reflection determinant and endpoint order. An exact Q2/Q2 partial-contact
family has offsets `0<t<2/sqrt(3)`; its endpoint displacement varies while
the discrete native-contact label and pointwise angular completion remain
the same. This does not show those local completions coexist in a whole
tiling. The proposed rational flow LP cannot be certified from a finite
native label atlas without either a proved finite joint-state quotient or
inequalities uniform in all real offsets. No such quotient or transport
inequality was obtained, so this branch stops at the declared blocker;
there is no no-tiling claim. A different finite flow method could still
exist. [Analytic record](research/searches/pentagon-heptagon-corner-transport-blocker-2026-10-19.md),
[hostile review](research/reviews/pentagon-heptagon-corner-transport-sol-hostile-2026-10-19.md).

**Hat Voronoi disk gate, independently Sol-reviewed exact exclusion.** The
developer found three interior occurrences in an actual level-3 H Hat
supertile whose proposed Voronoi cells have respectively five, six, and
seven sides for every site parameter in the specified closed disk.
Exact rational interval subdivisions cover the whole disk in 937
serialized accepted boxes;
each witness is more than 10 native units from every exposed boundary of
the actual union of 1,156 Hat supports, exceeding the claimed `2R+2rho`
neighbor margin. The independent review checked the creator substitution
against the retained recurrence, genuine whole-Hat support disjointness,
source occurrence, local-neighbor cutoff and exact interval replay. This
excludes exactly this two-parameter one-site-per-Hat Voronoi family from
producing two classes, despite its automatic convex plane existence.
It will not exclude other site rules or arbitrary two-polygon pairs.
[Producer](research/searches/hat-voronoi-existence-gate-2026-10-19.py),
[certificate](research/certificates/hat-voronoi-existence-gate-2026-10-19.json),
[report](research/searches/hat-voronoi-existence-gate-2026-10-19.md),
[hostile review](research/reviews/hat-voronoi-existence-sol-hostile-2026-10-19.md).

**2026 concave-pair convex-exchange source gate, Sol-reviewed and blocked.** The
recent AH/BH and AT/BT Hat/Turtle-derived source supplies unmarked concave
plane tilings by substitution, but its own paper leaves unrestricted
aperiodicity of those concave pairs open. The archive supplies no exact
two-convex cross-boundary exchange topology or geometry generator. An
exact reconstructed native Type-5 convex pentagon is a periodic
monohedral carrier, so retaining it as either proposed class would fail
immediately. The paper's Mystic exchange remains nonconvex. This is an
exact source-reconstruction and missing-topology blocker, not a proof
that no convex exchange exists. [Source audit](research/literature/sugimoto-concave-pair-convex-exchange-gate-2026-10-19.md),
[Sol primary-source review](research/reviews/sugimoto-concave-pair-convex-exchange-sol-review-2026-10-19.md).

**Changed-source convex fusion obstruction.** Every convex polygon with a
finite dissection into centrally symmetric convex atoms (including arbitrary
parallelograms) is itself centrally symmetric: oriented boundary lengths
cancel direction by direction, including at T-junctions. A centrally
symmetric four- or six-gon tiles periodically by itself. If both members
have at least eight genuine sides, an exact Euler count on large square
clippings rules out any plane tiling, even with partial contacts. Thus no
pair obtained through **convex finite fusions of parallelogram atoms** can
meet the objective, with no bound on fusion size. This restricted theorem is
also a complete no-go theorem for **any pair of centrally symmetric convex
polygons**, regardless of how they were made. It is still only a proper
subclass of the main problem. The proof is
[here](research/lemmas/convex-parallelogram-fusion-periodic-escape-2026-10-19.md),
with [symbolic checker](research/searches/check-convex-parallelogram-fusion-2026-10-19.py),
[certificate](research/certificates/convex-parallelogram-fusion-2026-10-19.json),
and [fresh Sol hostile review](research/reviews/convex-parallelogram-fusion-periodic-escape-sol-hostile-review-2026-10-19.md).
Arbitrary cuts through atoms and non-centrally-symmetric atoms are outside
the theorem; it does not resolve the unrestricted problem. The scheduled
fresh Astra assessor was invoked at about 16:22 UTC to steer the next round.
It recommended two changed gates now assigned to separate Sol implementers:
an exact `(60,105,115,125,135)` pentagon / `(150,150,120,120,120,120,120)`
heptagon balanced-corner metric test with immediate monohedral and mixed
periodic audit; and an asymmetric Penrose-triangle substitution inventory
`SC=CM` with a required explicit convex two-class partition topology.
Angle balance and inventory equations alone do not establish plane
existence or shape-only forcing. The new branches stop before patch
enlargement if their geometric or intrinsic-decoder mechanisms fail.

**Pentagon/heptagon first gate, independently Sol-reviewed.** For the
specified angle orders, an exact tangential metric exists and the full
indexed local star census includes three-tile stars, higher-valence stars,
and T-junctions. The pentagon cannot tile alone: every 115-degree corner
requires two 60-degree corners at a P-only vertex, while each P supplies
only one. A heptagon cannot tile alone by the planar side-count bound.
The balanced four-star skeleton does not force equal species densities;
the full incidence equations permit `q <= p <= 3q` and give zero density,
not local absence, for one optional star. A one-P/one-Q whole-edge flat
torus is analytically impossible in every metric of these angle orders:
no two P sides are antiparallel, so all five must meet Q; all Q side
directions are congruent modulo 30 degrees while P side directions are
not. An exact finite enumeration checked 10,395 pairings. No infinite
extension mechanism or candidate is established, and this local route
stops before patch enlargement. [Finite record](research/searches/pentagon-heptagon-astra-first-gate-2026-10-19.md),
[producer](research/searches/pentagon-heptagon-astra-first-gate-2026-10-19.py),
[certificate](research/certificates/pentagon-heptagon-astra-first-gate-2026-10-19.json),
[hostile review](research/reviews/pentagon-heptagon-astra-first-gate-sol-hostile-2026-10-19.md),
[independent verifier](research/reviews/pentagon-heptagon-first-gate-sol-independent-2026-10-19.py).

**Directed Penrose triangle inventory, independently Sol-reviewed.** Exact reconstruction
of the four chirality-state source substitution gives
`S=[[1,1,0,1],[1,1,1,0],[1,0,1,0],[0,1,0,1]]` and any two-column
nonnegative integer intertwiner `SC=CM` must have each column balanced
between the two chiralities of each triangle type. The minimal balanced
inventories have only two triangle atoms per output and therefore yield
convex triangles/quadrilaterals with monohedral periodic escape. Larger
matrix solutions exist, but no substitution-compatible convex two-class
partition topology or intrinsic decoder was found. Balanced chirality
does **not** force central symmetry: an exact convex two-triangle kite
provides a counterexample. This matrix-only gate stops without a geometric
candidate or cluster census. [Exact record](research/lemmas/penrose-directed-triangle-inventory-gate.md),
[producer](research/searches/penrose-directed-triangle-inventory.py),
[certificate](research/certificates/penrose-directed-triangle-inventory.json),
[hostile review](research/reviews/penrose-directed-triangle-inventory-sol-review.md).
The review confirmed the restriction and exposed three wording/comment
issues, now repaired; no geometric candidate was claimed.

**Three-convex-source reduction first gate, independently Sol-reviewed.** The 2025
three-convex-tile source excludes reflections in its aperiodicity setting;
it has a reflected periodic parent tiling. Any parent-local decomposition
that can be carried equivariantly to that periodic tiling leaves a
periodic tiling by its unmarked child shapes. This kills parent-contained
two-class repairs before a metric search. An exact reconstruction of the
source Method 3 children at `t=3/5`, with an all-parameter proof for
`0<t<1`, gives a separate cross-parent gate:
every child side has an endpoint of at least 120 degrees, while every
child angle is at least 75 degrees. Thus two whole children cannot meet
along a side and form a convex fusion: at one endpoint the sum exceeds
180 degrees. The audit also reports all six within-parent pair fusions
failing. These source-specific statements passed
[fresh Sol hostile review](research/reviews/sugimoto-method3-two-class-first-gate-sol-hostile-review-2026-10-19.md);
multiple-child cross-parent exchanges remain outside. The source
paper's forcing claim is conditional, so it supplies no unrestricted
transfer of aperiodicity. [Gate record](research/searches/sugimoto-method3-two-class-first-gate-2026-10-19.md).

**Method 3 saturation followup, independently Sol-reviewed.** A proposed propagation
rule says a shared child edge whose endpoint sector sum exceeds 180 degrees
must have that endpoint swallowed into the interior of any convex fusion.
The exact Method 3 incidence proves no nontrivial convex fusion of any
number of its five children remains inside one source parent. Some forced
external 120/90-degree child sectors are geometrically legal, so this
does not propagate to an all-source impossibility theorem. A separate exact
periodic honeycomb construction shows the generic inference from local
angle excess to infinite fusion is false: three convex children can form
a finite convex hexagon despite a 240-degree pair at each interface.
[Scope and counterexample](research/lemmas/sugimoto-method3-saturation-scope-2026-10-19.md),
[hostile review](research/reviews/sugimoto-method3-saturation-scope-sol-hostile-review-2026-10-19.md).

**Method 3 external-incidence gate, independently Sol-reviewed.** A changed holonomy
attempt begins at the forced external sector of the reviewed saturation
lemma. At each 240-degree X8/X10 notch, five distinct 120-degree parent
corners give locally nonoverlapping placements; at each 270-degree X1/X5
notch, four distinct 90-degree parent corners do. The exact 18-case
separating-axis audit and an independent 450 child-pair projection check
both passed. This multiplicity prevents a
deterministic first-collar transition from the local data alone. It does
not prove all alternatives extend to genuine infinite chiral source
tilings, and no convex cross-parent fusion or holonomy theorem is claimed.
[Gate](research/lemmas/sugimoto-method3-external-incidence-gate-2026-10-19.md),
[verifier](research/searches/sugimoto-method3-external-incidence-gate-2026-10-19.py),
[hostile review](research/reviews/sugimoto-method3-external-incidence-sol-review-2026-10-19.md).

**Independent pentagon obstruction, Sol-reviewed.** An exact tangential
pentagon with angles `(100,100,100,100,140)` has locally feasible mixed
stars with regular hexagons, but its four 100-degree corners would each
require a different pentagon 140-degree corner. The induced directed growth
graph has outdegree four and indegree one, implying impossible exponential
tile growth within a linearly growing disk. A separate explicit 100/140
pentagon-hexagon pair has no vertex star at all. Both are restricted
non-tilability branches, not candidates; the regular hexagon has a periodic
monohedral tiling regardless. [Growth lemma](research/lemmas/pentagon-regular-hexagon-corner-expansion-2026-10-19.md),
[empty-star lemma](research/lemmas/pentagon-hexagon-100-140-angle-obstruction-2026-10-19.md),
[hostile review](research/reviews/pentagon-angle-and-corner-expansion-sol-review-2026-10-19.md).

**Problem status: unresolved.** No exact aperiodic pair or complete unrestricted
impossibility theorem meets [the acceptance criteria](research-problem.md).
**Checkpoint:2026-10-15 12:31 UTC. Main objective unresolved. Reviewed: arbitrary-partner six-distinct hexagon periodic escape; ALL hexagon pairs in which EACH member has at least five distinct numerical side lengths admit a doubly periodic escape; unrestricted Y-family untileability; full arbitrary-context-cut receiving-hexagon obstruction with mark-local donors/splits. Arbitrary physical splits are also excluded on the mark-local-donor topology; construction must change mechanism.**
The unique-B-star and complete complementary two-angle hexagon families
admit periodic escapes whenever tileable. The complementary three-angle
result covers distinct, non-120 angles on its stated resonance domain. The original acute/obtuse pentagon native
words are untileable at every metric; the reordered words have an exact
three-equality tileability criterion and a four-tile periodic carrier.
These are restricted family results, not a global impossibility theorem.

**Research frontier, updated 2026-10-15:** the unrestricted objective remains unresolved;
no construction meets all acceptance criteria. Individual branch results are checkpoints. Source-only or local
objects below are not aperiodic pairs. Historical incremental notes are
[archived](research/searches/discovery-log-2026-10-13-working-history.md).

**Previous Ammann family gate:** the fixed directed-offset Ammann topology is now
classified: all admissible two-shape realizations are the midpoint/common-
height family with periodic omission. [Exact closure and review](research/lemmas/ammann-directed-offset-three-plus-one-obstruction-2026-10-14.md)
are preserved; the two-convex-polygon target remains unresolved.

## Construction: arbitrary cut contexts are now closed (2026-10-15)

**Proved and independently hostile-reviewed VALID:** in the unit Ammann
thin/thick three-sector receiving-quad construction, mark-local donor
triangles and mark-local edge splits cannot produce one congruent receiving
hexagon, even when every proper two-corner truncation cut varies arbitrarily
by context. [Self-contained theorem](research/lemmas/context-dependent-receiving-hexagon-obstruction-2026-10-15.md),
[first audit](research/reviews/context-dependent-receiving-hexagon-hostile-2026-10-15.md),
[second independent audit of the contributed exceptional branch](research/reviews/context-dependent-receiving-hexagon-second-hostile-2026-10-15.md).
Unique36/72 angle vertices identify opposite retained diagonals, forcing
mX=mY=1/2. Generic wedge congruence reconstructs identical donors, whose thin
quad requires m>sqrt(5)/4; the exceptional beta18 branch violates the thick
Y-head convexity bound. No solver or bounded search is a proof dependency.
This supersedes proposals to vary only truncation cuts, including external
cut pairs. It is NOT a theorem about arbitrary pentagon/hexagon pairs.

**Stronger closure, now independently reviewed VALID:** allowing EACH physical
edge split to depend arbitrarily on context also fails, while donor triangles
remain mark-local. [Short standalone proof](research/lemmas/context-dependent-split-receiving-hexagon-obstruction-2026-10-15.md),
[fresh independent Astra audit](research/reviews/context-dependent-split-receiving-hexagon-astra-hostile-2026-10-15.md).
A thick Y receiver has retained72 at BOTH endpoints, forcing its split and
the common72opposite diagonal to1/2. The thick X tail then has its own forced
midpoint. Its same-X-tail native turn is strictly negative for the entire
0<beta<36 domain, by a positive polynomial identity. The symbolic checker
reconstructs all16endpoint forms, the independent diagonal equations and
the universal rational identity. No adjacency census, metric sampling or
beta18exception is needed. Thin split D36 remains free algebraically but
cannot repair the failing thick quad. The common physical split is inherited
by the adjoining donor and receiver, so neighbor-context splits are covered.

**Construction frontier:** stop all cut/split-only searches on this topology.
A genuine escape must change donor triangles by context, retained opposite
vertex incidence, source geometry or the single receiving-H requirement.
The fresh11:00weighted-Voronoi gate has now been executed and excluded
on its entire stated small weight box, as recorded below. Fresh11:30Astra
completed the hat-cycle construction gates below; no candidate pair survived.

**Falsified auxiliary guess:** the universal thick cross-tail M-angle bound
(90,108) is false for strict precursors. The [exact counterexample](research/counterexamples/offnormal-cross-tail-m-angle-2026-10-15.md)
is retained and is not used in the new proof. Strict precursor fixtures are
controls, not two-shape constructions.

## Day-end handoff complete (user request, 2026-10-15)

The user requested the day-end wrap at 11:56 UTC. All subagents have finished
and stopped writing. Construction and exclusion tracks are closed for this
session: proved results, completed experiments, and unresolved boundaries
are distinguished below. The final [Astra direction note](research/searches/astra-direction-2026-10-15-1200.md)
records concrete restart obligations. No new research search is running.
The research changes and this log are staged for the next commit; no actual
commit or push was created during this handoff.

**Verification: all 423 registered checks passed across the day-end runs.**
The extra frozen 420-check full replay received SIGTERM (exit 143) after
330 passing checks, with no reported mathematical failure. Its remaining
90 checks were then replayed successfully, exit 0. The final theorem's two
certificate producers and independent verifier also passed separately.
The exact union of passing script names equals the current registry:
80 certificate pairs and 343 verifiers. No uninterrupted full 420- or
423-check replay is claimed.

- [Interrupted replay: 330 passes](research/reviews/day-end-420-full-registry-replay-2026-10-15.txt).
- [Successful continuation: 90 passes](research/reviews/day-end-remaining-replay-2026-10-15.txt).
- [Final theorem: three passes](research/reviews/day-end-final-three-replay-2026-10-15.txt).

The earlier [full 400-check replay](research/reviews/shared-five-length-full-registry-replay-2026-10-15.txt)
also passed. Changed Python/JSON files parse, local Markdown links resolve,
and changes are confined to the discovery log and research artifacts.
The main problem remains unresolved. No construction meets the acceptance
criteria, and no unrestricted impossibility theorem is claimed.

## Post-review corrections and authorized publication checkpoint

After the day-end staging, a fresh Astra pre-commit reviewer approved the
work as a research checkpoint, with two documentation corrections. Those
corrections are now applied: the common-five theorem links the completed
unequal-adjacent case, and the six/five separation-two proof records its
completed VALID review and bounded novelty record. The older six/five
frontier paragraph also points to the stronger current conclusions.

The [unified hexagon statement and proof map](research/lemmas/hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md#unified-statement-and-proof-map)
now states both principal results, their exhaustive branches and review
links. It separates one guaranteed nonzero period from a rank-two lattice;
no assertion of exactly rank one or a second period in every branch is
introduced. The combined necessary condition is d(A)<=5, d(B)<=5, and
min(d(A),d(B))<=4. Pentagon-containing pairs remain unresolved.

The reviewer independently reran the final 11,160-word verifier and checked
exact 423-name coverage in the day-end logs. It found no blocking error in
the principal arguments audited, while recommending external scrutiny and
a broader novelty search before a focused hexagon paper. Publication
worthiness remains provisional, and the project is not claimed close to a
solution. The user subsequently authorized these documentation corrections,
commit, and push. This follow-up changes exposition only; the proof code,
certificates, and previously recorded verification outcomes are unchanged.

## Final hexagon exclusion: each member has at least five numerical lengths

**Independently hostile-reviewed VALID:** unrestricted plane tileability of
any pair of genuine convex hexagons, EACH with at least five distinct
numerical side lengths, implies an admitted DOUBLY periodic tiling by the
same unmarked shapes. Reflections, partial contacts and species omission
remain permitted. [Complete corollary and final theorem](research/lemmas/hexagon-five-unequal-adjacent-periodicity-2026-10-15.md),
[fresh review](research/reviews/hexagon-five-unequal-adjacent-hostile-2026-10-15.md),
[no-author-import verifier](research/reviews/hexagon-five-unequal-adjacent-independent-2026-10-15.py).

The final unequal-palette adjacent branch exhausts11,160raw words. Twelve
residual words give three ordered classes and exactly five actual-support
cases: three have positive four-face tori, two have connected certain-edge
corona propagation. Independent reconstruction checks the full22,680gluing
domain, both retained witnesses and all12augmented rational identities.
No solver infeasibility or bounded negative torus search proves this result.

Together with the arbitrary-partner six-distinct theorem, any hypothetical
aperiodic hexagon pair has no six-distinct member and at least one member
with at most four numerical side lengths. Pentagon-containing pairs and
this remaining hexagon region are unresolved. Novelty is limited to the
[bounded primary-source search record](research/literature/hexagon-six-five-boundary-2026-10-15.md);
no universal priority claim is made.

## Construction track1130: completed experiments, no surviving candidate

The [fresh direction note](research/searches/astra-direction-2026-10-15-1130.md)
records completed fixed-frame and interior-cycle hat experiments. Two exact
strict convex source partitions exist: seven pieces(3P+4Q)and eight pieces
(5P+3Q). They are precursors ONLY, with no common-P/Q congruence. Exact
support determinants, pairwise separation, oriented boundary-chain
cancellation and area checks passed; retained outputs are linked in the note.
All EIGHT specifically named necessary-angle domains returned Z3UNSAT within
60000ms caps. Their cyclic/reflected correspondences, source vertex budgets,
T180budgets and interior360budgets are explicit. These are UNREVIEWED finite
solver evidence, not certified construction-impossibility theorems. Their
metric and decoder gates were NOT launched. The linear deformation diagnostic
is also exact but unreviewed and limited to its fixed frames/correspondences.

The original six-native-spoke5P+2Qring has an author elementary angle/arm
obstruction for b!=1; b1 inherits a periodic source escape. That argument is
retained in the note and not promoted to a fresh-reviewed stable theorem.
All task processes finished. No viable new two-shape point exists. Restart
only with a changed source corner-budget/cross-source incidence and an
EXACT angle-feasible two-class complex; do not replay named failed variants.

## ALL common-five-length hexagon pairs now excluded

**Proved, independently hostile-reviewed VALID, exactly certified:** two
genuine convex hexagons having the SAME five numerical side lengths admit
a doubly periodic escape whenever tileable, for EVERY location of each
doubled pair. [Complete adjacent-repeat proof and combined corollary](research/lemmas/hexagon-common-five-adjacent-periodicity-2026-10-15.md),
[fresh whole-proof review](research/reviews/hexagon-common-five-adjacent-hostile-2026-10-15.md).
The nonadjacent cases were reviewed earlier; new adjacent cases permit
repeated ray lengths and repeated native corner indices. Original tilings
still allow arbitrary rotations, reflections, partial contacts and omissions.

New complete360-word native arm-state gate: simultaneous side slots and
opposite-end corner multisets are retained. The12hard words form4classes
with41possible ACTUAL star sets. Twenty-five have positive four-face torus
witnesses certified by100exact rational row identities. Eight force all
angles120; four exact length-closure equations then force allfive lengths
equal, contradicting the numerical hypotheses. Two small pure-loop supports
contradict an even-six-cycle neighbor parity. Two all-AAB/ABB supports have
AB-parity frame propagation. Three other supports admit finite native
coronas with connected CERTAIN transition graphs (two require bypassing
one uncertain AA/BB edge type via the forced third tile). The last support
has an opposite-repeat pure Bstar and explicit monohedral two-face torus.

Fresh independent checks reconstruct all360initial/fixed microstate atlases,
all41supports,12explicit word maps, seven actual positive gluings, all100+96
weighted angle rows, four closure identities, every corona and both uncertain
edge bypasses. Finite state counts alone are NOT used as periodicity proof.
All finite-to-global steps are stated in the complete proof and survived
whole-claim hostile review. This is a substantial family theorem, not the
original unrestricted result; novelty is only relative to the bounded
[documented primary-source search](research/literature/hexagon-six-five-boundary-2026-10-15.md).

**Remaining hexagon frontier:** at least one member has at most four
distinct numerical lengths, and neither member has six. The
one-six-distinct theorem already covers any partner. No global two-hexagon
or unrestricted two-polygon impossibility is claimed.

## New power-cell construction: exact small-box family excluded

**Independently hostile-reviewed VALID:** take vertex-mean sites of the three
reviewed Ammann polygons at J=1/2+(4/5)w, with type weights(0,a,b). Throughout
|a|,|b|<=rho²/2, where rho is the minimum prototype site-to-side distance,
three actual power cells have7,6,5genuine corners. Hence at least THREE
congruence classes remain. [Stable complete proof](research/lemmas/weighted-ammann-power-small-box-obstruction-2026-10-15.md),
[independent review](research/reviews/weighted-ammann-power-hostile-2026-10-15.md).
The finite geometry checker reconstructs650source faces and checks affine
vertices at all4closed-box corners, all competitor inequalities, positive
edge projections, persistent cocircularity, exact cell-radius containment
and a certified source-boundary margin. No generic trivalence assumption.

The first review found a missing finite-to-global bridge: knowing that the
GLOBAL cell lies in a bounded disk did not bound the finite candidate.
Repaired by checking every affine candidate vertex has norm<=C at all4box
corners, then using convexity. The independent checker confirmed the repair.
A137decorated-rhomb witness patch embeds exactly in the ninth subdivision of
ONE red Robinson half. Every legal source contains this patch: compose ten
levels using the reviewed unique-composition theorem, then take the red
child present in EITHER parent type. Thus no centered-sun nesting or external
minimality theorem is assumed. Root separately checked this hierarchy use.

This seed is CLOSED on the stated fixed source metric/sites/weight box.
Do not add context weights or blindly enlarge the box as a continuation.
The unrestricted two-shape target remains open; no candidate pair is supplied.
Fresh11:30Astra is developing a genuinely changed positive object/gate.

## Complete five-length nonadjacent-repeat exclusion, unequal palettes included

**Proved, independently hostile-reviewed VALID, and exactly certified:**
if EACH of two genuine convex hexagons has exactly five distinct numerical
side lengths, and BOTH doubled side pairs are nonadjacent, tileability
implies a doubly periodic escape, regardless of how many lengths the shapes
share. [Unequal-palette proof and combined corollary](research/lemmas/hexagon-five-noncommon-nonadjacent-periodicity-2026-10-15.md),
[fresh whole-proof review](research/reviews/hexagon-five-noncommon-hostile-2026-10-15.md).
This strictly extends the common-five theorem below. Original contacts,
reflections and single-species omissions remain unrestricted.

New finite domain14880raw unequal-palette words;20hard words reduce by
explicit global color/native dihedral maps to6classes and22representative
actual supports. Three classes are intrinsically deterministic; one uses
the reviewed private-repeat theorem with its six DISTINCT numerical union
values intact. Two genuinely new classes have10supports, all covered by
five explicit positive four-face torus gluings and40exact augmented-row
identities. The no-import independent verifier exhausted30240positive
quotient candidates, rebuilt every source word/support/map, checked all
positive links/rows, and reran the private-repeat verifier. No formal-color
collision extension of the old private-repeat theorem is claimed.

**Next structural frontier:** at least one member has at most four numerical
lengths; neither may have six. The later adjacent theorem closes the last
unequal-five case.
The common-five adjacent gate once marked unreviewed is now fully closed
by the stronger theorem above. No whole two-hexagon impossibility follows.

## Complete common-five nonadjacent-repeat exclusion (2026-10-15)

**Adversarially reviewed VALID, with exact independently reconstructed
certificates:** if two genuine convex hexagons share exactly five numerical
side lengths and BOTH doubled side pairs are nonadjacent, tileability implies
a doubly periodic escape. Doubled values may agree or differ. This combines
both separation2, mixed2/3, and the new
[both-opposite3/3 theorem](research/lemmas/hexagon-both-opposite-repeat-periodicity-2026-10-15.md).
The stronger formal-source statement also permits physical coincidences
between different auxiliary colors. [Fresh whole-proof audit](research/reviews/hexagon-both-opposite-repeat-hostile-2026-10-15.md).

Both-opposite gate:120raw partner words; actual pure stars immediately give
an explicit monohedral two-face torus. Without pure stars:80no endpoint
cover,24six-color actual-contact escapes,16words in4explicit orbits. Their
226actual supports yield221positive torus escapes through884exact rational
identities; five remaining supports force indexed-frame periodicity. Four
of those require an explicit alternating-side parity on the double-occurring
species. The AB-only adjacency graph is connected by bypassing AAedges at
the third Btile, so finite-state frame propagation is global. The independent
no-import verifier checks all3*68040positive quotient domains and every
actual endpoint assignment. No larger quotient or bounded negative search.

**Remaining scope:** common-five pairs with an adjacent doubled pair,
noncommon five-value sets, lower multiplicities, pentagon-containing pairs
and all other original targets. This is not full two-hexagon impossibility.
Fresh bounded primary-literature searches are appended to the
[novelty boundary](research/literature/hexagon-six-five-boundary-2026-10-15.md);
no equivalent classification was located in that documented scope, without
claiming universal priority.

## Common five lengths: mixed repeat separations now excluded (2026-10-15)

**Adversarially reviewed VALID and exactly certified:** for two genuine
hexagons with the same five numerical side lengths, if the repeated slots
have separation2in one and3in the other, every tileable pair has a doubly
periodic escape. [Complete proof](research/lemmas/hexagon-mixed-separation-repeat-periodicity-2026-10-15.md),
[fresh independent review](research/reviews/hexagon-mixed-separation-repeat-hostile-2026-10-15.md).
All120raw partner words:96lack native endpoint cover;16split one species
into6actual seam-component colors;8form ONE explicit indexed/color orbit.
The representative has30actual-support possibilities:28imply a retained
four-face torus through112exact weighted row identities; one exact support
partitions all12native corners and forces indexed frames; one adds a
B-only opposite-repeat star and gives an explicit monohedral two-face torus.
The no-import independent verifier reconstructed all48600four-face gluings,
all4096source subsets and every row/endpoint map. No larger quotient search
or bounded negative search is used. This extends the reviewed both-sep2
class; adjacent repeats and other side-length sets remain; the later both-opposite
result above supersedes that original frontier.

## Major structural theorem: one distinct-sided hexagon is excluded (2026-10-15)

**Proved and independently hostile-reviewed VALID:** if ONE member of a
pair of genuine convex hexagons has six pairwise distinct native side
lengths, every tileable pair admits an allowed tiling with a nonzero
translation, for ARBITRARY metrics and side multiplicities of the other
hexagon. Reflections and partial contacts remain allowed in the hypothesis.
[Complete synthesis](research/lemmas/hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md).
[Final synthesis and double-pair audit](research/reviews/hexagon-six-four-double-pair-hostile-2026-10-15.md).
This is a substantial new family theorem relative to the documented
literature boundary. It is NOT the original unrestricted two-polygon result.

The exhaustive branches are:

- partner has at least five distinct lengths: the three-case6/5theorem below;
- at most three shared numerical lengths: the new
  [three-sharing theorem](research/lemmas/hexagon-six-distinct-three-shared-periodicity-2026-10-15.md),
  developed by the09:00Astra adviser. AAB corona constraints leave only two
  B words. A connected graph of forced private-AA contacts propagates
  whole-tiling symmetries. [Fresh VALID review](research/reviews/hexagon-private-a-three-shared-hostile-2026-10-15.md);
- exactly four partner lengths, all shared, multiplicities(2,2,1,1):
  [full double-pair theorem](research/lemmas/hexagon-six-four-double-pair-periodicity-2026-10-15.md).
  Its narrow deterministic stdlib certificate exhausts2160linear/192cyclic
  words and93closed supports:71direct torus rings plus22rings certified
  by88exact rational row identities. Fresh independently reconstructed
  port-cycle enumeration and actual torus gluings PASSED;
- exactly four partner lengths, all shared, multiplicities(3,1,1,1):
  [periodic private-AA chains and strip fillings](research/lemmas/periodic-private-aa-chain-escape-2026-10-15.md).
  Forced half-turn chains cannot cross, so all have one common period.
  Unavoidability bounds the intervening bands; bounded full-side paths
  derive finite exact placements, giving finite-state periodic B fillings
  with a synchronized common period. [Fresh VALID review](research/reviews/private-aa-chain-hostile-2026-10-15.md).

The synthesis needs only existence of ONE nonzero translation, not two
independent periods; it does not silently invoke a general partial-contact
rank-one-to-rank-two upgrade. The chain proof is mathematical and uses no
bounded negative search. The double-pair proof has no solver trust: its
standalone producer and narrow JSON retain every actual support and witness.
Historical B-four exploratory solver examples remain separate from that
proof certificate.

**New frontier:** any hypothetical aperiodic two-hexagon pair must have an
internally repeated side length in BOTH members. All surviving pentagon
pairs remain outside this theorem. No whole two-hexagon or unrestricted
impossibility claim follows. Do not restart searches with a distinct-sided
hexagon by changing its partner metrics or increasing quotient size.

**Current verification:** all 80 certificate pairs and 343 verifiers
(423 checks) passed across the three day-end runs documented above. The
interrupted 330-pass run plus its successful 90-check continuation cover
the frozen 420-check checkpoint; the final three additions also passed.
No uninterrupted full 420- or 423-check replay is claimed. The earlier
[full 400-check replay](research/reviews/shared-five-length-full-registry-replay-2026-10-15.txt)
passed. One earlier producer emitted summary stdout rather than retained
JSON; that interface was repaired and its exact registered replay passed.
No mathematical certificate discrepancy remained.

**Final scheduled adviser12:00UTC:** fresh Astra completed the last
unequal-palette adjacent-repeat hostile review: VALID, including the
each-at-least-five doubly periodic corollary. Its no-import independent
verifier PASSED. The optional skew-metric identity also passed review.
Final [next-session advice](research/searches/astra-direction-2026-10-15-1200.md) is retained; all advisers have finished and stopped writing. No new experiments.
Earlier advisers at09:00,09:30,10:00,10:30,11:00and11:30completed their work.
No further refresh is due after the user-requested day-end wrap unless resumed.

**Earlier reviewed adviser mathematics:** the [fixed-angle contact-deformation lemma](research/lemmas/hexagon-fixed-angle-contact-deformation-2026-10-15.md)
has passed [fresh VALID review](research/reviews/hexagon-fixed-angle-contact-deformation-hostile-2026-10-15.md).
It transfers one perturbed A6/B5 full-side
torus back to the original polygons; failure is an exact closure-matrix
row-space condition. The separate [formal-color A6/B>=5 extension](research/lemmas/hexagon-six-five-formal-color-periodic-escape-2026-10-15.md)
has passed [fresh VALID review](research/reviews/hexagon-six-five-formal-color-hostile-2026-10-15.md),
including indexed propagation even for physically symmetric polygons.
Thus an aperiodic A5/B5 pair must join each shape's repeated native slots
by seam types ACTUALLY occurring in every indexed defect-free tiling.
The [arbitrary-partner formal-color extension](research/lemmas/hexagon-six-colors-arbitrary-partner-2026-10-15.md)
has passed [fresh VALID review](research/reviews/hexagon-six-colors-arbitrary-partner-hostile-2026-10-15.md).
Thus for ANY hypothetical aperiodic two-hexagon pair, every indexed
defect-free tiling must connect two distinct native slots of EACH shape
by actually occurring seam types. This strengthens numerical repetition
to an actual-contact necessity even with an arbitrary partner.

**Construction gate closed:** the mark-local normal-foot equal-radius
thick-cap split component has passed a fresh independent audit:
[sharp obstruction](research/searches/thick-cap-split-congruence-gate-2026-10-15.md),
[VALID review](research/reviews/thick-cap-split-congruence-hostile-2026-10-15.md).
Thin whole caps make every receiving hexagon cyclic. Their alternating
angle identity forces all four source receiving endpoint angles greater
than pi/2, while mark-local base-angle cancellation makes their sum2pi.
This excludes all admissible chord parameters and reflections in the stated
component, before child congruence is used. Later work closed unequal cuts,
off-normal mark-local cuts, arbitrary context cuts AND arbitrary physical
splits while donor triangles remain mark-local; use the stronger current
[arbitrary-split theorem](research/lemmas/context-dependent-split-receiving-hexagon-obstruction-2026-10-15.md).

## General fixed-angle deformation obstruction (2026-10-15)

**Freshly reviewed VALID after repair:**
[general theorem](research/lemmas/hexagon-contact-deformation-general-2026-10-15.md),
[independent review](research/reviews/hexagon-contact-deformation-general-hostile-2026-10-15.md).
For any indexed defect-free tiling define E by actual native seams and
M:R^E->R^4 by the two fixed-direction polygon closures. If EACH repeated
A-slot difference is outside row(M), one generic kernel vector separates
ALL repeats; the changed A has six distinct lengths. One full-side
periodic changed witness transfers back even when only rank-one periodic:
restore the same infinite plane complex, develop its complete flat metric,
and conjugate the indexed translation to a fixed-point-free orientation-
preserving isometry. No finite quotient or bounded period is needed.

The strip proof is strengthened by finite-window whole-native-edge matching
conditions witnessed by the original filling. A nonprivate A edge belongs
entirely to one open separator band, so independent fills preserve them.
The monohedral dependency was repaired explicitly: source-mono cases escape
in ORIGINAL geometry; mixed changed B<=3 uses the direct corona proof;
changed B>=4 mono uses only H1/H2, whose tiny full-side tori have a new
independent checker. No H3 full-side assumption is used. Failure of
simultaneous separation means AT LEAST ONE repeated-pair functional lies
in row(M), not that all repeated pairs are rigid. This remains only a
necessary obstruction to aperiodicity; no candidate or global resolution.

**Strategic supersession:** the now-reviewed arbitrary-partner formal-color
source theorem dominates this exclusion criterion WITHIN HEXAGONS. Any E-
merged A native pair has identically zero difference functional, so a
simultaneous separating kernel direction requires six different E-colors
on A; the color theorem already gives periodic escape without any rank
condition. Do not continue closure-kernel computations on this domain as
if they bypassed connected repeated slots. The complete-flat-plane/rank-one
transfer proof remains a stable reusable geometric lemma, and the exact
rank condition remains mathematically valid, but this route is superseded
as a stronger hexagon exclusion mechanism.

## Construction sequence: normal-foot and off-normal components closed

**Normal-foot plus mark-local cuts: freshly reviewed VALID obstruction.**
[Short elementary proof](research/searches/unequal-arrow-cut-angle-obstruction-2026-10-15.md),
[fresh audit](research/reviews/unequal-arrow-cut-angle-hostile-2026-10-15.md).
The common H must contain a,b,72,144 with a+b72. If a!=b these four
angles total288, and two further angles<180 cannot make720. Thus a=b36.
The common H then has unique36/72 and four angles>108. Thin and thick
X-tail contexts share an ordered cut-angle pair(s,t), with180<s+t<270.
The three possible intervening-arc lengths0/4,1/3,2/2 in the cyclic H word
all contradict its720angle total. This rules out ALL admissible unequal
arrow-indexed mark-local fractions, not merely equal radii; thick chord
choices and P congruence are irrelevant. The478exact weighted-row
contradictions are supplementary independently checked evidence. Do not
reopen by changing those fractions or chords.

**Genuine changed hypothesis: M no longer the donor apex's normal foot.**
The full16context necessary H-angle gate has an exact rational SAT witness:
H=(36,156,144,156,72,156), Xt=Yt6,Xh=Yh42, donor apex halves120/12.
But its actual unique donor-triangle/split geometry FAILS. Exact cyclotomic
reconstruction gives8nonconvex assembled receiving quads; the other8strict
quads fail required angles, including an actual M-angle108instead of156.
[Precise one-fixture failure](research/searches/offnormal-one-fixture-geometry-2026-10-15.md).
[Fresh independent reconstruction and VALID review](research/reviews/offnormal-one-fixture-hostile-2026-10-15.md)
have passed for this fixture only. This kills ONLY this relaxed-angle witness, not the whole off-
normal component. No two-prototype geometric candidate exists.

**Stronger component CLOSED, freshly reviewed VALID:**
[off-normal mark-local truncation obstruction](research/lemmas/offnormal-mark-local-truncation-obstruction-2026-10-15.md),
[full geometric audit](research/reviews/offnormal-mark-local-truncation-hostile-2026-10-15.md),
[second audit](research/reviews/offnormal-mark-local-hostile-2026-10-15.md).
Strict precursor convexity ALONE has an exact positive fixture with both
tail half-angles>108, so the attempted convexity-only obstruction is FALSE;
that witness is preserved in the new master-determinant artifact. The
successful combined argument uses actual COMMON-H METRIC CONGRUENCE:
capacity gives common tail beta and Xheadbeta36; a cyclic common cut-pair
has sum>=288, while same-mark head geometry gives Xheadhalf>18 and Yheadhalf>54.
Hence beta<9. Unique36vertex and its opposite retainedM fixmX=mY; a
base reflection preserves the thin-tail tangent wedge only atbeta18,
so the congruence is identity. Two external cut-edge lines reconstruct the
same donor apex for both marks. This forces Yheadhalf<36, contradicting>54.
The proof permits independent off-normal splits and arbitrary unequal
mark-local external cuts. NO remaining mark-local parameter search is
justified. Later arbitrary-cut/arbitrary-split proofs also close the proposed
cut-context escape. A new construction must change donor geometry by context,
source geometry/incidences, the acute-projection domain, or the single
receiving-H requirement. All angle/precursorSAT fixtures
remain counterexamples to weaker reductions, not candidates.

## All common-five-length separation-two pairs excluded (reviewed)

**Freshly reviewed VALID:** if two genuine convex hexagons have the SAME
set of five distinct numerical lengths and each repeats its doubled value
at separation two, EVERY tileable pair has a rank-two periodic escape,
REGARDLESS of whether the doubled values agree. The same-valued branch is
[the seven-orbit classification](research/lemmas/hexagon-shared-repeat-separation-two-periodicity-2026-10-15.md).
The new different-valued branch is
[the actual-seam recoloring theorem](research/lemmas/hexagon-different-repeat-separation-two-periodicity-2026-10-15.md),
with [fresh complete independent review](research/reviews/hexagon-different-repeat-separation-two-hostile-2026-10-15.md).
Both have indexed formal-source variants allowing different colors to
have the same physical length; no final matching rule is imposed.

The different-valued exact gate is96raw/48reflection-normalized Bwords:
40empty greatest endpoint-fixedpoint atlases,8covering full fixedpoints,
36closed actual-corner covers. In EACH full fixedpoint atlas, one species'
repeated native slots remain disconnected in the graph of all possible
native seams. Actual seam graphs are subgraphs; their component partitions
REFINE that fixedpoint partition. Thus one species gains six actual-seam
colors, and the reviewed six-color/ANYpartner source theorem gives periodic
escape. No new torus or numerical metric search was needed. All48words,
all8graphs including every color and loop, and all36covers have been
independently reconstructed. The combined class remains a restricted
hexagon slice; five-length sets that differ, other repeat positions,
heavier repetitions and pentagon-containing pairs are not resolved.

## Same doubled-value separation-two classification (reviewed)

Declared bounded extension of the proved torus method: both hexagons use
exactly the same five numerical lengths, the same doubled value r, and
both repeated slots have cyclic separation two. FixA=(r,x,r,y,z,t).
Independent canonicalization corrected the preliminary root orbit count:
24normalized B permutations/independent B reflection gives12words; also
quotienting A reflection with y/t relabeling gives SEVENorbits, not six.
Two pendant orbits have a missing triangle; the old12-star family is dead;
three new representatives are dead by0stars,8->0stars,12->1->0stars;
the only possibly tileable orbit is the reviewed periodic changed word.
[Complete finite synthesis](research/lemmas/hexagon-shared-repeat-separation-two-periodicity-2026-10-15.md)
and [fresh canonical/pruning review](research/reviews/hexagon-shared-repeat-separation-two-hostile-2026-10-15.md)
are now VALID, including the formal-color source variant. No new
torus size or metric enumeration is involved.

## Complete changed-word shared-repeat family theorem (2026-10-15)

**Freshly hostile-reviewed VALID, including a noninjective formal-color
source variant:** the family A=(r,x,r,y,z,t),B=(r,z,r,y,x,t) with five
pairwise distinct numerical lengths has a doubly periodic escape whenever
tileable, even from unrestricted reflected/partial-contact tilings.
[Self-contained theorem](research/lemmas/hexagon-shared-repeat-changed-family-periodicity-2026-10-15.md),
[full independent audit](research/reviews/hexagon-changed-word-connected-support-hostile-2026-10-15.md).
The source version permits distinct colors with equal physical lengths;
indexed source frames handle all physical symmetries.

Exact complete proof domain:16actual native stars, all65536supportsubsets,
171corner-covering endpoint-closed supports. The fixed positive-witness
atlas has68040four-face side pairings,12actual trivalent tori,6distinct
angle supports. Of ALL171source supports,169have chosen explicit torus
witnesses with676retained Fraction-weighted identities. Exactly2remaining
ACTUAL supports partition all12corners into4stars, forcing complete native
neighbor isometries and hence rank-two periodicity. The comparison uses
all171supports, not merely the8minimal supports. No quotient-size growth,
finite-model conjecture or bounded-negative inference is used.

This closes the changed word completely as an aperiodicity candidate.
It does not classify arbitrary repeated-side hexagons. Optional skew-angle
closure identity from the10:00adviser is NOT a dependency. The earlier
144connected-r/12minimal/11angle-flat/7maximal records remain optional
source-side detail in the same certificate, superseded by the171case proof.

## Shared-repeat gate: completed and superseded by full common-five theorem

The original word A=(r,x,r,y,z,t),B=(r,y,r,z,x,t) is untileable by its native
far-end obstruction; [proof](research/lemmas/hexagon-shared-repeat-single-family-2026-10-15.md)
and [independent review](research/reviews/hexagon-shared-repeat-single-family-hostile-2026-10-15.md).
The changed word B=(r,z,r,y,x,t) is closed by the reviewed171-support theorem,
positive four-face witnesses and two deterministic partitions. All common-
five word positions are now closed by the stronger theorem at the top.
No seam-tree refinement, angle-flat polishing or larger quotient search is
pending. Optional skew-angle closure identity is not a proof dependency;
its [independent review](research/reviews/hexagon-changed-word-skew-flat-metric-hostile-2026-10-15.md) is VALID for the standalone identity, with named flat provenance separate and unused.

## Six-distinct/five-distinct hexagon periodic escape (2026-10-15)

**New substantial reviewed structural theorem:** if one genuine convex hexagon
has six distinct native side lengths and the other has at least five, then
any admitted plane tiling implies an admitted doubly periodic tiling, including
reflections and arbitrary partial contacts in the hypothesis.
[Combined theorem and exact dependency proof](research/lemmas/hexagon-six-five-general-periodic-escape-2026-10-15.md).
This is a partial exclusion, not an unrestricted impossibility theorem.

The new exactly-five branch exhausts all positions of its repeated length:

- [Separation two](research/lemmas/hexagon-six-five-separation-two-periodicity-2026-10-15.md):
  3780 normalized numerical words, eight surviving orbits, sixteen
  endpoint-closed actual-corner supports; fourteen contain a four-face torus
  ring and two give unique intrinsic relative-neighbor isometries.
- [Opposite repeats](research/lemmas/hexagon-six-five-opposite-repeat-periodicity-2026-10-15.md):
  1890 normalized words, eight mixed orbits, twelve closed supports; ten
  contain rings, two are deterministic. Pure-B stars separately give an
  explicit two-B-face flat torus by complementary angle sums.
- [Adjacent repeats](research/lemmas/hexagon-six-five-adjacent-periodicity-2026-10-15.md):
  3780 words, twelve orbits, eleven supports, all with four-face rings.
  Repeated ray lengths and repeated native corner indices are retained;
  all three far-end checks must use one simultaneous native-arm microstate.

All three full proofs have fresh VALID hostile reviews under
`research/reviews/hexagon-six-five-*2026-10-15.md`. Independent stdlib
verifiers import no producer, reconstruct the complete numerical domains,
check actual native corner slots, and independently find whole-side torus
pairings. The adjacent verifier exhausts even all original atlas subsets,
independently confirming pruning loses no possible actual support. The
combined six registered checks PASSED with no retained certificate writes.
[Documented novelty boundary](research/literature/hexagon-six-five-boundary-2026-10-15.md)
found no equivalent theorem within the stated sources/queries. No universal
priority claim is made.

**Superseding status:** the later one-six-distinct/arbitrary-partner theorem
above closes every partner multiplicity. The current five-length results
also close EVERY pair in which each member has at least five distinct
numerical lengths; the final unequal-adjacent extension passed fresh review. Do not reopen
old6/5families by changing metrics or increasing quotient size.

**Historical adviser launch record:** the08:30invocation never initialized;
the fresh09:00retry ran successfully. All subsequent half-hour advisers
completed through11:30; fresh12:00is the final wrap-up reviewer. No result
is attributed to the stalled08:30invocation.

## Unrestricted Y-pair closure and parameter family (2026-10-15)

**New reviewed partial theorem:** the retained exact Y pentagons admit **no
plane tiling at all**, allowing all isometries and arbitrary partial contacts.
[Fixed proof](research/lemmas/pentagon-y-unrestricted-2026-10-15.md).
G endpoints cannot lie against flat sectors, and length R<2S forces GG full.
A short GC arm along a P RA ray forces a forbidden flat+A farther along that
same ray. Consequently GG matches RA; both RA and AB sides of one actual P
become full; its reviewed full BB mate would need two G endpoints, impossible.
This closes the former unrestricted partial-contact gap without a larger
finite quotient or patch search.

The [self-contained abstract obstruction and parameter theorem](research/lemmas/y-pentagon-parameter-family-2026-10-15.md)
extend this to **every rational t** in
`(5+3sqrt(2))/7 < t < 1+sqrt(2)`, with
`R=(4t-2)/3`, `k=(t+1)/3`,
`P=((0,0),(R,0),(R+1,t),(t,R+1),(0,R))` and
`Q=((t,1),(t-k,1+k),(-t+k,1+k),(-t,1),(0,0))`.
The abstract lemma assumes explicit angle and side cycles,
`0<S<R<L<2S`, `2R!=3S`, `2L!=3S`, and irrational angle coefficient.
Its shortest-side guard proof is reproduced for those hypotheses.
This is a restricted infinite family exclusion, **not** a solution of the
unrestricted two-polygon objective.

[Fresh hostile review](research/reviews/y-unrestricted-and-family-hostile-2026-10-15.md)
is VALID separately for the fixed theorem, abstract obstruction and full
rational interval. The independent checker reconstructs coordinates, strict
convexity, corner cotangents, complete stars and exact interval signs without
producer imports. Both author checkers and the independent checker passed.
[Novelty boundary](research/literature/y-pentagon-family-boundary-2026-10-15.md)
locates no equivalent theorem in the stated sources/queries; priority beyond
that boundary is not claimed. Three read-only Y checks were added to the registry.
A full frozen-checkpoint replay PASSED all62certificate pairs and310
verifiers (372checks), with copied-evidence hash preservation. See
[full log](research/reviews/y-family-full-registry-replay-2026-10-15.txt).
The six subsequently added hexagon checks separately PASSED, so all
current65certificate pairs and313verifiers (378checks) have been checked;
no single fresh all378replay is claimed.

**Closed route/restart restriction:** no more search for tilings of the fixed
Y pair or any pair in this theorem's exact domain. A new construction must
change native metrics/corner correlations or another explicit hypothesis;
no increase in patch or quotient size can repair the contradiction. The
following 2026-10-14 Y discussion is historical and its unrestricted gap is
superseded by this theorem. Current independent construction directions are
changed Q metrics, a new 72/108/126-degree pentagon/144-degree decagon palette,
and fractional partitions with three output sectors at each split.

## Historical autonomous restart (2026-10-15 08:30 UTC)

The user requested execution of `main_prompt.md`, continued research toward a
substantial novel result, and a **fresh Astra direction adviser every 30 minutes**.
First adviser launched at 08:30 UTC; next due 09:00 UTC while research continues.
No success criterion is relaxed. Locked environment verification PASSED.

Mechanisms active at that earlier checkpoint (current status above):

- **Y unrestricted contact propagation:** use the reviewed full-BB-mate theorem
  to classify previously unclassified other native sides and determine actual
  unrestricted existence or untileability. No larger whole-edge quotient.
- **New construction:** alter the fractional source topology or hierarchical
  carrier incidence rather than vary closed offsets/metrics.
- **Global structural constraints:** root examines geometric/angle obstructions
  that apply beyond fixed candidate families; adviser independently selects
  the next research direction. Fresh literature boundary in progress.

New claims require independent hostile review and exact replay before promotion.
Existing paused/closed routes below retain their restart restrictions. No new
candidate or unrestricted theorem is claimed at this restart.

## Y partial contacts and intrinsic forcing: bounded gates (2026-10-14)

The user authorized two Sol tracks and a separate Sol adversary. No excluded
candidate, closed Ammann topology, or larger census was reopened. These
tracks remain distinct; neither has an exact infinite mixed covering.

1. **Y shortest-side gate.** The [exact theorem](research/lemmas/pentagon-y-one-breakpoint-bb-obstruction-2026-10-14.md)
   now proves that every native P BB side has a full equal-length native mate,
   either P BB or Q CG, even in tilings with reflections and unrestricted
   partial contacts. The experiment classified every contact along that
   length-sqrt(2) side: two interior transitions contradict minimum native
   side length; one fails endpoint guards; a longer containing side fails
   the forced far-end corner. A four-tile diagnostic patch has disjoint
   interiors but cannot complete its forced host A vertex. The
   [fresh independent review](research/reviews/pentagon-y-bb-partial-hostile-review-2026-10-14.md)
   is VALID. Stopping condition: complete BB contact classification, with
   no patch expansion. Other sides may still split, so the older whole-edge
   propagation theorem cannot yet exclude unrestricted tilings. Further
   work needs an actual propagation rule on those remaining contacts.
2. **Intrinsic Ammann feature gate.** The [explicit c-edge scheme](research/searches/ammann-c-seam-intrinsic-feature-2026-10-14.md)
   recognizes one boundary edge in each unmarked source pentagon, including
   all ten dihedral labelings. A half-turned P1 shares that full edge with
   P1, with disjoint interiors and endpoint angle sum 216 degrees. This
   disproves the isolated local heterotypic-contact predicate; it does not
   produce a plane tiling or refute the source's full three-shape corona
   proof. The [independent hostile review](research/reviews/ammann-c-seam-feature-hostile-review-2026-10-14.md)
   is VALID for that negative scope. Stopping condition: this local bypass.
   A restart must supply a complete-corona rule for the actual two outputs,
   intrinsic source decoding, and both omission exclusions; a unique edge
   or a visibly chosen source chord is insufficient.

All four new author/reviewer checks pass in the
[targeted replay](research/reviews/y-bb-and-intrinsic-feature-targeted-replay-2026-10-14.txt).
Registry: 62 certificate pairs and 307 verifiers (369 checks).
No fresh full-suite replay was run. The unrestricted problem remains unresolved.
The user's subsequent [independent diff audit](research/reviews/y-bb-intrinsic-diff-readiness-2026-10-14.md)
found no mathematical blocker after repairs: local finiteness is now explicit,
asymmetric side cycles are allowed to distinguish endpoints and diagonal
roles, and superseded recommendations are labeled historical. The c-seam
counterpatch survives those corrections. Commit-readiness replay passed
all four new checks plus the Y source certificate, independent Y source
check, and Ammann forcing re-review (seven checks total).

## Resumed construction mechanisms: interfaces, fractional trees, strips (2026-10-14)

The user explicitly prioritized new mechanisms over larger searches in closed
families and authorized terra/sol orchestration. Three construction agents
worked independently, then cross-reviewed each other; a separate torus
balance derivation received fresh hostile review and correction. No fixed
P5/Q14, excluded mixed-contact words, quadrilateral fan, or stalled census
was resumed. The unrestricted objective remains unresolved.

| Mechanism | Explicit scheme and surviving milestone | Bounded gate, verdict, and changed assumption |
| --- | --- | --- |
| Interface-first Y pentagons | [Exact rational P5/Q5 pair](research/searches/pentagon-y-interface-2026-10-14.md): three children partition a reflection-symmetric six-sided parent. Both monohedral omissions are excluded under unrestricted contacts. [Hostile review](research/reviews/pentagon-y-interface-2026-10-14-hostile-review.md) VALID. | Complete seven native/two flat angle-star domain; whole-side and far-endpoint checks retain multiple possible stars. Intact parent cannot tile because its only legal star has unmatched lengths 4 and 2. Atomic mixed plane existence remains UNPROVED. Restart requires cross-parent seams or another repeatable parent boundary, not more intact parents. |
| Y atomic alternative assembly, full-edge torus | [Reviewed count theorem](research/lemmas/pentagon-y-full-edge-torus-balance-2026-10-14.md): every finite full-native-edge flat torus has p=6w,q=4w. [Fresh hostile review](research/reviews/pentagon-y-full-edge-balance-hostile-2026-10-14.md) VALID after correcting seven angle stars versus five length-compatible stars. | Initial 2P+2Q proposal stopped analytically before pairing enumeration. The later user-authorized 6P+4Q model returned INFEASIBLE and led to the stronger whole-edge propagation theorem below. The count theorem remains valid but its whole-edge restart is superseded. |
| Fractional Ammann bipartite two-node tree | [Exact two-pentagon infinite partition](research/searches/ammann-bipartite-tree-pentagons-2026-10-14.md): opposite triangles and quads join across source edges, with all five genuine corners and both far endpoints verified. [Independent hostile review](research/reviews/ammann-bipartite-tree-pentagons-2026-10-14-hostile-review.md) VALID. | Two exact geometry rows, no contact census. Homogeneous checkerboard rhomb carriers give each pentagon a periodic omission cover, closing the scheme. Global two-shape partition succeeds; universal translation-equivariant source decoding fails. Change the common mark-independent triangle, not its height or patch size. |
| Smaller two-hexagon strip track | [Exact mixed infinite strip covering and conditional theorem](research/lemmas/two-hexagon-repeatable-strip-cycle-2026-10-14.md); [independent hostile review](research/reviews/two-hexagon-strip-cycle-independent-2026-10-14.md) VALID. | Exact rational fixture and boundary periods. Each species also has a periodic omission. Independently reusable strips with finite complete periodic boundary states admit a periodic cycle even with branching and irrational phase drift. Change independent finite-state strip reuse; no universal row recognition or global hexagon classification follows. |

The Y pair is retained only for unrestricted partial-contact possibilities,
not as a plane-tiling candidate with existence established. Its surviving stars abg and rgg prevent an angle-only
unique-Y argument; they are not certified infinite alternatives. Preserve this
interface route independently of the fractional source route and the strip
route.

A second fractional cycle changed the assumption to X/Y-mark-dependent
triangle altitudes, with the same globally compatible tree roles. The
[exact four-case construction and analytic area gate](research/searches/ammann-mark-altitude-gate-2026-10-14.md)
gives genuine pentagons and a compatible infinite partition. Unequal heights
force at least three area values/classes; equal heights return the periodic
omission. This height-only interface is closed. [Independent hostile review](research/reviews/ammann-mark-altitude-independent-2026-10-14.md)
is VALID, with a fresh symbolic-height and eight-pentagon checker. A next scheme must
change lateral offsets or tree/quad boundaries and solve receiving-class
identities first.

The user's subsequent steering explicitly authorized a bounded 6P+4Q
periodic-counterexample experiment. The [fixed CP-SAT model](research/searches/pentagon-y-6p4q-flat-torus-cpsat-2026-10-14.md)
encoded fifty complete native sides, reversed equal-length pairings, exact
corner-slot counts, and reflections modulo intrinsic shape symmetries.
Circular quotient links and face connectivity would have been checked before
accepting a witness; no geometry witness was found. Predeclared stopping was
first valid torus, INFEASIBLE, or cumulative 120-second/100-rejected-pairing cap.
OR-Tools returned **INFEASIBLE in 0.051064536 seconds**, with no branches or
rejections. Its retained JSON is a historical status record, not a formal
solver UNSAT proof certificate. Read-only replay checks its metadata and the
independent mathematical obstruction, without rerunning the solver.

The solver then exposed a new [native-occurrence propagation theorem](research/lemmas/pentagon-y-whole-edge-native-propagation-2026-10-14.md):
**these P and Q admit no whole-native-edge plane tiling at all**, with
reflections and no finite-quotient assumption. Following Q's GG side forces
both A and then both B corners of one actual P into abg stars, so P's BB
side needs a nonexistent length-squared-2 GG mate. The [fresh hostile review](research/reviews/pentagon-y-no-full-edge-hostile-2026-10-14.md)
is VALID and its independent Sage checker reconstructs native angles, ray
lengths and far endpoints. This supersedes every larger whole-edge quotient
search for these atoms. **Unrestricted partial-contact mixed existence and
universal recognition remain unresolved.** A restart must change contact
subdivision or the actual native endpoint correlations, not the face count.

At the end of the earlier interface-construction cycle, the registry had
**61 certificate pairs and 298 verifiers (359 checks)**. All **twelve new checks (three certificate replays and nine
verifiers) PASSED** in [combined targeted replay](research/reviews/interface-construction-2026-10-14-targeted-replay.txt).
No fresh full 359-check replay was run. Environment dependencies were
unchanged. The [independent integration audit](research/reviews/interface-construction-2026-10-14-integration-review.md) found no mathematical defects; its stale-history and transient negative-replay findings were repaired before the combined replay. The twelve checks include the two fractional cycles, their fresh
independent geometry/area checks, Y geometry and finite balance, the full-edge
propagation theorem, the fixed CP record, and the smaller hexagon strip track.

The user subsequently requested an explicit Astra assessment of further
parallel construction value. The [independent Astra assessment](research/searches/astra-construction-portfolio-assessment-2026-10-14.md)
is complete. It recommends **one new bounded directed-offset Ammann gate
with a separate adversary**, not two or three full construction searches.
Four parameters (a_X,a_Y,h_X,h_Y) measured from actual source-arrow tails
move both donor triangles and receiving quads. First construct all eight
local outputs, solve exact area/congruence/support identities over the 127
two-class partitions, then immediately attack omission and intrinsic chord/
arrow decoding. UNKNOWN, inadmissibility, more than two classes, a periodic
carrier, or absent intrinsic decoder stops that declared cycle. This is a
strategic proposal, not a surviving exact pair or reviewed theorem. No such
new solver or extra fleet was launched during the assessment.

Preserve the incompatible two-parent design proposal H=2P+Q, K=P+2Q with
phi H=2H+K, phi K=H+K: area consistency forces area(P)/area(Q)=3phi+1.
Astra does not recommend coordinate enumeration until a complete planar
incidence template and repeatable boundary rule exist. Generic extra strip
or two-hexagon searches have no new mechanism yet and remain paused; the
general two-hexagon question is still open.

**Historical restart boundary (superseded by the later gate closure below):** completed cycles stopped at exact parent/contact,
periodic-omission, or class-count contradictions. Their important claims
have independent hostile reviews and twelve new read-only checks passed.
The unresolved global obligations are an actual admissible infinite
aperiodic-pair covering and universally valid geometric recognition. At that checkpoint, the
next justified experiment was the directed-offset gate above, with fixed
local topology and an adversary; closed families and larger whole-edge Y
quotients must not be resumed. The subsequent user-authorized directed-offset gate and its exact closure are recorded below; it is no longer a launchable unresolved route.

## Three-plus-one elimination cycle: directed-offset topology closed

The user authorized the next algebraic/geometric step. Two independently
briefed Sol construction agents and one fresh hostile reviewer completed it.
**All four three-plus-one assignments are excluded exactly.** Combined with
the earlier two-plus-two theorem, every admissible two-class realization in
this four-parameter directed-offset/two-node topology is the midpoint/common-
height component, which admits periodic monohedral omission. The scheme is
closed for the aperiodic-pair objective; it is not a proof excluding all
fractional Ammann constructions or arbitrary convex pairs.

[Full three-plus-one proof](research/lemmas/ammann-directed-offset-three-plus-one-obstruction-2026-10-14.md),
[exact invariant replay](research/searches/ammann-directed-offset-residual-invariants-2026-10-14.py),
and [fresh independent hostile review](research/reviews/ammann-directed-offset-residual-hostile-review-2026-10-14.md)
are retained. The independent reviewer reconstructs coordinates without
importing author code. All reflections/cyclic correspondences are covered
by symmetric necessary invariants; no new NLSAT query or timeout increase ran.

For each of the four singleton choices, the other three outputs must share
area, sum of squared boundary-edge lengths, and sum of fourth powers of
boundary-edge lengths. Those six polynomial equations form an exact ideal
over Q(sqrt(5)) after normalizing h_X=t*x,h_Y=t*y. Two branches give the unit
ideal. Singleton T0 gives a_X=1/2, x=(sqrt(5)-1)(y-1/2), and a quadratic
negative throughout 1/2<y<1, the interval forced by donor interior. Singleton
K1 gives a quadratic with negative discriminant. Exact independent Gröbner
computations verify all four results in about eight seconds each. This is a
computer-assisted algebraic proof on the complete fixed continuous parameter
domain, not sampling or absence of a bounded periodic witness.

The geometry agent independently supplied a [unit-chord filter](research/lemmas/ammann-directed-offset-unit-chord-filter-2026-10-14.md)
and [linear-system replay](research/searches/ammann-directed-offset-unit-chord-check-2026-10-14.py).
It excludes the eight chord-preserving cross-source maps; its remaining
thirty-two unit-diagonal alias maps are outside that partial lemma but are
covered by the full symmetric-invariant proof. The fresh hostile reviewer
also checked this filter. No alias enumeration was needed.

Review repairs: strict convex counterclockwise output/source-partition
hypotheses are explicit, so signed shoelace equality is a necessary physical-
area invariant even under reflected congruences. The final claim is that
all two-class realizations are confined to a periodic component, not that
two-class realizations are nonexistent. Read-only checkers assert the exact
ideal conclusions, real-domain contradictions, and all eight linear-map
ranks/solutions; merely printing symbolic output is not treated as a pass.

Finite bounds were four singleton ideals and eight actual linear maps,
within the predeclared forty-map domain and per-operation/cumulative exact
computation caps. The stopping condition is the complete reviewed obstruction.
At the end of that earlier elimination cycle, the registry had **62 certificate pairs and 302 verifiers (364 checks)**.
All three new checks **PASSED** [targeted replay](research/reviews/ammann-directed-offset-residual-targeted-replay-2026-10-14.txt),
with no retained certificates written. No fresh full 364-check replay was run.

**Restart condition:** abandon this fixed topology or one of its actual
interface assumptions before computational restart: the opposite two-donor-
triangle/two-receiver-quad rhomb partition, or the shared mark-directed unit-
base triangle rule. Different offsets, heights, class correspondences,
longer solver time, or larger source patches cannot evade this theorem.
An explicit changed fractional partition must again establish genuine
pentagonal-or-higher outputs, global two-shape compatibility, and then
universal intrinsic decoding. The Y partial-contact and unrestricted
hexagon possibilities remain separately preserved; no closed family is
reopened by this result. The global problem remains unresolved.

## Published checkpoint and two new bounded design cycles

The user authorized commit, push, and the recommended next work. The reviewed
checkpoint was committed as **6b9f087** (51 files) and pushed to
origin/convex-pair. That publication includes the independently reviewed
interface, fractional-tree, strip, and exact directed-offset closure results;
its new registered checks and scope were audited by Astra. No new solver
search was needed for publication.

Two independent Sol designers and a fresh Sol adversary then completed one
explicit design cycle each. The mechanisms were kept separate. **Both first
templates fail exact local gates; neither general mechanism is classified.**

- [Two-parent four-rule incidence template](research/searches/two-parent-wheel-seam-incidence-2026-10-14.md):
  H=2P+Q and K=P+2Q use three-pentagon wheels; phi H uses a three-parent
  wheel and phi K one whole-edge H/K join. All oriented seam pairings and
  far endpoints were specified and independently retraced. The inflated
  boundaries retain at least eighteen/fourteen genuine corners instead of
  nine. Allowing all base endpoint flats does not rescue this whole-genuine-
  edge topology: p_H,p_K>=6, while H similarity requires p_H+p_K<=9 and K
  similarity p_H<=4. [Fresh hostile review](research/reviews/two-parent-wheel-seam-independent-hostile-review-2026-10-14.md)
  confirms the scoped obstruction. A restart must change the macro seam
  topology (for example, several genuine-edge seam segments) or the base
  incidence, with complete new boundary words; coordinates or greater
  substitution depth cannot repair this template.
- [Split-edge two-recipient template](research/searches/ammann-split-edge-two-recipient-gate-2026-10-14.md):
  one marked subdivision per source edge divides both donor triangle and
  receiving quad into two parts, paired once across each half-edge. It is
  combinatorially complete conditional on valid source sectors, but at M
  the two output turns are C and -C for arbitrary donor apex offset. One
  output is nonconvex if C!=0; if C=0, M is straight in both and the outputs
  have at most four genuine corners. [Fresh hostile review](research/reviews/split-edge-two-piece-hostile-review-2026-10-14.md)
  confirms all source/arrow/role cases through the general local identity.
  Moving the apex or splitter alone cannot repair it. A restart must change
  breakpoint incidence (such as at least three final output sectors) or
  the actual piece pairing and boundary count. No such repair is certified.

Both cycles stopped before coordinate, congruence, or periodic-quotient
enumeration; no nonexistent two-class survivor was sent to a decoder gate.
The [independent read-only checker](research/reviews/verify_new_interface_stopping_gates_2026_10_14.py)
verifies all four oriented boundary rules, their far endpoints, the sixteen
flat-inclusive corner-budget cases, and the general split-edge determinant
identities. It imports no producer and runs no search or solver. The registered read-only check **PASSED** [targeted replay](research/reviews/new-interface-design-targeted-replay-2026-10-14.txt), with no certificate writes. The registry now contains
**62 certificate pairs and 303 verifiers (365 checks)**; no fresh full
365-check replay is claimed. The unrestricted two-convex-polygon target,
Y partial-contact possibilities, and general two-hexagon question remain
unresolved.

## Independent Astra commit-readiness audit

The user requested a fresh Astra review of the entire tracked/untracked diff
and recommendations. The [complete audit](research/reviews/astra-commit-readiness-2026-10-14.md)
reviewed all fifty pre-audit changed/new files, including all earlier
uncommitted cycles. **Verdict: READY to commit as scoped partial research.**
There are no outstanding mathematical or code blockers. Low-severity stale
current status headers and old checkpoint labels were repaired and reread;
historical UNKNOWN records and earlier review outcomes remain preserved
with later-status pointers. The audit itself adds one further new artifact.

Astra freshly replayed the directed-offset algebra certificate, independently
reconstructed residual ideals, and independent whole-edge Y obstruction:
all three targeted checks passed. It verified registry totals 62+302=364,
unique verifier paths, all seven new JSON files, relative Markdown links,
and clean git whitespace. No fresh full 364-check replay was run. The proof
trust boundary includes exact SymPy algebra shared by the independently
reconstructed verifiers, without a retained Bezout/formal proof certificate.
The historical NLSAT input is a provenance record rather than an immutable
byte-for-byte old model snapshot; no mathematical exclusion depends on it.

**Historical recommendations (the two incidence gates and the Y BB gate
have since been completed):** first one bounded incompatible two-parent incidence-design
cycle with H=2P+Q, K=P+2Q and area(P)/area(Q)=3phi+1, requiring complete
boundary words for both base and both substitution dissections before any
coordinate census. Second, conditionally, a genuinely split-edge fractional
interface with one marked subdivision point and two exchanged pieces,
requiring a new finite incidence template before solving. An optional single-
breakpoint Y seam analysis remains separate and cannot establish infinite
existence by itself. Closed directed-offset, whole-edge Y, old fan and finite-
state strip families must not be reopened by larger searches. No Git staging,
commit or push was performed for this review request.

## Historical directed-offset bounded Sol cycle (superseded by exact closure)

**Later status:** the exact three-plus-one proof above supersedes this cycle's
UNKNOWN and unresolved restart. Its historical query/status records remain
unchanged. No solver rerun was needed.

The user authorized execution of Astra's construction gate with an independent
Sol adversary. Both agents completed the fixed four-parameter topology.
[Construction and exact residual](research/searches/ammann-directed-offset-gate-2026-10-14.md),
[generator](research/searches/ammann-directed-offset-gate-2026-10-14.py), and
[fresh hostile review](research/reviews/ammann-directed-offset-hostile-review-2026-10-14.md)
are retained. **Full gate UNRESOLVED; no exact two-class survivor and no
aperiodic pair were found.** No source-patch or parameter-grid expansion ran.

Both agents independently derive arrow-preserving diagonal reflections that
identify opposite role choices within each rhomb type. Eight indexed outputs
therefore reduce to four representatives regardless of source/color-role
occurrence. All seven two-class partitions were retained initially, including
cross-species three-plus-one assignments. A tentative inference that unequal
pair means forced within-type classes was rejected before computation.

The [reviewed two-plus-two obstruction](research/lemmas/ammann-directed-offset-two-plus-two-obstruction-2026-10-14.md)
closes all three two-plus-two assignments for the target. Crosswise pairs
contradict unequal rhomb area totals. Within-type congruence requires equal
squared-edge sums, forcing a_X=1/2; area identities and strict donor interior
then force a_Y=1/2 and h_X=h_Y. This is exactly the reviewed midpoint/common-
triangle component with periodic monohedral omission. **Four three-plus-one
partitions remain.** Their cross-species congruence is still unresolved.

Bounded solver history: maximum 180-second cumulative solver wall, no more
than 127 original eight-output partitions. The command used cap160 with
30-second per-query timeout. Its first three-plus-one branch returned
UNKNOWN/timeout at 30.123 cumulative seconds. The initial driver briefly
entered its next branch, then was interrupted at 49.702 seconds with no
result. First-UNKNOWN automatic stopping is now enforced. The [historical
status record](research/certificates/ammann-directed-offset-gate-historical-run-2026-10-14.json)
is not a feasibility or exclusion certificate. No further solver query ran.

The current exact residual explicitly includes all nonincident strict support
inequalities for every source sector and all eight pentagons, strict donor
containment, twenty-four sector-pair separating-axis disjunctions, and ten
cyclic/reversed correspondences each comparing all ten squared distances.
Its real algebraic constants have defining equations and isolating intervals.
It is an **unqueried corrected system**, separate from the historical
turn-based query. No equivalence of those formulations is assumed.
The [algebra certificate](research/certificates/ammann-directed-offset-gate-algebra-2026-10-14.json)
checks symbolic area identities, exact coordinate hash and domain counts;
it is not a feasibility certificate. The adversary's independently rebuilt
checker verifies symbolic formulas and an asymmetric exact fixture with
sixteen strict source sectors and eight genuine pentagons. Global partition
follows for admissible parameters by exact sector coverage and agreement of
shared source arrows; two congruence classes remain the unsolved gate.

**Stopping/restart condition:** the first UNKNOWN reached the declared stop.
Do not increase timeout, discretize more finely, or generate larger source
patches as an automatic restart. A new algebraic elimination or geometric
invariant for the four three-plus-one assignments is required. An eventual
exact two-class survivor must immediately face the fixed two-by-two
homogeneous/wrong-arrow omission attacks and a universally valid intrinsic
chord/arrow decoder; those later gates were not executed without a survivor.

At that earlier gate checkpoint, the registry had **62 certificate pairs and 299 verifiers (361 checks)**.
Two directed-offset additions are registered read-only: exact algebra replay
and the independent symbolic/fixture check. Both additions **PASSED** [targeted replay](research/reviews/ammann-directed-offset-targeted-replay-2026-10-14.txt), with no retained certificates written. No fresh full 361-check replay is claimed.

## Three-track construction cycle (2026-10-14)

The user authorized three Sol agents on P5/Q14 transitions (Q15 in the request
was interpreted as the established Q14), mixed partial-contact parents, and
Ammann fractional resection. The bounded cycle produced an exact P5/Q14
untileability proof, an all-metric no-mixed-contact theorem for the tested
pentagon/hexagon angle words, and a periodic-omission obstruction to one new
Ammann fan transfer. These are restricted results, not a solution of the
unrestricted problem. Independent cross-reviews and replay scope are indexed
in the [cycle audit](research/reviews/three-track-construction-2026-10-14-audit.md).
No automatic patch growth, quotient growth, or additional repairs were run.

## Historical earlier restart and verification checkpoints

The reviewed checkpoint `99833f7` has been committed and pushed. The user has
authorized the exact P5/Q14 experiment and computational construction with
nonconvex parent patches, with counterexample checks inside the construction
loop. Three Sol agents completed those distinct obligations and cross-reviewed the
results. The exact finite domains are closed; further research must use the
restart conditions below, rather than increasing their bounds. No aperiodic pair or
unrestricted impossibility theorem has been established. Keep both
pentagon-containing pairs and two-hexagon pairs in scope; requiring a pentagon
is a construction preference, not a proved global necessity.

Locked environment verification passed on 2026-10-14. The pushed checkpoint registry has
53 certificate pairs and 277 verifiers (330 checks). Its entire disposable
replay **PASSED**, with no certificates written and original research files
unchanged during verification; [complete output](research/reviews/checkpoint-full-replay-2026-10-14.txt).
The [initial checkpoint audit](research/reviews/checkpoint-diff-audit-2026-10-14.md) records
its repairs, review scope and mathematical obligations. The completed construction
cycle adds four certificate pairs and five independent verifiers: all nine new
registered checks **PASSED**, and all six new retained certificates were unchanged.
That checkpoint registry contained **57 certificate pairs and 282 verifiers (339 checks)**.
This is the earlier full 330-check replay plus targeted verification of the nine
additions, not a fresh full 339-check replay. The [cycle checkpoint audit](research/reviews/construction-cycle-checkpoint-2026-10-14.md)
and [targeted replay output](research/reviews/construction-cycle-targeted-replay-2026-10-14.txt)
record the new evidence and its scope. All commands use `mise exec -- conda run
--no-capture-output -n arisearch <command>`. `mise run replay` verifies the full
registry on a disposable copy; targeted replay is `python
research/searches/verify.py --only SCRIPT` inside that environment.

Earlier progress tables, replay counts and completed-cycle narratives are in
[the historical checkpoint archive](research/searches/discovery-log-2026-10-13-checkpoint-history.md).
They preserve provenance and finite domains; current status below takes precedence.

The subsequent three-track cycle adds one certificate pair and seven verifier
entries: **58 certificate pairs and 289 verifiers (347 checks)** in the registry
at that earlier checkpoint. The eight additions passed targeted replay; no fresh full 347-check
replay was run. See the [new replay transcript](research/reviews/three-track-construction-2026-10-14-targeted-replay.txt)
and cycle audit for independent-review scope and dependency checks.

The completed tracks and next restart conditions are:

1. **P5/Q14 is now untileable:** the [forced-neighbor theorem](research/proofs/p5q14-orientation-transition-2026-10-14-untileability.md) closes the former 28-state restart set. All four normalized central states force a Q at a P native v side; all 16 indexed placements per state create a forbidden T-contact. The exact 64-witness certificate and a fresh reconstruction from atomic coordinates verify the contradiction. The full 1536-case transition domain has no survivor. With the earlier exhaustive word reduction this excludes the fixed P with every equiangular Q14. Do not enlarge patches or periodic quotients for these atoms. A restart must change the actual atomic geometry or palette and rederive its necessary contacts.
2. **Mixed partial-contact parent is excluded at every metric of these words:** the [exact offset construction and theorem](research/searches/mixed-partial-parent-2026-10-14.md) produces a genuine disjoint mixed 11-corner parent, but its exterior right-angle wedge cannot be completed. The complete argument excludes every positive-length P/Q contact for native words P=(90,120,120,90,120), Q=(90,135,135,90,135,135), including staggered and aligned-contained seams. Therefore any plane tiling uses only one species; fixed P omission remains excluded, Q-only existence is not classified by this work. A new mixed-parent route must change the far-angle correlation at right corners or the flat-star palette, not just lengths or child count. The reviewed all-hexagon polygonal-parent perimeter obstruction still applies.
3. **One Ammann fractional rule is closed:** the [center-fan transfer](research/searches/ammann-fractional-resection-2026-10-14.md) glues quarter-rhomb triangles across each rhomb edge. It gives a globally compatible fractional cover and removes equal-whole-triad counts, but every output is a strict convex quadrilateral admitting periodic omission. No contact-class catalogue or speculative repair was run. The earlier J-star 5/7 witness remains only local, with whole-triad frequency obstruction. A future surgery needs explicit convex boundary words with at least five genuine corners, global compatibility, and intrinsic decoding; merely escaping an old invariant is insufficient.

Do not relaunch the straight-edge pinwheel resection: [its entire admissible cut family has a reviewed direct periodic omission escape](research/lemmas/affine-two-convex-straight-edge-resection-periodic-escape.md), independently of the failed200-cell compiler. The full canonical Q7 family and complete P120/105-Q12 palette also have freshly reviewed periodic carriers, not unresolved candidates. Other closed families are indexed below.

## Current mechanism registry

The unrestricted target remains unresolved. Completed B5+1, two-U, old wheel, fan, fixed-source and capped global query domains are not resumed. The mechanisms below are new analytic results or exactly specified finite computations; none establishes an aperiodic pair or a universal impossibility theorem.

| Mechanism / current status | Strongest retained result | Remaining obligation / restart condition |
| --- | --- | --- |
| Six-distinct hexagon with arbitrary hexagon partner — reviewed VALID periodic escape | [Full theorem](research/lemmas/hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md), plus [actual-seam six-color extension](research/lemmas/hexagon-six-colors-arbitrary-partner-2026-10-15.md). | No partner metric/multiplicity remains in this scope; one nonzero period suffices. Fewer distinct lengths require the separate results below. |
| Each hexagon has at least five numerical lengths — reviewed doubly periodic escape | [Complete corollary and final unequal adjacent theorem](research/lemmas/hexagon-five-unequal-adjacent-periodicity-2026-10-15.md), [independent hostile review](research/reviews/hexagon-five-unequal-adjacent-hostile-2026-10-15.md). | All common/unequal palettes and repeat positions covered; six-length cases use the reviewed six/five theorem. Never extrapolate to a member with at most four numerical lengths. |
| Rational Y-pentagon family — reviewed VALID untileability | [Unrestricted prototype theorem](research/lemmas/pentagon-y-unrestricted-2026-10-15.md), [infinite parameter family](research/lemmas/y-pentagon-parameter-family-2026-10-15.md), partial contacts included. | Different metrics outside the stated family or a changed contact mechanism; these exact metrics are closed. |
| Three-sector receiving hexagons — reviewed VALID component obstruction | [Arbitrary cuts and physical splits excluded](research/lemmas/context-dependent-split-receiving-hexagon-obstruction-2026-10-15.md) while donor triangles remain mark-local. | Must change donor geometry, source/retained-vertex incidence, projection domain or the one-H requirement. No cut/split-only scan. |
| Ammann mean-site power cells — reviewed VALID compact-family exclusion | [Exact closed weight-box obstruction](research/lemmas/weighted-ammann-power-small-box-obstruction-2026-10-15.md): mandatory7/6/5cells in every legal source. | Different sites/source metric or separately justified parameter domain; no two-class point in this box. |
| Hat interior-cycle and fixed-frame experiments — completed, limited unreviewed evidence | [11:30direction record](research/searches/astra-direction-2026-10-15-1130.md): two exact convex precursor partitions; eight necessary-angle gates Z3UNSAT. | No candidate, metric or decoder gate. Negative solver evidence is not a reviewed construction-impossibility theorem; a new proposal must change source corner-budget/cross-source incidence. |
| Affine stationary transport — reviewed VALID restricted exclusion | [Equivariant affine theorem](research/lemmas/affine-two-convex-iterable-obstruction.md), [finite transported-species extension](research/lemmas/affine-two-convex-finite-shape-transport.md); non-scalar-power inflation forces parallelograms or no polygon dissection. [Exact rectangle control](research/searches/affine-two-convex-fibonacci-rectangle-control.md). | Finite scalar-power matrices and alternative orientation-dependent hierarchies remain outside; finite transported shapes do not automatically provide their dissections. |
| All-obtuse pentagon/high partner — reviewed VALID | [PPP-density theorem](research/lemmas/contact-structure-high-partner-ppp-density.md): for n>=9 pentagon-only vertices are syndetic; no native PPP angle triple implies untileability at every metric. [Review](research/reviews/contact-structure-high-partner-ppp-density-review.md). | Pentagons with repeated-angle PPP stars, nonobtuse shapes and all other families remain. Uniform positive quadratic counts DO imply bounded gaps; earlier obtuse prose repaired. |
| One-right pentagon/equiangular octagon — reviewed reduction with residual domains | [Native reduction](research/lemmas/contact-right-angle-unrestricted-native-reduction.md), [fresh review](research/reviews/contact-right-angle-hosted-side-necessity-hostile-review.md): no Q-hosted T, all Q contacts whole, only21 native Q masks, flat hosts only three middle P sides of length2u/2v. [Private-side capacity](research/lemmas/contact-structure-right-palette-private-octagon-capacity.md) and [review](research/reviews/contact-structure-right-private-capacity-review.md). | Exactly two private Q slots are closed by the all-metric synthesis below. Zero/one-private repeated-length and zero-private host cases remain subject to the narrower classifications below; no general existence or forcing theorem follows. |
| Symmetric pentagon/octagon channels — reviewed VALID periodic escape | [Exact carrier and positive-parameter family](research/lemmas/contact-structure-right-pentagon-octagon-periodic-carrier.md); [independent quadratic-field checker](research/reviews/contact-structure-right-carrier-independent-check.py), [family slice review](research/reviews/current-exact-convex-source-right-carrier-hostile-review.md). Neither species tiles alone, but the mixed periodic motif kills every displayed pair. | A new candidate must change the symmetric channel geometry; these partners do not classify all arbitrary pairs with the palette. |
| Pinwheel three-triangle fusion — reviewed VALID finite exclusion | [Complete finite record](research/searches/pinwheel-three-triangle-convex-clusters.md), [certificate](research/certificates/pinwheel-three-triangle-convex-clusters.json), [independent checker/review](research/reviews/pinwheel-three-triangle-convex-clusters-review.md):1/6/36 anchored patches, five convex classes, four quadrilaterals and one supplementary pentagon, all periodic omission escapes. | Larger/cut/partial-side clusters are outside. Source decoding is not inherited from a selected pinwheel substitution. [Primary boundary](research/literature/pinwheel-convex-cluster-boundary.md). |
| Irrational radial fans — reviewed VALID pointwise exclusion | [Common-angle theorem](research/lemmas/three-triangle-irrational-fan-angle-obstruction.md), [review](research/reviews/three-triangle-irrational-fan-angle-hostile-review.md): any finite family with positive rational parameter multiples and theta/pi irrational is untileable, including partial contacts and omission. Exact u=(2+i)/sqrt5,u² pair killed. | Rational angles, nonzero affine intercepts and changed corner signatures remain outside. No arbitrary polygon impossibility follows. |
| Six-convex-source reconstruction — reviewed VALID exact fixture, conditional source transfer | [Recovered incidence and primary record](research/literature/current-exact-convex-source-six-reconstruction.md), [profile script](research/searches/current-exact-convex-source-six-profile.py), [explicit thin four-P motif](research/searches/current-exact-convex-source-thin-four-motif.md), [hostile review](research/reviews/current-exact-convex-source-six-hostile-review.md). Four thick/two thin faces recovered; midpoint thin collapse has explicit periodic omission. | Original Penrose arrow/kink compatibility, exact source parameters and universal decoder still unproved. Conditional frequencies(phi,phi,phi,phi,1,1) force balanced fixed macro contents(m,m,m,m,n,n), not a convex partition. |
| Six-child dissection topology — reviewed VALID universal finite theorem | [Every six-child dissection is a native wheel](research/lemmas/six-child-topology-universal-wheel.md), [fresh review](research/reviews/six-child-topology-hostile-review.md); arbitrary convex children>=5 sides, partial contacts and isolated boundary touch handled. [Substitution consequences](research/lemmas/six-child-topology-substitution-consequences.md): no uniform six-child pentagon inflation; stronger positive-conjugate P5/Qn bounds with both parent count gates. | The earlier two-size distinct-angle six-child obstruction now applies to all topologies; [combined synthesis review VALID](research/reviews/six-child-topology-two-size-synthesis-review.md). Seven-child constructions and repeated-angle boundary mappings remain unclassified. |
| General two-private octagon scaffold — reviewed VALID all-metric periodic escape | [Complete theorem](research/lemmas/contact-right-angle-two-private-all-metric-periodic-escape.md), [source review](research/reviews/contact-right-angle-two-private-general-hostile-review.md), [affine review](research/reviews/contact-structure-two-private-octagon-core-all-metric-synthesis-review.md). For every P, exactly two private Q slots force a periodic escape whenever tileable. Nonsymmetric P uses a clean typeR limit and periodic Q scaffold with anchored-band completion; [symmetric synthesis](research/lemmas/contact-symmetric-two-private-all-metric-periodic-escape.md) uses explicit symbolic carriers. Equal/distinct private lengths and all public-side aliases are covered. | Zero/one-private Q remains outside. Every original filling need not be periodic; no existence is claimed for an untileable pair. |
| Equal-private distance3 pair — reviewed VALID restricted universal-period exclusion | [Exact equal-private pair theorem](research/lemmas/contact-right-angle-equal-private-glide-periodicity.md), [finite native analysis](research/searches/contact-right-angle-distance-three-native-analysis.md), [independent ring/global review](research/reviews/contact-right-angle-distance-three-hostile-review.md). All16 radius1 choices were audited independently; clockwise reflected clipping polygons are now normalized, and repaired replays retain both original results. The unique ring transports QQ chains and all P neighbors with a common nonzero period. | Plane existence is not asserted. [Symbolic positive-parameter family](research/searches/contact-right-angle-symbolic-equal-private-glide-family.md) has a [VALID review](research/reviews/contact-right-angle-symbolic-glide-hostile-review.md). The broader two-private existence-of-a-periodic-escape theorem above is distinct from every-original-tiling periodicity. |
| Regular-pentagon six-wheel construction — reviewed VALID complete family exclusion | [Plane theorem](research/lemmas/regular-pentagon-six-wheel-plane-obstruction.md), [potential obstruction](research/lemmas/regular-pentagon-six-wheel-potential-obstruction.md), [exact script](research/searches/regular-pentagon-six-wheel-exact.py), [fresh review](research/reviews/regular-pentagon-six-wheel-hostile-review.md). All0<rho<1 pairs are untileable except rho=1-tan36°, with explicit four-Q periodic escape. | The proposed phi²-inflation[1,5]/[1,6] candidate is permanently killed. A locally disjoint cap does not extend: forbidden108/126 corners inside longer legs supply the repaired global obstruction. New angles or changed support data are required. |
| Binary octagon metric carrier — reviewed VALID unrestricted subfamily exclusion | [All-positive symbolic periodic carrier](research/lemmas/contact-right-angle-no-qq-periodic-carrier.md), [certificate](research/certificates/contact-right-angle-no-qq-symbolic-carrier.json), [independent review](research/reviews/contact-right-angle-no-qq-hostile-review.md). Every positive P in this palette has a grouped binary Q partner with an explicit four-P/one-Q periodic cell. | [Unrestricted binary-Q exclusion](research/lemmas/contact-right-angle-no-qq-binary-native-boundary.md), including partial contacts and derived noQQ, passed the fresh audit. The five-distinct/no-host zero-private domain is closed by the synthesis below; repeated-length and host-plane cases remain open. |
| One-private repeated-middle alias — reviewed VALID unrestricted family obstruction | [Complete all-host theorem](research/lemmas/contact-structure-one-private-repeated-middle-all-host-obstruction.md): w=x with x,y,u,v pairwise distinct and one private Q side is untileable. Native integer counts split into a binary-middle field obstruction or a clean all-R closure contradiction. | [Fresh complete review](research/reviews/contact-structure-one-private-repeated-middle-all-host-hostile-review.md) VALID. Other repeated-side identifications remain outside; the older two-word bridge still requires its explicit extra-middle-R premise. |
| Changed angle/size palette — reviewed VALID complete family exclusion | [Complete theta=720/n family](research/lemmas/sixty-degree-pentagon-equiangular-dodecagon-omission.md), [fresh review](research/reviews/sixty-degree-pentagon-equiangular-dodecagon-omission-hostile-review.md). For every n>=9, P has one theta/four(135-theta/4) corners and Q is an equiangular n-gon. All n!=12 pairs are untileable by complete native-star/corner-weight analysis; n=12 has an explicit central-hexagon periodic P-only escape at every metric. | Different corner signatures and nonequiangular partners remain outside. This entire specific size/angle family is closed without a monohedral classification. |
| Generic zero-private octagon — reviewed VALID full restricted synthesis | [AllR/degree-two reduction](research/lemmas/contact-right-angle-no-qq-generic-zero-private-reduction.md), [native-count(3,3,2) obstruction](research/lemmas/contact-right-angle-no-qq-zero-private-321-obstruction.md), [(4,2,2) clean-core extension](research/lemmas/contact-right-angle-no-qq-zero-private-422-core-reduction.md). New exact tagged geometry replaces numerical privacy; actual-contact persistence and mask symmetry are explicit. | [Complete fresh synthesis review](research/reviews/contact-right-angle-zero-private-full-synthesis-hostile-review.md) VALID. Side collisions and zero-private host planes remain outside. |
| Changed nonequiangular octagon — reviewed VALID exact fixture exclusion | [Exact support-line deformation](research/lemmas/contact-non-equiangular-octagon-one-deformation-obstruction.md), [fresh review](research/reviews/contact-non-equiangular-one-deformation-hostile-review.md). Q has angles112.5,157.5,135^6; its mixed acute star admits a local patch but five forced public unit edges give5q<=p while corner capacity gives4p<=13q. The pair is untileable, retaining arbitrary P-P partial contacts. | A further changed support/metric mechanism must escape these precise contact-budget bounds. No blanket ETE assumption or all-nonequiangular theorem is made. |
| One-private / all five P lengths distinct — reviewed VALID complete classification | [All-metric classification](research/lemmas/contact-right-angle-one-private-all-distinct-periodic-escape.md). Global native integer counts force dimers pointwise; all partial-contact host planes reduce to the aligned periodic ray or the crossed negative-metric ray. [Incidence audit](research/reviews/contact-right-angle-one-private-global-incidence-review.md) and [native bridge audit](research/reviews/contact-right-angle-one-private-native-bridge-hostile-review.md) are VALID. | [Fresh complete audit](research/reviews/contact-right-angle-one-private-all-distinct-complete-hostile-review.md) VALID. General repeated P side lengths remain outside. The separate w=x, pairwise-distinct x,y,u,v family is closed by the all-host obstruction above; its earlier two-word bridge exhaustion alone was insufficient. |
| Ordinary similarity / moved shared boundary — reviewed VALID scheme exclusion | [Complete straight-edge family periodic escape](research/lemmas/affine-two-convex-straight-edge-resection-periodic-escape.md), [fresh review](research/reviews/affine-two-convex-straight-edge-resection-hostile-review.md): every admissible cut preserves equal antiparallel hexagon edges and an explicit2Q periodic carrier. Quarter fixture has covolume17/2. | [Specified200-cell compiler](research/searches/affine-two-convex-pinwheel-quarter-cut-parents.md) independently has insufficient candidates for both parents. New boundary directions/topologies are required; changing only cut position or source depth cannot rescue the scheme. |
| Genuine Q-host fixtures — reviewed exclusions and periodic escape | Nonequiangular Q8 directions(22.5,45,90,135,202.5,225,270,315), four-equal P acute/bevel lengths and private Q host H=2u. Earlier asymmetric Q-host caps fail at a missing far native side pair; the repeated P metric supplies that missing pair. | The private-H2 four-equal fixture is now [untileable after independently reviewed repairs](research/reviews/contact-non-equiangular-four-equal-repaired-hostile-review.md): genuine caps are sparse, and a clean limit requires the absent middlew. The public-H1 variant has an [exact rotated periodic carrier](research/lemmas/contact-non-equiangular-public-h-four-equal-periodic-carrier.md), now [freshly reviewed VALID](research/reviews/contact-non-equiangular-public-h-four-equal-hostile-review.md). No old equiangular whole-Q/contact theorem is imported. |
| Nonequiangular alias fixture — reviewed VALID local exclusion | [Exact support pivot c with P x=w=1](research/lemmas/contact-non-equiangular-octagon-alias-candidate-obstruction.md), [independent review](research/reviews/contact-non-equiangular-alias-hostile-review.md). All four rings in the complete4^5 native domain fail at a mandatory far PP endpoint needing a Q135 side pair absent from Q. | This specific changed alias fixture is closed; not a theorem about all nonequiangular aliases. |
| Two-support nonequiangular Q — reviewed VALID full positive family carrier | [All-positive symbolic family carrier](research/lemmas/contact-non-equiangular-two-support-symbolic-periodic-carrier.md), [independent symbolic reconstruction](research/reviews/contact-non-equiangular-two-support-carrier-independent.py). ANY positive right P(x,u,v,y,w), partner Qword(H,u,w,v)^2 and two changed supports admit1Q/2P periodic cells for arbitraryH>0; all36 endpoints and area identities passed symbolically. | [Complete third audit](research/reviews/contact-non-equiangular-two-support-full-family-hostile-review.md) VALID. Other Qwords remain outside. |
| P5/Q7 branching signature — reviewed VALID full canonical family periodic escape | [Full positive family](research/lemmas/contact-pentagon-heptagon-branched-periodic-carrier.md): every right-palette P has Q7word(A,a,u,w,v,a,B), A=v+w/√2,B=u+w/√2, and an exact2P/2Q periodic cell with true QQQ vertices. [Independent closed-coordinate reconstruction](research/reviews/contact-pentagon-heptagon-branched-independent.py) regenerates all24unrestricted integral partners symbolically. | [Fresh full audit](research/reviews/contact-pentagon-heptagon-branched-hostile-review.md) VALID. Other heptagon metrics remain outside; branching by itself does not force hierarchy. |
| P120/105 + equiangular Q12 — reviewed VALID full palette periodic escape | [Complete metric classification](research/lemmas/contact-pentagon-120-105-dodecagon-periodic-escape.md): unrestricted contacts force x=y,u=v and regular Q; every positive remaining metric has an exact6P/1Q triangular periodic cell. [Independent alternate-field native reconstruction](research/reviews/contact-pentagon-120-105-dodecagon-independent.py) verifies42whole-edge partners and all-w>0 support signs. | [Fresh complete audit](research/reviews/contact-pentagon-120-105-dodecagon-hostile-review.md) VALID. The entire stated angle palette is closed; mixed PPP and different Q angles remain outside. |
| Mixed-PPP P5/Q14 third-angle palette — exact untileability | [Forced-neighbor theorem and certificates](research/proofs/p5q14-orientation-transition-2026-10-14-untileability.md): all 64 indexed forced-Q placements have forbidden T-contact; full 1536 transition cases also fail. Fresh direct-coordinate reconstruction independently recovers the four central states and all witnesses. | Former 28-state restart is closed, including fixed P with any equiangular Q14 via the earlier complete word audit. Change atoms/palette before reopening; no larger quotient search. |
| Nonconvex polygonal-parent construction — mixed seam obstruction | [Perimeter theorem](research/lemmas/nonconvex-parent-hexagon-perimeter-bound.md) excludes all-hexagon finite polygonal similarity hierarchies. [New mixed partial-parent theorem](research/searches/mixed-partial-parent-2026-10-14.md) excludes all positive P/Q contacts for the tested 90/120 and 90/135 native words, not just their eight old full-edge parents. | Change right-corner far-angle correlations or flat palette. Side-length changes and more children cannot fix this mixed-contact obstruction. P-only controls are finite local patches; Q-only existence is not classified. |
| Ammann cross-source J-star / fractional fan — local 5/7 witness; new fan excluded | [J-star resection](research/searches/contact-structure-ammann-j-star-resection.md) remains a local strict-convex 5/7 witness with omission excluded. [New edge-fan rule](research/searches/ammann-fractional-resection-2026-10-14.md) supplies an exact global fractional cover, but all outputs are convex quadrilaterals with periodic omission. | Equal whole-triad cover still contradicts source frequencies. New >=5-corner fractional boundary words, global two-class compatibility and every-tiling decoder are required; fan rule is closed. |
| Ammann K/L replacements — reviewed fixed schemes closed | [Single triad4/8 gate](research/searches/contact-structure-ammann-corner-triad-gate.md), [four double-corner alternatives](research/searches/contact-structure-ammann-double-corner-gate.md); the6/6 branch has a separate exact Q-only periodic escape. | The [independent review](research/reviews/ammann-cross-source-resections-independent-review.md) confirms these fixed boundary gates and the 6/6 periodic omission. Any convex 6/7 realization is excluded by the reviewed hexagon/higher-side theorem, although tileability is unclassified. All four fixed double-corner schemes are closed for the target; larger or fractional replacements remain outside. |

## Inherited results and paused mechanisms

The completed unique-B-star, complementary two-angle hexagon and eleven-word
B5+1 families remain closed within their stated hypotheses. Distinct,
non-120 complementary three-angle coverage retains its stated resonance domain.
The original two exact pentagon/hexagon candidates are falsified. The full
[historical mechanism index](research/searches/discovery-log-2026-10-13-checkpoint-history.md)
links all older proofs, certificates, reviews and finite search domains.

- The [global two-hexagon census](research/lemmas/two-hexagon-global-census.md)
  remains paused: 316 stored rank-at-most-three covering types were checked;
  ranks 4 through 10 and exhaustive regeneration of the flat census were not.
  Inconclusive queries require a new geometric constraint or decomposition,
  not an increased timeout. Preserve noncovering parents if reopening.
- [Ammann three-shape forcing](research/lemmas/ammann-forcing-aperiodicity.md)
  is reviewed on its stated generic domain. Two-class convex replacement and
  universal decoding remain separate obligations; the old Lemma S density
  proposal remains unresolved. Generalized collapse exhaustiveness is still
  [unresolved outside the reviewed original domain](research/reviews/ammann-two-class-exhaustiveness-review.md).
- The [kite/dart recomposition](research/reviews/kite-dart-exclusion-audit-rereview.md),
  [edge attachments](research/reviews/kite-dart-edge-attachment-audit.md),
  fixed-unit Robinson compiler and old whole-source fusion schemes retain
  their exact exclusions. New cuts, branching incidence or a changed source
  hypothesis must be specified before any new enumeration.
- Periodic partner constructions for V/V, Y/Y, U/W and V/W do not classify
  arbitrary independently chosen metrics. Repeated-length and irrational-angle
  hexagon families retain the exclusions and residual domains in the archive.
  No closed family is reopened merely by increasing patch depth.

## Established structural constraints

| Result | Status and scope | Proof and review |
|---|---|---|
| Monohedral escape; exclusion of triangles and quadrilaterals; rank-two side-count inequality | Internally checked. The torus inequality does not exclude rank-one periods. | [Side-count proofs](research/lemmas/side-count-and-monohedral-obstructions.md) |
| Every tileable finite convex protoset has a member with at most six sides | Fresh independent re-review VALID (2026-10-10). Includes partial contacts and T-junctions. | [Proof](research/lemmas/side-count-and-monohedral-obstructions.md), [review](research/reviews/global-side-count-review.md) |
| A hexagon paired with a polygon of more than six sides cannot be aperiodic | Fresh independent re-review VALID (2026-10-10). Depends on the cited unrestricted monohedral hexagon classification. | [Proof](research/lemmas/hexagon-limit-and-periodicity.md), [review](research/reviews/hexagon-higher-side-review.md) |
| A tileable two-hexagon pair admits an edge-to-edge, trivalent limit tiling | Defect-free limit adversarially re-reviewed after the uniform sector-disk repair. Honeycomb combinatorics and at least one-third same-type contacts follow; arbitrary periodicity does not. Fresh uniform vertex-separation re-review is valid. | [Proofs and review links](research/lemmas/hexagon-limit-and-periodicity.md) |
| Pentagon curvature and relative density constraints | Reviewed. An aperiodic (5,6) pair requires positive-density subdivision or excess-valence defects. | [Proof](research/lemmas/pentagon-curvature.md), [review](research/reviews/pentagon-curvature-review.md) |
| Uniform density when a subfamily cannot tile | Fresh independent review VALID. Every fixed-radius disk meets the complementary types; area/count lower bounds follow. Hypothetical aperiodic two-hexagon pairs require both types at positive lower density in every admitted tiling. | [Density theorem](research/lemmas/two-type-uniform-density.md), [review](research/reviews/two-type-uniform-density-review.md) |
| No angle multiset summing to pi forces edge-to-edge contacts | Proved and independently re-reviewed after isolated-contact repair. Does not force trivalence. | [Proof](research/lemmas/angle-nonresonance-edge-forcing.md), [fresh review](research/reviews/angle-nonresonance-sol-rereview-2026-10-19.md) |
| All angles strictly between pi/2 and pi force edge-to-edge trivalence | Proved and reviewed; excludes all-obtuse (5,5) and aperiodic (5,6) pairs. | [Proof](research/lemmas/obtuse-edge-forcing.md), [review](research/reviews/obtuse-edge-forcing-review.md) |
| Convex fusion transfers strong aperiodicity under explicit source/partition hypotheses | Conditional theorem has a fresh VALID review for its stated unmarked-source and exact-partition hypotheses. No usable source partition is certified. | [Proof](research/lemmas/convex-cluster-fusion.md), [fresh review](research/reviews/convex-cluster-fusion-basic-fresh-rereview.md) |
| Finite convex multitile clusters cannot occur in everywhere-trivalent edge-to-edge convex tilings | Proved and independently re-reviewed. Fusion must use a source with combinatorial defects. | [Proof](research/lemmas/convex-cluster-fusion.md), [fresh review](research/reviews/trivalent-fusion-sol-rereview-2026-10-19.md) |
| Real corner/edge frequency balance | Proved necessary conditions; repaired after hostile review; independent re-review pending. Not a global realization theorem. | [Proof](research/lemmas/frequency-balance.md), [review](research/reviews/frequency-balance-review.md) |

Thus the surviving side-count possibilities are a pair containing a pentagon,
or two hexagons. These constraints do not resolve either general case.

## Paused binary-hexagon obligation ledger

For B with native side word `pppqqq`, use four arc categories: N has no legal
homogeneous triple; C has both native angles120; P has one120 angle and one
other angle; M has a noncentral mixed2+1 homogeneous triple. The four
homogeneous lines intersect only at C. Distinct p,q and `0<delta<30` remain
explicit hypotheses. Reflection may swap both native arc orders; exchanging
length names requires the reviewed A normalization and never changes the
aperiodicity definition.

| Domain | Strongest current result | Exact artifact / remaining obligation |
| --- | --- | --- |
| At least one N arc | Every tileable member has a reviewed periodic escape | [No-homogeneous](research/lemmas/branching-hexagon-two-run-no-homogeneous-star-classification.md), [one-noncentral](research/lemmas/branching-hexagon-two-run-one-noncentral-homogeneous-arc.md), [center/N necessity](research/lemmas/branching-hexagon-two-run-pp-center-no-qq-homogeneous-classification.md) |
| M/M, both relative native orders | Untileable; forward and complete reverse obstruction independently VALID | [Forward](research/lemmas/two-homogeneous-forward-mixed-arcs-obstruction.md), [complete reverse](research/lemmas/two-homogeneous-opposite-mixed-arcs-full-obstruction.md), [fresh whole reverse review](research/reviews/two-homogeneous-opposite-mixed-arcs-full-obstruction-review.md) |
| C/M, up to length normalization | Complete periodic-escape classification, independently VALID | [Center/mixed](research/lemmas/two-homogeneous-center-mixed-qq-classification.md) |
| C/P, up to length normalization | Complete periodic-escape classification, independently VALID | [Center/pure](research/lemmas/two-homogeneous-center-pure-qq-classification.md), [fresh whole-proof review](research/reviews/two-homogeneous-center-pure-qq-classification-review.md); all four phase/domain/native-metric transfers checked |
| C/C | Closure requires p=q, outside distinct-binary scope | Both equal120 arcs have unit chain norm2; closed positive p and q chains therefore require2p=2q |
| P/M and P/P | OPEN; no actual necessity/realization theorem retained | Both-end native contacts, allowable AA seams and actual phase must be handled. Old no-qq-homogeneity exclusion and center-slot arguments do not apply |

The [same-slot](research/lemmas/branching-hexagon-two-run-pp-center-periodic-family.md)
and [cross-slot](research/lemmas/branching-hexagon-two-run-pp-center-cross-periodic-family.md)
positive carriers are independently VALID on their full exact domains, both
admissible quadratic branches and their coalescence. They provide sufficiency,
not arbitrary-pair necessity. Equal lengths and arbitrary A remain outside the
negative binary-family classifications. No whole parent-family closure or
unrestricted impossibility theorem is claimed.

## Paused Cairo obligation ledger

[The native master reduction](research/lemmas/partial-contact-cairo-two-cross-native-reduction.md)
retains the complete72-pattern/13-orbit/7830-flat domain and493 exact seam
exclusions. Actual-order refinements and native Euclidean carriers replace
local feasible balances by reviewed periodic witnesses where proved. The
[seven-target signed native map](research/lemmas/partial-contact-cairo-mixed-quotient-seven-stratum-reduction.md)
is independently VALID. The [ray459 theorem](research/lemmas/partial-contact-cairo-mixed-quotient-fixed-ray459-periodic.md)
now has a fresh full native-geometry/links/holonomy/coverage VALID review.
[The six-target synthesis](research/lemmas/partial-contact-cairo-mixed-quotient-six-stratum-reduction.md)
removes that entire1D ray and is independently VALID after its separate synthesis review.

The conservative necessary residual targets are:

- dimension2: separated46, separated49, orbit6 flat239 only on
  `sqrt(3)*a/4 < b < a/sqrt(3)` with a=Pa,b=Pb;
- dimension1: orbit1 flat759, orbit6 flat906, orbit7 flat575.

All original positive/private active-event and actual-order domains remain
in force. Internally repeated arms and three/four shared-arm coincidences are
outside this full two-sharing reduction. No remaining primal establishes
tilability. No claim is made that every original tiling of a killed metric
is periodic; one admitted periodic witness suffices to kill aperiodicity.

Preserved bounded negatives: ray759 selected10-face proposal reached its
1,000,000-node cap; ray575 selected8-face proposal exhausted909,775 nodes;
ray906 selected10-face proposal exhausted8,995 nodes; low239 selected20-face
proposal reached its2,000,000-node cap. These are finite-model results only,
not unrestricted untileability. Exact domains and certificates remain in
[the native search](research/searches/partial-contact-cairo-mixed-quotient-native-search.py)
and corresponding subject records. Full residual-color models retained only
necessary primals. Further quotient-size or balance-model expansion is blocked
without a new geometric constraint or proved finite-model property.

## Dependency gates and closed-route restart rules

Retain the status in the structural table above. Repaired angle-nonresonance,
trivalent fusion and real frequency balance are not silently
promoted by successful finite replays. Intrinsic deterministic-state arguments
require their explicitly stated neighbor uniqueness; their repaired review
obligation is not replaced by broader periodic examples.

The fixed-unit Robinson source compiler remains closed inside the regular
fixed-slope/local-matching boundary. Its generalized audit covered409 objects,
with all mandatory V boundaries excluded; singular selections outside that
boundary are unclassified. Reopen only changed exact cuts, scale, slope or
another used assumption that removes the actual obstruction; do not rerun
intercept/residual filling searches. [Source gate and checklist](research/lemmas/pentagrid-robinson-generalized-source-gate.md).

Arbitrary V/V and Y/Y compatibility needs a new necessity invariant; selected
periodic partners are not arbitrary-pair classification. Area-compatible U/V
nonhomothetic existence and forcing remain blocked. The retained phi3 SMT
trial remains historically UNKNOWN at120.205638s; the later exact golden-U/V
search exhausted the 5U+8V parent, independently of that timeout.
[Exact old trial](research/searches/pentagrid-golden-metric-phi3-macro.md),
[later exclusion](research/lemmas/convex-substitution-golden-uv-all-lambda.md).
Ammann now has a reviewed three-shape forcing proof on its stated generic
domain, but fusion still lacks a two-class convex partition and unrestricted
forcing for the final shapes.
[Current source proof](research/lemmas/ammann-forcing-aperiodicity.md).


## Whole-cell convex fusion of strictly obtuse sources

**Proved and independently Sol-reviewed.** No convex polygon
admits a nontrivial finite dissection entirely into strictly obtuse convex
polygons. At a boundary transition between two piece labels, their two
positive sectors would sum to more than 180 degrees; finite boundary labels
must change unless a single convex piece contains the whole boundary and
hence the whole polygon. The argument includes T-junctions and original
outer vertices. Thus whole-cell convex fusions cannot reduce the congruence
palette of an all-obtuse source tiling, at any finite cluster size.
[Short proof and scope](research/lemmas/strictly-obtuse-convex-fusion-obstruction-2026-10-19.md),
[hostile review](research/reviews/strictly-obtuse-convex-fusion-sol-review-2026-10-19.md).
This is an elementary restricted obstruction with no novelty claim. It does
not apply to the retained Method3 source (75-degree and right corners),
Penrose rhombs, or Robinson triangles; no currently retained aperiodic source
is asserted to satisfy its hypotheses. Two squares show why right angles
cannot be admitted. Arbitrary cuts through source tiles remain outside.
The broad mixed-pair periodicity route remains blocked without an actual
new global extension or periodic-witness mechanism; no finite search was
launched and no unrestricted impossibility claim follows.


**Intrinsic Penrose rhomb-center Voronoi omission gate, 2026-10-19; Sol-reviewed.**
A tile-local isometry-equivariant site on an unmarked rhomb is uniquely its
center, by its half-turn symmetry. The old floating diagnostic has now been
closed for one exact source occurrence: level-5 rhomb index23 has a strict
convex quadrilateral Voronoi cell. Its source-union boundary distance squared
is `7+(37/4)phi>9`; its four vertex radii squared are
`3/16+phi/8,1/4,1-phi/4,1/4`, all below1. Exact clipping checks all429 other
centers, and every omitted source center is at distance at least3, so none
can cut the cell. Author primary recurrence is retained; exact labelled
`F(sun) subset F^5(sun)` supplies a nested expanding plane substitution
source containing the witness (standard Robinson base pairing is imported
from the author source). Every convex quadrilateral has a periodic monohedral
tiling, so any two-shape output protoset containing this class fails omission.
No full class census, universal source-language claim, or shape-only forcing
claim follows. Context-dependent/marked sites and weighted diagrams are
outside the domain. [Scoped report](research/searches/penrose-center-voronoi-quadrilateral-2026-10-19.md),
[producer](research/searches/penrose-center-voronoi-quadrilateral-2026-10-19.py),
[certificate](research/certificates/penrose-center-voronoi-quadrilateral-2026-10-19.json),
[author implementation](research/sources/penrose-preshing-author-2026-10-19.py),
[independent Sol review](research/reviews/penrose-center-voronoi-sol-review-2026-10-19.md).
Stop this intrinsic site rule; the scoped exact claim passed independent review.


## Seven minimal five/four supports: nonresonance and explicit escape (2026-10-19)

[Exact gate and construction](research/searches/hexagon-five-four-nonresonant-support-2026-10-19.md): all seven affine angle supports contain the equiangular point, hence no finite pi-sum hyperplane is an identity. On the explicit compact angle slice [3/5,4/5]^12 the positive bound makes the exhaustive pi-sum candidate domain twelve singletons; none is feasible. Each support therefore has a nonempty relatively open nonresonant angle domain. This statement alone supplies no metric closure.

A separate exact radical construction closes both native polygons with distinct lengths (2,1,101/100,51/50,103/100), strictly convex all-obtuse corners, and angle rows compatible with masks 1118212,2625540,3543044. Each shape admits an explicit two-orbit monohedral lattice tiling by alternating vertical strips via halfturns about side midpoints, so this pair has immediate periodic escape. Exact algebraic script passed; [certificate](research/certificates/hexagon-five-four-nonresonant-support-2026-10-19.json). The broader family result below supersedes this one-witness scope. No longer solver or blind angle grid was launched.


### Strengthening: three entire signed-star support families have periodic omission

Exact augmented ranks strengthen the preceding witness: masks 1118212,2625540,3543044 each have support rank4, block-equation rank4, and stacked rank4. Their affine angle spaces equal the four consecutive-triple-sum spaces. Thus for **every** strictly convex common-length metric satisfying any of these supports, side0 and side3 of each polygon are equal and antiparallel. A general convex-strip proof (allowing slanted period and using a shear only to analyze the strip) shows each polygon separately admits a two-orbit monohedral lattice tiling. This is a conditional periodic omission of all three support families and every larger support containing one of them; metric existence is not assumed or inferred from the angle space. [Updated proof and exact rank checks](research/searches/hexagon-five-four-nonresonant-support-2026-10-19.md), [independent Sol hostile review](research/reviews/hexagon-five-four-nonresonant-support-sol-review-2026-10-19.md). The other four minimal supports received the structural gate below.

### Two further signed-star support families admit periodic omission

Exact row reduction for mask 20774 forces A's native angle triples `a0+a1+a2=a3+a4+a5=2` (angles in units of pi). Mask 22550 forces the corresponding triples for both A and B. In every closed strictly convex metric satisfying either mask, the relevant polygon therefore has equal antiparallel native sides 0 and 3. The reviewed general strip theorem gives a two-orbit monohedral periodic tiling of that polygon. This eliminates five of the seven minimal signed-star support families, conditional on metric existence, without requiring a mixed tiling. The [scoped proof](research/lemmas/hexagon-five-four-two-more-universal-omissions-2026-10-19.md), [exact checker](research/searches/hexagon-five-four-four-support-structural-gate-2026-10-19.py), and [independent Sol hostile review](research/reviews/hexagon-five-four-two-more-support-sol-review-2026-10-19.md) all passed, including independent atlas and geometric fixture replays.

The remaining masks 33416 and 41032 have no forced single-species angle triple or angle equality in the tested affine rowspaces. An existing exact closed strictly convex metric satisfies both yet fails the H1 antiparallel condition for both polygons; distinct native color lengths also rule out the particular H2/H3 equal-side patterns. These limited tests do not rule out other periodic carriers or aperiodic plane tilings. At this stage no mixed carrier was known for either mask. The changed four-face geometry below resolves 41032; the affine structural gate itself stops here rather than becoming a larger algebraic/solver run.

### Sixth minimal support: a universal mixed four-face carrier

Mask 41032 consists exactly of the four native angle equations
`a0+b0+b1=a1+a2+b2=a3+b3+b4=a4+a5+b5=2pi`.
A literal twelve-side pairing of two A discs and two reflected B discs
has eight circular three-corner links using precisely these four equations,
each twice. Its connected orientable quotient has `(V,E,F)=(8,12,4)`,
so it is a torus. For every closed strictly convex common-length metric on
this support, the side pairings glue equal Euclidean segments and every
vertex has total angle `2pi`. The resulting complete nonsingular flat
torus develops to a plane tiling with two independent translation periods.
Thus every metric on 41032, and on any larger support containing it, has a
periodic escape. [Self-contained theorem](research/lemmas/hexagon-five-four-mask41032-universal-periodic-sol-2026-10-19.md),
[exact incidence replay](research/searches/hexagon-five-four-open-metric-gate-sol-2026-10-19.py),
[certificate](research/certificates/hexagon-five-four-open-metric-gate-sol-2026-10-19.json),
[fresh Sol hostile review](research/reviews/hexagon-five-four-mask41032-universal-periodic-hostile-sol-2026-10-19.md).
At this stage only minimal mask 33416 remained open in this necessary signed-star atlas; the subsequent carrier below closes it.

### Open realizable metric families and exact generic angle boundary

At the retained exact row1 metric, the normalized common closure matrix
has final-four-column determinant `-1/4`. Its explicit inverse solves the
other four shared lengths analytically over a relatively open
seven-dimensional neighborhood in either affine support 33416 or 41032,
preserving positive distinct lengths and strict convexity. Each support
has exactly four identity `2pi` corner triples and no identity `pi`
multiset; a generic feasible point in the neighborhood has no other
local angle relation. For 33416, genericity excludes every periodic torus
carrier needing an extra vertex equation; the four-identity carrier
constructed below shows that this genericity gate cannot yield an
aperiodic candidate. Plane tiling existence for these metrics need not
be decided to establish their periodic escape.
[Proof](research/lemmas/hexagon-five-four-open-metric-families-sol-2026-10-19.md)
and [independent Sol hostile review](research/reviews/hexagon-five-four-open-metric-families-hostile-sol-2026-10-19.md).

### Seventh minimal support: a universal mixed four-face carrier

Mask 33416 also has a literal four-face torus carrier, with two A copies
and two reflected B copies. Its twelve complete native-side pairings use
matching colors. They form eight circular three-corner links: precisely
the four mask identity triples, each twice. The connected orientable
quotient has `(V,E,F)=(8,12,4)`. For every closed strictly convex
common-length metric on this support, its equal-length edges and `2pi`
vertex links give a complete nonsingular flat torus. Development of the
universal cover yields an edge-to-edge plane tiling with two independent
translation periods. No extra angle relation or genericity is needed.
[Self-contained proof](research/lemmas/hexagon-five-four-mask33416-universal-periodicity-sol-2026-10-19.md),
[exact incidence replay](research/searches/hexagon-five-four-mask33416-carrier-sol-2026-10-19.py),
[certificate](research/certificates/hexagon-five-four-mask33416-carrier-sol-2026-10-19.json),
and [fresh independent Sol hostile review](research/reviews/hexagon-five-four-mask33416-universal-periodicity-hostile-sol-2026-10-19.md)
all passed. Every one of the seven minimal signed-star supports now has a
universal periodic escape. This does not classify other four-length B words
or the unrestricted two-convex-polygon problem.

### Entire fixed A/B native-word family has a periodic escape

**Proved, separately Sol hostile-reviewed:** Fix A=`(0,1,2,0,3,4)` and
B=`(0,1,1,0,2,3)` with five distinct positive common color lengths. If
these two closed strictly convex hexagons tile the plane under arbitrary
isometries, reflections, partial contacts, and possible species omission,
then the same pair admits a **doubly periodic** tiling. The original tiling
need not itself be periodic or edge-to-edge. The reviewed defect-free
hexagon limit supplies an edge-to-edge trivalent tiling. A monohedral
limit has a periodic tiling by the imported unrestricted convex-hexagon
classification. For a mixed limit, its actual realized signed-star set
satisfies the independently reconstructed finite necessary predicate:
full corner cover, endpoint continuation, and one witnessed forced-AA-dimer
corona. It is one of 446 supports and contains one of seven certified
minimal supports. The five monohedral strip implications and two mixed
flat-torus carriers cover all seven. This proof never assumes that a
formal corona extends to the plane and never uses the old timed-out metric
query. [Self-contained restricted theorem](research/lemmas/hexagon-five-four-fixed-native-unrestricted-periodicity-sol-2026-10-19.md)
and [fresh independent global Sol hostile review](research/reviews/hexagon-five-four-fixed-native-unrestricted-periodicity-hostile-sol-2026-10-19.md).
The same reviewed conclusion extends by B relabeling/reflection to all
twelve words in its dihedral orbit, exactly the full-cover 22-star atlas
rows; the independent reviewer separately checked this corollary.
Stop this fixed-word branch: it cannot provide the sought aperiodic pair.
Restart only with a genuinely different B side word, another side-count
family, or a changed construction mechanism. The unrestricted two-convex
tile problem remains open in this repository.

### Changed B word: the twelve ten-star rows have periodic escape

For A=`(0,1,2,0,3,4)` and B=`(0,0,1,2,3,1)`, with five distinct
positive common lengths, the reviewed upper atlas has ten signed stars,
all **species-pure**. No mixed edge-to-edge trivalent plane tiling is
possible: an A/B full-side contact would make a mixed endpoint star, and
the whole-side adjacency graph is connected. The reviewed defect-free
hexagon limit therefore becomes monohedral; the imported unrestricted
monohedral convex-hexagon classification gives a periodic tiling. This
proves that any unrestricted tileable pair with these words has a periodic
escape. The same holds for all twelve cyclic/reversed B words, exactly
the full-cover ten-star atlas rows. A separate exact `2^10` necessary
support check retained 14 masks and three minima, all forcing an A
monohedral strip; that implication is valid but its mixed-source premise
is vacuous here. [Restricted proof](research/lemmas/hexagon-changed-word-ten-star-periodicity-sol-2026-10-19.md),
[exact replay](research/searches/hexagon-changed-word-ten-star-support-sol-2026-10-19.py),
[certificate](research/certificates/hexagon-changed-word-ten-star-support-sol-2026-10-19.json),
and [fresh independent Sol hostile review](research/reviews/hexagon-changed-word-ten-star-periodicity-hostile-sol-fresh-2026-10-19.md)
all passed. Stop this twelve-word orbit; do not infer results for the
remaining full-cover B words from this orbit's pure-star structure.

The 84 full-cover B words split into seven dihedral orbits of size twelve.
The two reviewed orbits above close 24 words. Five remain: representatives
`(0,0,1,1,2,3)` (12 stars, 2 formal coronas), `(0,0,2,1,1,3)`
(12,1), `(0,1,0,2,1,3)` (12,1), `(0,1,2,0,1,3)` (16,4), and
`(0,1,2,0,3,1)` (32,100). These are atlas statistics only; no feasibility
or plane tiling is inferred. A fresh scheduled Astra assessment is
choosing changed mechanisms for the next round.

## Single-period edge-to-edge escape (2026-10-19)

For any finite set of compact convex polygons, a native edge-to-edge tiling
with one nonzero translation implies that the set admits another native
edge-to-edge tiling with two independent translations. A bounded full-side
walk from a tile to its translated copy discretizes all absolute orientations
relative to the fixed period. Complete cylinder collars centered at actual
tile centroids then have finitely many exact types up to translation. Two
equal collars can be spliced by repeating the whole-tile layer between
them; the second period may be skew. The [proof](research/lemmas/edge-to-edge-single-period-double-period-escape-2026-10-19.md)
passed [fresh independent Sol hostile review](research/reviews/edge-to-edge-single-period-double-period-escape-hostile-sol-2026-10-19.md),
including seam, symmetry, reflection, and coverage checks. This does not
transfer an original period through an unrelated edge-to-edge limiting
operation, and does not apply directly to unrestricted partial contacts.
No novelty claim or solution of the main problem follows. Restart application
only for a candidate with forced edge-to-edge tilings and an unbounded
obstruction to all rank-two periodic tilings.

## Scheduled 18:22 Astra directions and sixteen-star gate

The fresh Astra assessor selected (1) constructive triage of a sixteen-star
four-corona B word and (2) chirality-weighted Hat power cells. The first
gate is complete and [independently Sol hostile-reviewed PASS](research/reviews/hexagon-sixteen-star-periodicity-hostile-sol-2026-10-19.md).
For B=`(0,1,2,0,1,3)`, exact enumeration of all `2^16` supports under
full corner cover, seam continuation and witnessed dimer corona retains
190 masks with six inclusion minima. Every minimum forces A's native
triple-angle sum `a0+a1+a2=2pi`; the reviewed general strip construction
gives A a doubly periodic monohedral tiling for every closed strictly convex
metric on any retained support. The defect-free limit handles unrestricted
original contacts, with monohedral limits handled by the imported
unrestricted hexagon classification. This closes the entire twelve-word
dihedral B orbit, exactly the full-cover sixteen-star atlas rows.
[Scoped proof](research/lemmas/hexagon-sixteen-star-periodicity-sol-2026-10-19.md),
[exact replay](research/searches/hexagon-sixteen-star-support-sol-2026-10-19.py),
[certificate](research/certificates/hexagon-sixteen-star-support-sol-2026-10-19.json).
No metric search was run because every necessary support already has a
periodic escape. Stop this orbit; other B orbits are not implied.

The second Astra track's fixed-site weighted Hat interval and first-event
calculations passed [fresh Sol hostile review](research/reviews/hat-chiral-weighted-power-sol-hostile-2026-10-19.md).
With intrinsic Hat site `p0=(5/8,5sqrt(3)/8)` and relative power weight
`lambda` assigned by source chirality, all source sites retain nonempty
compact convex cells for `lambda` in `[-1/4,1/4]`. Three certified cells
from a genuine level-3 H occurrence have exactly five, six, and seven
sides throughout that interval, so no two-class output occurs there.
The [scoped report](research/searches/hat-chiral-weighted-power-gate-2026-10-19.md),
[exact producer](research/searches/hat-chiral-weighted-power-gate-2026-10-19.py),
and [certificate](research/certificates/hat-chiral-weighted-power-gate-2026-10-19.json)
also locate first local incumbent transitions at `226/69` and `-249/68`.
At those exact event values, the witnessed equal-sided pair has unequal
exact areas; sampled cells immediately around them are recorded. The
uniform source-site survival proof covers only the small interval, and
the event samples are not a full parameter-chamber or global palette
census. Stop the small-weight branch; reopen larger weights only with
a strengthened all-site survival argument or explicit handling of
disappearing cells, plus genuine transition-cell analysis.

### Twelve-star two-corona B orbit also has periodic escape

For B=`(0,0,1,1,2,3)`, all `2^12` necessary support masks were checked:
ten survive and minima are 1622 and 2216. The first forces A's
equal-antiparallel strip condition. The second has exactly the four
angle triples of the reviewed 33416 flat-torus carrier. A fresh literal
incidence check shows all twelve carrier side pairs retain equal colors
for this changed B word and all eight three-corner vertex links still
have the required `2pi` sums. Thus every realizable closed strictly
convex metric on either minimum has a rank-two periodic escape. The
reviewed defect-free limit and monohedral branch extend the conclusion
to any unrestricted plane tiling. The dihedral orbit has twelve words,
exactly the full-cover twelve-star/two-corona atlas rows.
[Scoped theorem](research/lemmas/hexagon-twelve-star-two-corona-periodicity-sol-2026-10-19.md),
[exact replay](research/searches/hexagon-twelve-star-two-corona-support-sol-2026-10-19.py),
[certificate](research/certificates/hexagon-twelve-star-two-corona-support-sol-2026-10-19.json),
[independent Sol hostile review](research/reviews/hexagon-twelve-star-two-corona-periodicity-hostile-sol-2026-10-19.md),
and [independent verifier](research/reviews/verify_hexagon_twelve_star_two_corona_hostile_sol.py)
all passed. Stop this orbit. Four of the seven original full-cover B orbits
(48 of 84 words) now have reviewed periodic escapes; the other three
orbits are `(0,0,2,1,1,3)` (12 stars, one corona),
`(0,1,0,2,1,3)` (12, one), and `(0,1,2,0,3,1)` (32, one hundred).
These are unresolved necessary-atlas branches, not known tileable pairs.

### Two twelve-star one-corona orbits: species-pure obstruction

The atlas for B=`(0,0,2,1,1,3)` and B=`(0,1,0,2,1,3)` has, in each
case, twelve endpoint-closed signed stars: four A-only and eight B-only.
Exact replay checks all 24 words in their two disjoint dihedral orbits.
No mixed trivalent edge-to-edge plane source can have an A/B seam, since
its endpoint would be a mixed star; the full-side adjacency graph is
connected. The reviewed defect-free hexagon limit of any unrestricted
tiling is therefore monohedral, and the imported unrestricted monohedral
classification supplies a periodic tiling. Both full twelve-word orbits
have periodic escapes, conditional on tileability, without any metric
search or 4096-support enumeration. [Scoped proof](research/lemmas/hexagon-two-twelve-star-one-corona-pure-sol-2026-10-19.md),
[exact replay](research/searches/hexagon-two-twelve-star-one-corona-pure-sol-2026-10-19.py),
[certificate](research/certificates/hexagon-two-twelve-star-one-corona-pure-sol-2026-10-19.json),
and [fresh independent Sol hostile review](research/reviews/hexagon-two-twelve-star-one-corona-pure-hostile-sol-2026-10-19.md)
all passed. Six of seven full-cover B orbits (72 of 84 words) are now
closed for this fixed A. The sole remaining orbit has representative
B=`(0,1,2,0,3,1)`, 32 signed stars and 100 formal coronas. Its first
candidate-producing gate is active; it has no established plane tiling.

### Negative-weight Hat five/five/eight witness chamber

For the same intrinsic Hat site and chirality-weighted power rule, the
closed interval `[-62437/17000,-62403/17000]` lies just below the first
negative witness transition. Exact finite-source clipping plus radius-10
omitted-site exclusion certifies three actual source cells with side
counts `(5,5,8)` throughout the interval. The two pentagons have unequal
exact areas: their difference divided by `sqrt(3)` is a quadratic whose
three Bernstein coefficients on this interval are strictly positive.
Thus the three witnessed cells still force at least three congruence
classes throughout this narrow chamber. [Scoped report](research/searches/hat-negative-weight-congruence-chamber-2026-10-19.md),
[exact replay](research/searches/hat-negative-weight-congruence-chamber-2026-10-19.py),
[certificate](research/certificates/hat-negative-weight-congruence-chamber-2026-10-19.json),
and [fresh independent Sol hostile review](research/reviews/hat-negative-weight-congruence-chamber-hostile-sol-2026-10-19.md)
all passed. This does not prove all sites retain cells or exclude other
weights. Stop this chamber; the formal area-equality roots far away do
not authorize extrapolating its fixed edge cycles across unexamined
transitions.

### Last B orbit: one compact formal support and bounded carrier failure

For the sole remaining full-cover orbit representative B=`(0,1,2,0,3,1)`,
the reviewed atlas has 32 signed stars and 100 formal AA-dimer coronas.
A single capped SAT selection produced an eight-star necessary support
`[2,5,13,15,17,20,22,23]` and witnessed formal corona 59. Its four
independent unsigned equations are `a0+a1+b2=2pi`,
`a2+b1+b5=2pi`, `a3+b0+b4=2pi`, `a4+a5+b3=2pi`; with polygon totals
their affine angle space has dimension seven. This is **formal local
compatibility only**. The [scoped gate](research/searches/hexagon-thirtytwo-star-candidate-gate-sol-2026-10-19.md),
[producer](research/searches/hexagon-thirtytwo-star-candidate-gate-sol-2026-10-19.py),
and [certificate](research/certificates/hexagon-thirtytwo-star-candidate-gate-sol-2026-10-19.json)
retain the support and a capped 64-model denominator-12 angle test.
The producer's cyclotomic coefficient rank excludes rational common
side-length vectors for those 64 models only. An independent Sol hostile
audit found that the original report had incorrectly treated this as a
real-length exclusion; the [scope review](research/reviews/hexagon-thirtytwo-star-candidate-scope-sol-review-2026-10-19.md)
records the repair. It also records that B has the H2 necessary equal-side
pattern, so a concrete metric needs an H2 angle audit. Do not infer no
metric or plane tiling from this grid.

A separate complete positive-carrier search tried all 113,400 four-face
`2A+2B` equal-color complete native side pairings and handedness choices
modulo global reflection. Exactly eight pairings have eight trivalent
vertex links; none has the four required angle triples each twice.
[Bounded proof](research/lemmas/hexagon-five-four-last-b-four-face-negative-sol-2026-10-19.md),
[exact enumeration](research/searches/hexagon-five-four-last-b-four-face-carrier-sol-2026-10-19.py),
and [independent Sol hostile review](research/reviews/hexagon-five-four-last-b-four-face-negative-hostile-sol-2026-10-19.md)
passed. This excludes only that four-face carrier, not larger tori,
rank-one tilings, or arbitrary plane tilings. An analytic real-metric
construction for the formal support is active as a materially changed
gate; any metric would still need geometric corona, extension and
aperiodicity audits.

**Corner-index correction and current metric branch (18:45 UTC).** The first
analytic IFT producer used angles at the start of side `i`, while the native
atlas's corner `i` is between sides `i` and `i+1`. An independent Sol hostile
review [FAIL](research/reviews/hexagon-thirtytwo-star-analytic-metric-hostile-sol-2026-10-19.md)
showed all four required native star sums have nonzero first derivatives on
that branch; indeed all 32 native stars fail near its base metric, excluding
all 100 formal coronas on that branch alone. Preserve the
[index counterexample](research/counterexamples/hexagon-thirtytwo-corona-index-obstruction-sol-2026-10-19.md).
The producer's closure calculation remains a valid construction for its
different angle equations, but does not realize the retained support.

A corrected [end-corner IFT construction](research/lemmas/hexagon-thirtytwo-star-end-corner-analytic-metric-sol-2026-10-19.md)
uses the actual native angle convention. Its closure Jacobian has an exact
nonzero first-four-column determinant `-3/4`, and the four formal star sums
hold identically along a small analytic branch with five distinct length
parameters. A has five distinct numerical side lengths; B has only **four**
(`0` and `1` both repeat). Thus the inherited theorem excluding pairs where
*each* hexagon has at least five numerical lengths does **not** apply.
Independent [Sol hostile review](research/reviews/hexagon-thirtytwo-star-end-corner-analytic-metric-hostile-sol-2026-10-19.md)
passed the corrected metric existence and complete H1/H2/H3 audit; it
independently checked the native angle convention and closure determinant.
The corrected branch has a reviewed **positive local corona**: formal
corona59 develops into a ten-tile nonoverlapping patch for all sufficiently
small positive parameters. The exact base certificate has 19 complete shared
edges and 26 strictly separated tile pairs; star equations preserve every
edge identity by continuity. See the [local patch proof](research/lemmas/hexagon-thirtytwo-corona59-local-patch-sol-2026-10-19.md)
and [independent Sol review](research/reviews/hexagon-thirtytwo-corona59-local-patch-hostile-sol-2026-10-19.md).

The same corrected branch is **falsified for the target** by a reviewed
periodic-escape theorem, conditional on tileability. All 24 signed native
side states have unique full-edge neighbor placements within the eight-star
support. On the corrected analytic branch exactly those eight signed stars
have zero residual; the other 24 have nonzero first derivatives, so no other
star is angle-compatible for sufficiently small positive parameters. The
reviewed defect-free limit turns any unrestricted tiling into an ETE source;
intrinsic deterministic propagation gives that source two independent
translations. The [proof](research/lemmas/hexagon-thirtytwo-star-support-determinism-sol-2026-10-19.md),
[exact certificate](research/certificates/hexagon-thirtytwo-star-support-determinism-sol-2026-10-19.json),
and [independent Sol hostile review](research/reviews/hexagon-thirtytwo-star-support-determinism-hostile-sol-2026-10-19.md)
passed. This generalizes to any strict closed metric with no angle-compatible
upper-atlas stars outside this support. Local patch existence does not prove
plane tileability; periodic escape means even successful extension could not
yield the requested aperiodic pair. **Stop this metric locus under §5.**
Other supports and resonant metrics of the 32-star word remain unresolved;
they need a genuinely changed global mechanism, not a deeper corona search.

### Scheduled 18:52 Astra steering: two independent new gates

The [fresh progress assessment](research/searches/progress-assessment-2026-10-19-1852.md)
selected two first gates. (1) Classify the last B word's 16 unsigned angle
triples by exact affine closure, strict-angle feasibility, necessary corner
cover/seam/dimer-corona filters, pure-star omissions, and signed-neighbor
determinism; preserve branching strata without treating formal coronas as
plane tilings. (2) Retain only one chirality's sites in the genuine Hat source
and form ordinary Voronoi cells, first proving uniform site density in every
oriented source supertile, then using a justified exact neighbor cutoff to
seek three incongruent cells or a periodic omission. Both Sol implementation
gates are active; Astra is reserved for periodic 30-minute assessments.

The single-chirality Hat producer has completed its fixed-rule gate;
[report](research/searches/hat-single-chirality-voronoi-gate-2026-10-19.md),
[script](research/searches/hat-single-chirality-voronoi-gate-2026-10-19.py),
and [certificate](research/certificates/hat-single-chirality-voronoi-gate-2026-10-19.json)
are retained; the [independent Sol hostile review](research/reviews/hat-single-chirality-sol-hostile-2026-10-19.md)
passed after separate exact cell reconstruction. Level-one
H/T/P/F supertiles each contain both site handednesses; exact per-Hat
assignments give a retained-site covering radius 10 and cutoff 20. In a
genuine depth-three source patch, retaining only negative-frame sites
gives three hexagonal cells with distinct exact areas; retaining only
positive-frame sites gives one pentagon and two heptagons, the latter with
different exact areas. Both fixed rules appear to force at least three
congruence classes and are stopped under §5. No output decoder or
global two-class census is claimed.

The full last-word unsigned-angle producer has completed the Astra gate;
[report](research/searches/hexagon-thirtytwo-resonance-strata-sol-2026-10-19.md),
[script](research/searches/hexagon-thirtytwo-resonance-strata-sol-2026-10-19.py),
and [certificate](research/certificates/hexagon-thirtytwo-resonance-strata-sol-2026-10-19.json)
are retained; the [independent Sol hostile review](research/reviews/hexagon-thirtytwo-resonance-strata-hostile-sol-2026-10-19.md)
reconstructed all 65,536 subsets and passed after correcting a report-only
lift-count typo. The 32 signed
stars have 16 unsigned angle triples. All `2^16` subsets close to 628
rational affine angle spaces. The producer assigns 306 a pure-species
consecutive-triple monohedral escape, 300 further spaces no necessary full
corner cover after seam pruning, and 13 of 22 remaining spaces unique
signed-neighbor deterministic escape. Nine branching spaces remain, with
four inclusion-minimal masks `3162,3778,27672,27714`. They are formal
necessary angle supports only; no metric closure or plane tiling is claimed.
A four-face **positive** carrier comparison on exactly these residuals
passed [fresh independent Sol hostile review](research/reviews/hexagon-last-word-four-face-hostile-sol-2026-10-19.md).
The [proof](research/lemmas/hexagon-last-word-four-face-residual-periodic-escape-sol-2026-10-19.md)
and [exact certificate](research/certificates/hexagon-last-word-four-face-residual-gate-sol-2026-10-19.json)
reuse the same 113,400 two-A/two-B equal-color pairings as the earlier
negative isolated-support gate. Eight have trivalent corner partitions,
six are connected circular-link tori, and witnesses `9198` or `9264`
have vertex rows exactly implied by each of the nine residual source
spaces. The compact flat-torus universal cover gives a doubly periodic
tiling for **every closed strict metric** satisfying any of those rows.
Thus every one of the 628 last-word angle strata either has an explicit
periodic escape or cannot be the full-cover support of a mixed ETE source.
The last B-word orbit is closed conditional on the reviewed source
reduction. The earlier four-face negative result remains true only for
the isolated eight-star rows; it never excluded these changed angle rows.

### Rank-one unrestricted hexagon period reduction (reviewed)

A distinct [structural proof](research/lemmas/hexagon-rank-one-defect-escape-sol-2026-10-19.md)
argues that any unrestricted plane tiling by two fixed convex hexagons with
one period T yields an ETE trivalent T-periodic limit, then a doubly periodic
ETE tiling by the previously reviewed cylinder-collar theorem. The uniform
`O(R)` native subdivision/excess-valence bound, combined with T-periodic
replication of each geometric defect, bounds the number of defect orbits;
all defects lie in a finite-width transverse strip. Translate away from
that strip and compactly limit while preserving T. A [fresh Sol hostile
review](research/reviews/hexagon-rank-one-defect-escape-hostile-sol-2026-10-19.md)
passed the defect injection, orbit count, compact limit and period transfer.
This reduces the unrestricted no-period task
for any candidate hexagon pair to ruling out doubly periodic ETE tilings,
but supplies no finite quotient size bound or proof of plane tilability.

### Single-source-type Ammann mean-site Voronoi gate (reviewed)

For the genuine Ammann source at `J=1/2+(4/5)w`, retain arithmetic vertex-mean
sites of only H6, only P1, or only P2 and take ordinary Voronoi cells. The
[exact gate](research/searches/ammann-single-type-voronoi-gate-2026-10-19.md)
and [certificate](research/certificates/ammann-single-type-voronoi-gate-2026-10-19.json)
prove source occurrence in a level-nine red supertile and a uniform
level-ten covering radius. Exact finite cells give an H6 quadrilateral,
three incongruent P1 cells, and P2 cells with 5/6/7 sides. The
strengthened producer replay and [independent Sol hostile review](research/reviews/ammann-single-type-voronoi-hostile-sol-2026-10-19.md)
passed; the [independent verifier](research/reviews/ammann-single-type-voronoi-independent-sol-2026-10-19.py)
reconstructed all eight cells and 209 decorated source frames. Stop these
three fixed site rules under §5; other site rules and the original problem
remain open.

### New tangential 110/140 intrinsic-angle gate (reviewed exclusion)

A materially changed direct candidate uses tangential P5 angles
`(90,110,110,110,120)` and Q7 angles
`(100,100,140,140,140,140,140)`, with arbitrary positive relative scale.
The [analytic gate](research/searches/tangential-110-140-scale-gate-sol-2026-10-19.md)
and [exact arithmetic checker](research/searches/tangential-110-140-scale-gate-sol-2026-10-19.sage)
retain exact cyclotomic halfplanes and complete stars. The checker passed.
An internal unrestricted-contact count argument excludes all scales:
Q100 forces full d--d seams, internal Q140 corners force the unique
remaining relative scale re=2cot55°, and a P120/Q140 ray then has strictly
unequal sides whose first endpoint is obtuse, impossible at a T-junction.
The analytic counting injection passed [independent Sol hostile review](research/reviews/tangential-110-140-scale-hostile-sol-2026-10-19.md),
including an [independent exact checker](research/reviews/tangential-110-140-scale-independent-sol-2026-10-19.sage).
This is a proved exclusion of the exact tangential family, not a plane
tileability or aperiodicity claim. Stop this family under §5; reopening
requires changed angle words or unequal support distances.

### Regular-pentagon / 124–128-heptagon first gate (reviewed narrow result)

A direct all-obtuse P5/Q7 palette takes P regular (108° corners) and Q
angles `144,124,124,124,128,128,128` degrees in varying cyclic order.
Strict obtuseness makes every admitted tiling edge-to-edge and trivalent;
the only angle stars are `108+108+144` and `108+124+128`. Thus Q has four
P-facing unit edges alternating with three Q-facing edges. The
[exact cyclotomic metric gate](research/searches/regular-pentagon-heptagon-124-128-gate-sol-2026-10-19.md)
reports eight positive strictly convex Q orders of ten dihedral orders;
two fail closure/positivity. A separate finite four-face carrier search
finds periodic 2P+2Q torus witnesses for the four all-AB Q-facing-edge
orders. Four isolated AA/BB metrics have no carrier in that **particular**
four-face domain, including the required AA=BB length equality. This is
not a no-period theorem, and plane tilability is wholly unproved. The
[independent Sol hostile review](research/reviews/regular-pentagon-heptagon-124-128-hostile-sol-2026-10-19.md)
passed the metric gate and carrier search at exactly their finite scope,
including an [independent exact verifier](research/reviews/regular-pentagon-heptagon-124-128-independent-sol-2026-10-19.sage). Under
§5, no larger quotient or local patch growth is justified without a
changed extension or obstruction mechanism; ask the next Astra assessor
to evaluate these four exact metrics against the broader portfolio.

### Scheduled 19:22 Astra portfolio reset and two active gates

The [fresh strategic assessment](research/searches/progress-assessment-2026-10-19-1922.md)
keeps the four isolated regular-P/Q metrics blocked for generic extension:
their missing obligations are plane tileability and exclusion of all
periodic tilings, neither supplied by four-face failure. It recommends one
changed invariant gate on exact AA/BB and AB seam transitions, including
reflections, induced pentagon placements, and a genuine global strand
holonomy or forced ribbon. Larger quotients stay stopped absent a derived
carrier topology. Independently, it recommends one direct two-parent
P5/Q7 substitution incidence-design cycle with child matrix
`[[7,5],[2,3]]`, area factor `5+sqrt(14)`, parent inventories `7P+2Q`
and `5P+3Q`, and boundary defect budgets four and three. Topology and
simultaneous angle/length feasibility precede coordinates; a successful
dissection would still require omission and intrinsic-recognition audits.
Two Sol implementation gates are active. The next fresh Astra strategic
assessment is due 19:52 UTC if research remains active. The unrestricted
two-convex-polygon target is unresolved.

The first direct substitution incidence cycle has completed with a narrow
negative result, [independently Sol-reviewed PASS](research/reviews/two-parent-p5-q7-cap-design-hostile-review-2026-10-19.md). For the proposed
`[[7,5],[2,3]]` child matrix, the tested saturated cap mechanism uses
one connected boundary arc per outer child and defect allocations
`(B,J,D,H)=(4,0,0,0)` for P and `(3,0,0,0)` for Q. The
[report and replay](research/searches/two-parent-p5-q7-cap-design-2026-10-19.md)
show Q would need ten edges among five interior dual vertices, beyond the
planar maximum nine; P's saturated interior graph traps a vertex of
degree at most four, incompatible with native five-sided children. This
excludes those caps before angle or coordinate equations. It does **not**
exclude the matrix, other defect allocations, or the original problem.
Stop this cap design under §5; any restart needs a changed incidence
mechanism, not more children or coordinates on the rejected maps.

**Stronger completed inventory obstruction, reviewed VALID.** A changed
boundary-junction design exposed a general [finite-partition theorem](research/lemmas/heptagon-five-pentagons-three-heptagons-obstruction-2026-10-19.md): no convex heptagon can be partitioned into five convex pentagons and three convex heptagons, with arbitrary partial contacts and no congruence requirement. The [junction report and integer replay](research/searches/two-parent-junction-design-2026-10-19.md) derive the defect budget. A two-active-boundary-node convex-cap lemma forces at least three nodes for eight children; budget three then forces exactly three simple boundary nodes and no T junctions or excess degrees. In the resulting simple planar child-contact graph, the five interior children need at least ten mutual edges, but five planar vertices permit at most nine. The [independent Sol hostile review](research/reviews/q7-five-pentagon-three-heptagon-hostile-sol-2026-10-19.md) passed, including point contacts and seam-to-graph correspondence. Thus the entire proposed matrix `[[7,5],[2,3]]` is impossible as a whole-polygon similarity substitution. This remains a restricted finite-partition theorem, not an impossibility result for arbitrary two convex polygons. Stop this matrix; another matrix needs an independent incidence reason.


### 2026-10-19 — Priority 1 exact AA/BB strand gate (Sol)

Fixed immediate exact cyclotomic geometry completed for AABBAB, AABBBA, ABAABB, BAAABB. Each isolated Q has four mutually interior-disjoint forced P neighbors, with the required common PP side at Q144. Every metric has two AA-to-BB, two BB-to-AA and one mixed-to-mixed whole-edge isometry; both reflection parities survive on AA/BB. All five fixed seam neighborhoods, and all four incoming/outgoing AA/BB combinations including their forced P neighbors, pass exact coincidence and strict-interior checks. Source/certificate/report: `research/searches/aa-bb-strand-atlas-sol-2026-10-19.{sage,json,md}`. Exact matrices and endpoint P placements retained. The [independent Sol hostile review](research/reviews/aa-bb-strand-atlas-hostile-sol-2026-10-19.md) and [checker](research/reviews/aa-bb-strand-atlas-independent-sol-2026-10-19.sage) PASS all four metrics, all 20 seams, and all 16 two-seam parity combinations, including overlap and unintended-coincidence tests.

**Blocked (§5):** no monotone obstruction, forced complete transverse ribbon, or actual return restriction has been derived. Missing lemma: an unbounded restriction on sequences of the two allowed AA/BB seam parities that either rules out every plane extension or forces a repeatable ribbon with proved transverse completion. Finite orientation states and formal rigid-motion powers do not prove this. All four global plane-extension/periodicity questions remain unresolved. No 4Q or larger quotient/corona search was run or authorized. Stop this route absent a materially new global mechanism; preserve the atlas.

### Penrose all-vertex ordinary Voronoi gate (reviewed exclusion)

A changed convex-dual rule places sites at every intrinsic vertex of a genuine Penrose rhomb source. The [exact finite gate](research/searches/penrose-vertex-dual-gate-sol-2026-10-19.md) produces interior cells with 5, 6, and 7 sides; certified boundary clearance makes their neighborhoods complete in the infinite source. The [independent Sol hostile review](research/reviews/penrose-vertex-dual-hostile-sol-2026-10-19.md) and [independent checker](research/reviews/verify_penrose_vertex_dual_sol_independent.py) passed all three witnesses, with the stated Robinson/Penrose source-identification dependency. The three side counts imply at least three congruence classes, so this fixed site rule fails the two-class gate. Stop the rule under §5; no periodic-omission or shape-forcing claim follows.

### Pinwheel cross-boundary midpoint dual (reviewed finite exclusion)

For the explicit 125-triangle depth-three pinwheel patch, connect each planarized source vertex through incident edge midpoints and a common triangle center `O+p(L-O)+q(S-O)` with `p,q>0,p+q<1`. The [exact report and replays](research/searches/pinwheel-barycentric-crossboundary-2026-10-19.md) identify four raw cell turns proportional to `F,G,-F,-G`, with `F-G=2p`. All 81 interior cells cannot be convex: convexity forces `p=0`. The [independent Sol hostile review](research/reviews/pinwheel-barycentric-center-family-hostile-sol-2026-10-19.md) independently rebuilt source incidence and certified this finite-patch theorem. Centroid centers produce 31 nonconvex cells; `p=q=1/5` repairs the initial local defect but has 41 nonconvex cells. This closes the common affine-center/midpoint rule **on this patch**. An infinite source containing the patch is not established in these artifacts; other source tilings, seam points, and environment-dependent centers remain outside. Stop the fixed rule under §5.

### Taylor–Socolar shape encoding (blocked before an exact output)

An independent Sol construction sprint examined the [primary marked-hexagon source](https://arxiv.org/abs/1003.4279). Its second matching rule links flags on noncontacting hexagons. No exact cross-parent boundary reassignment to two convex unmarked congruence classes emerged. A fixed dissection within periodic regular hexagon parents has a periodic escape; convexifying the published disconnected shape at unchanged placements overlaps by area; bare half-hexagon supports lose the matching rule and tile periodically. These are narrow observations, not an impossibility theorem. Missing mechanism: an explicit two-class convex boundary exchange encoding both the stripe and noncontacting flag relations, with intrinsic decoding under reflections and partial contacts. Stop this source under §5 until such an exchange is specified.

### Five-interior native cap gate (reviewed restricted obstruction)

The [standalone analytic lemma](research/lemmas/five-interior-native-cap-boundary-obstruction-2026-10-19.md) proves that a simple triangulated disk with five interior vertices all of degree at least five needs at least six boundary vertices. The proof combines an interior-degree lower bound `e_II>=13-b` with the outerplanar upper bound `e_II<=7`: all five inner vertices need boundary neighbors, so all lie on the outer face of the induced inner graph. The [independent Sol hostile review](research/reviews/q7-five-boundary-incidence-hostile-sol-2026-10-19.md) passed, including disconnected and cut graphs; a supplementary [exact finite gate](research/searches/q7-five-boundary-incidence-gate-2026-10-19.md) exhausted all 1,024 labeled five-vertex graphs. This excludes the proposed Q7 parent `7P+3Q` **only** with five distinct single-arc boundary children, five interior children, native trivalent seams, and no flat incidences. It does not exclude the proposed new matrix `[[9,7],[2,3]]` under other incidence allocations. Stop this fixed cap domain under §5; future design needs six boundary children or a materially changed seam mechanism.

### Regular pentagon / 144–126 octagon first gate (reviewed local candidates)

The [exact gate](research/searches/regular-pentagon-octagon-144-126-first-gate-2026-10-19.md) starts from a unit regular pentagon and a convex octagon with four 144° and four 126° corners. Unrestricted contacts force edge-to-edge trivalent vertices of types PPQ and PQQ. All 70 labeled octagon angle words reduce to three BB-edge matchable dihedral words. `AABBAABB` has a positive one-parameter metric family; `AAABBABB` and `AAAABBBB` each have a unique metric with both QQ edges of length `2 cos 18°`. For the two isolated metrics, six forced P neighbors fit around Q and all 16 immediate QQ joins pass exact overlap tests. The [independent Sol hostile review](research/reviews/regular-pentagon-octagon-144-126-hostile-sol-2026-10-19.md) passed this finite local claim. The continuum lacks a parameter-wide neighborhood audit. No plane extension or aperiodicity is proved; both reflection parities remain at the immediate gate. Stop this exact branch under §5 until a derived global strand invariant or complete carrier is available; do not infer a counterexample from local joins.

**Reviewed global exclusion within this palette:** The [AA-side density obstruction](research/lemmas/regular-pentagon-octagon-aa-side-density-obstruction-2026-10-19.md) and [independent Sol hostile review](research/reviews/regular-pentagon-octagon-aa-capacity-hostile-sol-2026-10-19.md) show that each P can face at most one AA side of Q. The `AAAABBBB` metric has three public AA sides per Q; square-window star counts require `p=2q+O(R)`, while AA capacity requires `3q<=p+O(R)`, contradicting area growth. Thus this exact candidate is untileable despite passing all local Q joins. `AAABBABB` and `AABBAABB` have two AA sides each and survive this test. A fresh possible mechanism is local saturation of every P in these two words: no public BB side exists, so each P must have two nonconsecutive PP sides and one AA plus two AB Q-facing sides. Test one exact saturated P neighborhood for the isolated `AAABBABB` only, then stop absent a derived global carrier or obstruction. The continuum parameter-wide geometry remains unaudited.

The prescribed [exact saturated P-star gate](research/searches/regular-pentagon-octagon-saturated-p-star-sol-2026-10-19.md) and [independent Sol checker](research/reviews/regular-pentagon-octagon-saturated-p-star-hostile-sol-2026-10-19.md) found all 64 of 64 AA/AB/BA reflection-aware one-P placements locally legal, with ten complete edge contacts in each. Thus the new local saturation law does not force a unique neighbor choice or obstruct `AAABBABB` at one P. **Block generic continuation under §5:** no explicit global invariant, complete carrier, plane extension, or periodicity proof has followed. Do not grow neighborhoods or tori on this evidence. The exact remaining obligations are global extension and either a periodic escape or universal absence of translations for each surviving metric.

### Seven-boundary Q7/P5 substitution incidence (reviewed abstract source gate)

The [bounded topology gate](research/searches/six-boundary-substitution-2026-10-19.md) first excludes Q7 parent `7P+3Q` with six distinct single-arc boundary children: its exact junction budget is five. One topology-motivated pivot to Q parent `9P+3Q` with seven boundary children and P parent `11P+2Q` with eight boundary children produced complete abstract oriented dual disks and native corner/seam words. The common positive area eigenvalue is `7+sqrt(34)`. The [independent Sol hostile review](research/reviews/seven-boundary-substitution-incidence-hostile-sol-2026-10-19.md) passed the combinatorial incidence and arithmetic, explicitly without metric geometry. The next [complete exact angle gate](research/searches/seven-boundary-substitution-angle-gate-sol-2026-10-19.md), independently reconstructed and [hostile-reviewed VALID](research/reviews/seven-boundary-substitution-angle-gate-hostile-sol-2026-10-19.md), is **UNSAT** over all child phases/reflections and all strictly convex common P/Q angle words. The proposed P parent alone is UNSAT in a production diagnostic; Q-alone timed out and is inconclusive. Therefore the fixed abstract incidence pair is impossible as a convex geometric substitution. Stop this exact topology under §5; other incidence maps or inventories remain untested, and neither unrestricted impossibility nor aperiodicity follows. Do not launch a coordinate search for these words.

### Pinwheel intrinsic length-typed seam gate (reviewed finite obstruction)

The [changed-mechanism gate](research/searches/pinwheel-lengthtyped-split-sol-2026-10-19.md) assigns three independent fractions to the three exact planarized source-segment lengths and two center barycentric pairs by handedness. Convexity of both dual cells adjacent to a shared seam point forces that point onto the line between the two triangle centers. Two actual interior seams of the same intrinsic length type yield exact required equations `A=0` and `B=0` with `A+B=-2p_m`; the interior-center condition `p_m>0` is impossible. The [independent Sol hostile review](research/reviews/pinwheel-lengthtyped-split-hostile-sol-2026-10-19.md) reconstructed all 146 seams and passed the finite-patch proof. This excludes the declared split/center family on the 125-triangle patch, with no infinite-source occurrence assumed. Finer environmental seam types and other center rules remain outside. Stop this fixed family under §5 rather than vary parameters or enlarge the patch.

### Regular P5 / 144–126 Q7 palette (reviewed local candidate)

The [exact first gate](research/searches/regular-pentagon-heptagon-144-126-first-gate-sol-2026-10-19.md) uses a regular unit pentagon and a heptagon with one 144° corner and six 126° corners. Unrestricted contacts force edge-to-edge PPQ/PQQ stars. Its unique cyclic angle word `ABBBBBB` forces three QQ edges and four unit PQ edges. The complete strict-convex metric family has QQ lengths `(t+h,t+kh,t+h)`, `t=2cos18°`, `k=(sqrt5−1)/2`, `h>−t`; `h=0` uniquely makes all three QQ lengths equal. For this equal-length metric, the four forced P neighbors fit, all 18 individual QQ joins and all 216 simultaneous immediate QQ triples pass exact collision checks. The [independent Sol hostile review](research/reviews/regular-pentagon-heptagon-144-126-hostile-sol-2026-10-19.md) passed with a separate exact polyhedron checker. The first gate alone was finite and did not establish extension or periodicity; the next paragraph records a later global result for `h=0`. Both monohedral omissions fail by angle arithmetic. The Q adjacency graph is three-regular in any tiling; that alone is no global invariant. Stop generic continuation for `h≠0` under §5 until a derived global carrier, monotone invariant, or forcing mechanism appears. A bounded larger patch search would not fill the gap.

**Reviewed periodic escape for `h=0`:** The parity-derived minimal 2P+2Q torus gate found an [exact four-face periodic plane tiling](research/searches/regular-pentagon-heptagon-minimal-torus-sol-2026-10-19.md), independently [whole-witness-reviewed VALID](research/reviews/regular-pentagon-heptagon-minimal-torus-hostile-sol-2026-10-19.md). With `w=exp(2pi i/20)` and the exact first-gate P,Q shapes, representatives are `P, 1−P, 1−w^6 Q, w^6 Q`; periods are `2w^4+w^2+2` and `3w^6−w^4+w^2−3`. The checker verifies every edge gluing, all 26 potentially overlapping lattice translates, strict convexity, and covolume equal to tile-area sum; the four representatives therefore tile the plane periodically. The full 1,440 normalized minimal pairings yielded two Q-relabel-equivalent maps. This **kills the equal-length member** for the main objective while proving its plane existence. Other `h≠0` members are not decided; no larger torus search is licensed by this witness.

The same [AA-side capacity lemma](research/lemmas/regular-pentagon-octagon-aa-side-density-obstruction-2026-10-19.md), with its corollary checked in the Q7 hostile review, excludes the 144/126 nonagon angle palette `(7A,2B)` and decagon palette `(10A,0B)` alongside the octagon word `AAAABBBB`. Those are restricted angle-palette exclusions, not a classification of arbitrary convex pairs.

### Penrose rhomb-center two-weight power diagram (reviewed interval exclusion)

The changed intrinsic rule assigns weight `delta` to thick-rhomb centers and zero to thin-rhomb centers in a genuine nested Robinson/Penrose plane source. The [exact parameter gate](research/searches/penrose-weighted-center-first-gate-sol-2026-10-19.md) and [independent Sol hostile review/checker](research/reviews/penrose-weighted-center-first-gate-hostile-sol-2026-10-19.md) certify a complete strictly convex quadrilateral power cell for every `-1/4 <= delta < 1/4+phi/3`, `phi=(1+sqrt5)/2`. All 430 finite-site constraints and a uniform infinite-tail bound are checked exactly. That interval fails the target because this quadrilateral class tiles periodically on its own. Parameters outside the interval remain unclassified, and no two-class output or shape-only forcing mechanism was found. Stop this fixed witness gate under §5; reopening needs a new exact complete-cell witness on a complementary interval or an explicit two-class survivor, not another arbitrary patch radius.

**Reviewed complementary half-lines:** A second [exact gate](research/searches/penrose-weighted-center-tail-gate-sol-2026-10-19.md) and [independent Sol checker](research/reviews/penrose-weighted-center-tail-gate-hostile-sol-2026-10-19.md) found a thick-center quadrilateral for all `delta >= 1/4+phi/3` and a thin-center quadrilateral for all `delta <= -21/44-9phi/22`. Their same-type support geometry and favorable weight signs give uniform infinite-tail completeness on those unbounded ranges. Thus the **only unclassified parameter interval for this fixed two-weight rule is** `(-21/44-9phi/22, -1/4)`. The source-pairing dependency remains as in the first gate. This is a precise open gap, not a positive two-class interval. Stop the reviewed witnesses; a gap-specific complete-cell proof or exact two-class census would be a new mechanism, while arbitrary patch enlargement is not.

**One reviewed gap witness:** At fixed `delta=-3/4`, a new [exact thick-center witness](research/searches/penrose-weighted-center-gap-witness-sol-2026-10-19.md), independently [Sol-reviewed PASS](research/reviews/penrose-weighted-center-gap-witness-hostile-sol-2026-10-19.md), gives a complete strict quadrilateral throughout the maximal support interval `L<delta<=U`, where `L=-1/4-phi/2` and `U=-1/44-2phi/11`. Exact finite-site inequalities and uniform infinite-tail clearance hold throughout. It overlaps neither prior interval. The **remaining parameter gaps** for the fixed rule are `(A,L]` and `(U,-1/4)`, with `A=-21/44-9phi/22`. Neither gap has a two-class census or positive source-to-shape forcing mechanism. Stop after this one sample under §5; do not iterate rational weights without a new covering invariant or specific constructive survivor.

### Complete periodic escape for the 144–126 Q7 metric family

The [whole-family theorem](research/lemmas/regular-pentagon-heptagon-full-family-periodic-2026-10-19.md) upgrades the earlier `h=0` witness to **every real `h>-2cos18°`**. The two fixed 2P+2Q maps retain all twelve reversed edge pairings identically in the parameter. Their vertex cycles stay flat, the determinant is a positive quadratic in `x=h+2cos18°`, and the exact area identity makes the compact local-isometry map onto the flat lattice torus degree one. This proves full plane coverage and nonoverlap, not merely an arbitrarily large patch or a bounded no-counterexample search. The [symbolic Sage certificate](research/searches/regular-pentagon-heptagon-periodic-transfer-sol-2026-10-19.sage) and [independent Sol hostile checker](research/reviews/regular-pentagon-heptagon-periodic-transfer-hostile-sol-2026-10-19.sage) passed for the entire unbounded interval. This exact family is **falsified for aperiodicity** and closed under §5. It says nothing about arbitrary convex pairs, unrelated Q7 metrics, or all tilings admitted by this family.

### Parent-corner branching substitution cycle (fixed map reviewed)

The 20:22 [Astra assessment](research/searches/progress-assessment-2026-10-19-2022.md) protected one changed constructive gate: retain P-parent `11P+2Q` and Q-parent `9P+3Q` with one seam-bearing parent corner per parent (`J=1,D=H=0`), not the rejected `J=0` topology. The [one-cycle report](research/searches/corner-branching-substitution-sol-2026-10-19.md) gives complete oriented abstract dual disks and primal seam maps at budgets P `(B,I)=(6,17)` and Q `(5,16)`. All six interior children of each are P. The fixed P-parent map's necessary unrestricted strict real-angle system over all phases and reflections is **UNSAT** in Z3; the combined run was interrupted and is UNKNOWN. The [independent Sol hostile review](research/reviews/corner-branching-hostile-sol-2026-10-19.md) reconstructed both abstract disks and primal seam maps and reproduced P-only UNSAT with two different exact encodings. This kills only these exact incidence maps; it does not rule out other `J=1` maps or supply a plane construction. No metric solve is justified for the rejected map. Stop this fixed design cycle under §5.

One genuinely changed incidence attempt placed at least one Q child in the **interior** of each parent, thereby increasing the core valence from five to seven. The [reviewed ten-edge graph theorem](research/lemmas/six-interior-native-core-ten-edge-bound-2026-10-19.md) proves that six interior native-degree-at-least-five children can induce at most ten edges in a simple triangulated disk. The Q-parent budget with an interior Q requires `e_II=9+2q+c>=11`, where `q>=1` counts interior Q children and `c>=0` boundary chords. The [independent Sol hostile review](research/reviews/interior-q-core-hostile-sol-2026-10-19.md) passed the proof, including disconnected and cut cores. Hence **no interior Q is possible** in this fixed Q-parent disk class; this changed route stops before angle equations. Different boundary-child counts or defect budgets remain outside, and the unrestricted objective remains open.

A separate, materially changed **deep-P wheel** core uses one central interior P and five P on its ring, with a boundary ear in Q and two nested ears in P. The [one-cycle report](research/searches/deep-p-wheel-sol-2026-10-19.md) gives complete oriented maps at the same J=1 budgets. The fixed P-parent necessary strict angle equations are UNSAT over all phases/reflections; an [independent Sol hostile review](research/reviews/deep-p-wheel-hostile-sol-2026-10-19.md) reconstructed the maps and reproduced UNSAT with a different exact encoding. This kills **only this nested-ear map**, not every wheel design. Z3 remains the UNSAT trust boundary; no independently checkable formal proof trace exists. No metric realization is claimed or pursued on the failed map. Stop this map under §5.

The [exact smallest-torus gate](research/searches/regular-pentagon-octagon-minimal-carrier-sol-2026-10-19.md) is complete for the two surviving 144/126 octagon words. Reviewed density/saturation gives the smallest possible full-edge translational inventory 2P+1Q. For the `AABBAABB` continuum, four normalized maps survive exact enumeration; the first has all-h (`h>0`) symbolic edge glue, six flat stars, positive lattice area equal to face area, and a degree-one torus coverage proof. This is now an [extracted whole-family periodicity theorem](research/lemmas/regular-pentagon-octagon-aabbaabb-periodic-2026-10-19.md), independently [Sol hostile-reviewed PASS](research/reviews/regular-pentagon-octagon-minimal-carrier-hostile-sol-2026-10-19.md). It **kills this whole octagon continuum** for aperiodicity. For the isolated `AAABBABB`, no three-face map survives; more simply, its two QQ sides are not antiparallel and hence cannot self-pair in a one-Q translational quotient. This absence is only at the specified smallest quotient, not plane untileability or aperiodicity. Stop this fixed gate; do not enlarge the quotient absent a new global mechanism.

For `AAABBABB`, the nonantiparallel QQ sides supplied one **new specific dimer mechanism** at the next smallest `q=2,p=4` translation quotient: the QQ sides must connect the two Q faces. The [one-gate report](research/searches/regular-pentagon-octagon-qdimer-carrier-sol-2026-10-19.md) found **two exact six-face periodic carriers**, with one direct half-turn Q-dimer and one reflected-index equivalent encoding. This corrects the earlier tentative statement that only same-label QQ pairing is compatible; a reflected Q allows one cross-label pairing and must be included. The exact cyclotomic certificate gives all 18 edge shifts, 12 flat vertex links, positive lattice determinant equal to face area, and a degree-one torus proof of full plane coverage. The [independent Sol hostile review](research/reviews/regular-pentagon-octagon-qdimer-hostile-sol-2026-10-19.md) rebuilt all six placements and all eighteen edge mates and passed the whole witness; it also excluded all 36 possible nonidentity ordered translate intersections. The result is extracted as an [exact periodicity theorem](research/lemmas/regular-pentagon-octagon-aaabbabb-periodic-2026-10-19.md). Thus the **last isolated Q8 metric is killed for aperiodicity**. No `q>2` search is licensed or needed.

The [full restricted palette theorem](research/lemmas/regular-pentagon-126-144-partner-periodicity-synthesis-sol-2026-10-19.md), independently [whole-proof hostile-reviewed PASS](research/reviews/regular-pentagon-126-144-whole-synthesis-hostile-sol-2026-10-19.md), proves: for a unit regular pentagon P and **any** strictly convex Q whose angles all lie in `{126°,144°}`, tileability under unrestricted contacts/reflections implies an exact rank-two periodic tiling. Angle sum forces precisely n=7,8,9,10; the BB matching reduces Q8 to three words; AA-side density excludes AAAABBBB, Q9 and Q10; and the reviewed carriers settle Q7 plus both remaining Q8 words. This is a substantive **restricted impossibility theorem**, not an impossibility proof for arbitrary convex polygon pairs. No novelty claim has been audited for this restricted theorem. Stop the entire fixed palette under §5 and pursue a different angle/geometry mechanism under §19.

### Scheduled 20:52 Astra reset and active changed mechanisms

The [fresh strategic assessment](research/searches/progress-assessment-2026-10-19-2052.md) records the completed 126/144 palette as closed and selected exactly two new mechanisms, each assigned to an independent Sol. The **protected constructive gate** retains the P-parent `11P+2Q` / Q-parent `9P+3Q` matrix but replaces one native trivalent junction by one genuine interior T-junction per parent (`H=1,J=D=0`). Correct budgets are P `B=7,I=17,E=29` and Q `B=6,I=16,E=27`, with six interior P children in each; a preliminary five-interior count was corrected before implementation. The T host is a boundary child with one internal native side split additively. First gate: complete oriented primal maps plus a shared exact strict native-angle witness, then one exact metric feasibility test only if angles survive. This changes angle and length equations; it does **not** bypass the six-interior core bound or prove recognizability. Stop after one design cycle without a witness.

The **parameter-wide complementary-angle gate** uses Q angles `{144°,alpha,252°−alpha}` for all `108°<alpha<126°`, excluding completed endpoint126. It will classify all exact vertex-star resonances, especially `alpha=120°` where QQQ120 becomes possible; derive square-window signed B/C conservation and AA capacity across cyclic words, including reflections and zero-frequency cases. Generic alpha should force equal B/C counts and n=7..10; at120 the QQQ branch changes the ledger. A necessary condition alone is not a construction or complete obstruction. No numeric alpha grid, larger torus or local patch continuation is authorized. Next fresh Astra assessment is due 21:22 UTC if research remains active. The original target remains unresolved.

### Completed complementary-angle necessary gate (reviewed)

The [parameter-wide exact gate](research/searches/complementary-angle-flow-sol-2026-10-19.md), [independent Sol hostile review](research/reviews/complementary-angle-flow-hostile-sol-2026-10-19.md), and [extracted necessary theorem](research/lemmas/complementary-angle-flow-necessary-theorem-2026-10-19.md) cover every real `108°<alpha<126°`, with no metric sampling. Off resonance the only stars are PPA and PBC. Square-window counts and a zero-frequency exclusion force equal B/C counts on Q; native QQ-side matching, reflection-aware endpoint rules and AA capacity reduce all possible Q words to ten seven-sided and seven eight-sided representatives, listed in the theorem. At `alpha=120°`, BBB becomes an extra Q-only star. The branch budget `(b-c)q_R=3z_R+O(R)` reduces the exceptional `(2,4,1)` inventory to only `AABBBBC`; `BBBBBB` is retained as a Q-only equiangular hexagon case. All other inventory/word combinations are excluded. The review independently reproduced the entire finite table and checked the unbounded window argument. One minor wording precision was corrected in the report.

**Blocked (§5):** these are necessary conditions, not plane existence, periodicity, or aperiodicity. The exact missing theorem is a complete global return/periodic-carrier construction or contradiction for every metric realization of the surviving words that tiles. No global QQ-strand return invariant or BBB branching control was found. The gate is stopped; no alpha grid, larger torus or bounded patch growth follows. The original target remains unresolved.

### Completed one-T-junction construction cycle (reviewed, angle UNKNOWN)

The [fixed construction report and exact gate](research/searches/one-t-junction-substitution-sol-2026-10-19.md) converts the two retained J=1 contact disks to genuine one-T primal maps: 8 P-parent and 6 Q-parent variants, all with six interior P children, unsplit parent corners, one flat host incidence and complete oriented seam maps. The [independent Sol hostile review](research/reviews/one-t-junction-primal-hostile-sol-2026-10-19.md) rebuilt all 14 topological disks, their vertex links and exterior orders; it found no incidence defect and checked the all-phase/all-reflection necessary angle formula. The joint 48-pair Z3 gate returned **UNKNOWN after its fixed 180-second cap**, with no witness and no UNSAT certificate. This is a computational limit, not an obstruction. Exact maps and source/formula hashes are retained in the adjacent JSON. The reviewer reproduced the pre-check formula construction but found that Z3 changes `solver.sexpr()` serialization after `check`; the saved post-check hash cannot be reproduced by hashing the pre-check formula alone. The angle gate has no metric embedding or recognition content.

**Stopped for this design cycle (§5 and the 20:52 assessment):** deciding the preserved finite disjunctive strict rational-angle system is the immediate missing task. A metric gate would only be justified after an angle witness and would then need positive T subsegments, equal native sides and parent similarity; aperiodicity would further need intrinsic recognition and exclusion of periodic omission/escape tilings. No extra ears, T counts, map family or timeout extension was attempted. Another assessment is due 21:22 UTC if the research run remains active.

### Resonant `AABBBBC`: purification and common period (reviewed)

A **new global return mechanism** closes the exceptional 120° `AABBBBC` word for aperiodicity. The [extracted theorem](research/lemmas/resonance-aabbbbc-conditional-periodicity-2026-10-19.md), [full analytic proof](research/searches/resonance-purification-sol-2026-10-19.md), and [independent Sol hostile review](research/reviews/resonance-purification-hostile-sol-2026-10-19.md) prove that **for every strictly convex metric Q with that angle word, if {regular P5,Q} tiles the plane, it admits a tiling with a nonzero translation**. This is not a rank-two claim and does not assert that the original tiling is periodic. Global BBB and AA-capacity counts give two nonnegative local deficit sums O(R). Translated compactness yields another tiling with zero deficits everywhere. Its PP contacts form noncrossing infinite regular-pentagon zigzags, each with a two-step translation of length `4r cos18°`, `r=1/(2tan36°)`. The Q attachments repeat by the reflection-independent PBC B/C recurrence. Noncrossing proper carrier paths force parallel axes, so the entire purified tiling shares that nonzero translation. The review independently checked compactness, endpoint logic, recurrence and common-axis argument. This branch is **killed for the original aperiodic-pair objective**, irrespective of whether a particular metric tiles. No further local continuation or torus search is needed for that exclusion.

A separate Sol derived a specifically motivated **2P+2Q exact rank-two periodic witness** for one metric of this word. The [finite colored census and geometric certificate](research/searches/resonance-minimal-carrier-sol-2026-10-19.md) and [independent hostile review/checker](research/reviews/resonance-minimal-carrier-hostile-sol-2026-10-19.md) passed, including exact seam endpoints, eight vertex stars, positive signed lattice-area equality, and degree-one torus coverage. The representative Q side lengths are `(1,1,1,H sin36°/sin60°,H sin24°/sin60°,1,1)` for `H=1+2cos36°`; the two middle nonunit lengths are positive. The colored saturated q=2 census has exactly two same-chirality direction-valid maps up to Q relabel and no opposite-chirality map; this finite scope is not an enumeration of all tilings. The stronger all-metric conditional theorem does not depend on this explicit carrier. The producer's area assertion was tightened to the positive-sign identity after hostile review and its exact script replay passed.

The final 120° Q-only `BBBBBB` branch is also closed, conditional on a named primary theorem. The [equiangular hexagon note](research/searches/resonance-qonly-hexagon-sol-2026-10-19.md) and [Sol hostile review](research/reviews/resonance-qonly-hexagon-hostile-sol-2026-10-19.md) use Zhu–Wang–Yan's [2026 revised classification](https://arxiv.org/html/2508.01404v2#S1): any convex equiangular 120° hexagon that tiles by congruent copies satisfies Reinhardt H1, H2, or H3. The exact closure equations force opposite side lengths equal in H1/H2 and all sides equal in H3; a centrally symmetric convex hexagon has a lattice tiling. Mixed P/Q tiling is excluded by the star list, so any tiling of this pair is Q-only and admits a periodic witness. The primary classification is the external theorem trust boundary. This does **not** claim that every equiangular hexagon tiles.

Both exceptional alpha=120 inventories are now killed for aperiodicity. The AA-saturation purification mechanism below closes the seven balanced octagon words. The balanced heptagon words remain open; §5 blocks local seam atlases without a new global invariant.

### Balanced complementary-angle octagons: all seven settled (whole-proof reviewed)

The [complete restricted theorem](research/lemmas/balanced-octagon-complementary-angle-periodicity-2026-10-19.md) and [fresh whole-proof Sol hostile review](research/reviews/balanced-octagon-whole-hostile-sol-2026-10-19.md) prove: for every real `108°<alpha<126°`, any strictly convex Q with four A=144°, two B=alpha and two C=252°−alpha corners has a periodic escape whenever `{regular P5,Q}` tiles the plane under unrestricted isometries and contacts. The exact word gate leaves seven cyclic words. `AABBAACC` is untileable; all six others conditionally admit a tiling with a nonzero translation. This includes the 120° resonance, where BBB is impossible pointwise for the surviving two-corner non-A runs. The result holds for arbitrary positive metric realizations, not merely one sampled Q. It does not prove periodicity of every original tiling.

The new mechanism is global AA-capacity saturation followed by translated compactness: every P faces one of Q's AA sides in a purified tiling. The PP graph then forms regular-pentagon zigzag backbones. Disjoint AA sides give two-step return; adjacent AA sides mark a perfect matching of PP edges and force a four-step `++--` turn return. Exact Q metric symmetries settle four words. For the two asymmetric adjacent-AA words `AAABBACC` and `AAABCABC`, the [separate endpoint-return proof](research/searches/adjacent-aa-chirality-sol-2026-10-19.md) and [independent Sol hostile review](research/reviews/adjacent-aa-chirality-hostile-sol-2026-10-19.md) show that the **same guest Q** occupies the two PBC corners of a marked dimer; complementary B/C labels force the owner's reflected placement to repeat after two dimers. Noncrossing proper backbones share a common nonzero period. The [broader analytic report](research/searches/balanced-octagon-aa-purification-sol-2026-10-19.md) and its [hostile review](research/reviews/balanced-octagon-aa-purification-hostile-sol-2026-10-19.md) cover the other five branches. The whole-proof review independently checked the seven-word reduction and all synthesis assumptions.

This closes the entire balanced octagon inventory, including all positive real metrics and both reflection parities. Stop its analytic branch under §5; do not continue local octagon seams or larger tori. A separately derived [exact 4P+2Q carrier](research/searches/adjacent-aa-qdimer-carrier-sol-2026-10-19.md), independently [Sol hostile-reviewed VALID](research/reviews/adjacent-aa-qdimer-hostile-sol-2026-10-19.md), gives a rank-two periodic tiling for one explicit positive metric family of `AAABCABC` for **every** real `108°<alpha<126°`. The fixed contact map has 4P+2Q, 18 seams and 12 trivalent vertex stars; an exact cyclotomic member at alpha117 verifies every mate and degree-one coverage, while the all-alpha positive-length gluing yields a nonsingular flat torus. The same finite saturated orientable q=2 search excludes `AAABBACC` **only at that quotient size**. This explicit carrier is narrower than the all-metric conditional theorem and not used to prove it. A later reviewed all-BC Q7 theorem below leaves six balanced seven-sided Q angle words as possible aperiodic-pair candidates in this continuous palette; no existence/forcing proof is known for those six.

### All-BC balanced heptagons: four words closed by universal flat-torus carrier (reviewed)

For a balanced Q7 word, the unique non-A run has six corners and its QQ matching comprises three sides; all four other Q sides face unit P sides in a defect-free tiling. Endpoint B/C conservation makes the QQ triple either three BC sides or one BB, one CC, one BC. With `p=q`, a one-Q translation quotient is impossible by odd QQ-edge parity. The [extracted all-BC theorem](research/lemmas/heptagon-all-bc-complementary-angle-periodicity-2026-10-19.md), [exact four-face construction and verifier](research/searches/heptagon-all-bc-qdimer-sol-2026-10-19.md), and [independent Sol hostile review](research/reviews/heptagon-all-bc-hostile-sol-2026-10-19.md) now settle the four all-BC words `ABCBCBC`, `ABCBCCB`, `ABCCBBC`, `ACBBCBC`: for **every real** `108°<alpha<126°` and every strictly convex metric Q of one of those words, tileability by `{unit regular P5,Q}` implies a **rank-two periodic tiling** of the same pair. At `alpha=120°`, BBB vertices may occur in the original tiling, so the reviewed `O(R)` defect budget and translated compactness first produce a defect-free tiling, from which Q sides `0,2,4,6` are intrinsically unit. The universal carrier is proved only with these four unit sides; its other three sides may be arbitrary positive closing lengths. It glues two P and two half-turned Q into a connected nonsingular flat torus, whose universal cover is a degree-one plane tiling. The verifier symbolically checks all eight ordered-pair choices, all eight vertex stars and all seam headings without sampling alpha. The hostile review passed the stated unit-side scope and flagged the invalid stronger assertion for arbitrary positive Q metrics. These four words are killed for the original objective; no larger torus or local continuation follows under §5.

### Mixed-QQ heptagons: two more words excluded for all real angles (reviewed)

The [extracted exact obstruction](research/lemmas/heptagon-mixed-qq-two-word-obstruction-2026-10-19.md), [producer proof and symbolic Sage verifier](research/searches/heptagon-mixed-qq-mechanism-sol-2026-10-19.md), and [independent Sol hostile review](research/reviews/heptagon-mixed-metric-hostile-sol-2026-10-19.md) prove that `ABBBCCC` and `ABBCBCC` cannot tile with unit regular P5 for **any** real `108°<alpha<126°`, including `alpha=120°`. In a defect-free tiling their Q public sides `0,2,4,6` would be unit and the unique BB and CC QQ sides must have equal length under any reflection choice. At resonance, the reviewed balanced `O(R)` BBB budget and translated compactness supply a defect-free tiling of the same fixed shapes before applying those intrinsic metric constraints. Writing `d=126°−alpha`, the cross-product of the BB/CC common direction with the four unit public-side vectors is `2(cos18°+cos54°)sin d>0`; the BC vector is parallel for `ABBCBCC`, contradicting closure, while `ABBBCCC` would require its BC side length `−(cos18°+cos54°)/cos d<0`. The exact verifier uses formal Laurent identities, not an alpha grid. This rules out tilings, not the existence of convex metrics with those bare angle words.

The **four remaining balanced Q7 words** `ABBCCBC`, `ABBCCCB`, `ABCBBCC`, `ACBBBCC` are the only surviving possible aperiodic-pair candidates **within this complementary-angle palette**. Their plane existence and global forcing are unknown. A BB-to-CC seam graph has indegree and outdegree one and the BC seams give a matching, but allowed reflections leave holonomy unconstrained; the old 124/128 atlas already exhibited both local parities. A later reviewed dimer-purification theorem below strengthens their global structure but does not settle return. Neither this palette nor any finite gate resolves the original unrestricted pair problem.

### 21:22 strategic reset and current bounded assignments

The [fresh Astra strategic assessment](research/searches/progress-assessment-2026-10-19-2122.md) judged the portfolio overconcentrated on regular P5 and preserved a direct constructive attempt. A Sol applied supplementary-angle elimination and parent-wise projection to the **same** eight P-parent and six Q-parent one-T maps, all phases/reflections and shared strict angle variables. The [preserved exact decomposition and bounded gate](research/searches/one-t-angle-decomposition-sol-2026-10-19.md) returned **UNKNOWN after 180.0185 seconds**; all 48 pairs remain unresolved, with no witness or UNSAT. It retains rational projection, two narrow pruning lemmas, a pre-check SMT formula/hash and coverage ledger. The [independent Sol hostile review](research/reviews/one-t-angle-decomposition-hostile-sol-2026-10-19.md) passed exact equivalence, pruning and honest UNKNOWN scope. It noted that the unused SAT `--check` path does not validate assignment-domain indices, and the raw SMT2 omits timeout/seed options (set in Python replay). The already launched aggregate call did not use the assessment's later 30-second per-branch scheduling; no further solve or cap extension is authorized this design cycle. An angle witness would still require metric dissection, positive T subsegments, nonoverlap and intrinsic recognition before any solution claim.

The second short assignment succeeded in finding a new exact charge. The [extracted theorem](research/lemmas/balanced-heptagon-pp-dimer-purification-2026-10-19.md), [incidence gate and replay](research/searches/heptagon-mixed-discharge-sol-2026-10-19.md), and [independent Sol hostile review](research/reviews/heptagon-mixed-discharge-hostile-sol-2026-10-19.md) prove for **all balanced Q7 words** that PP-degree two on P is impossible pointwise: its two nonadjacent PP sides would flank a PQ side requiring two A endpoints on one Q, but Q has only one A. The window ledger (equivalently exact rational PQ charges `(-1,+1,+1,-1)/5`) then gives only `O(R)` PP-degree-zero P copies, including sparse BBB defects at `alpha=120°`. Translated compactness yields a tiling of the same fixed shapes where every P has exactly one PP neighbor, so the PP graph is a perfect matching. The rational native-incidence gate checked all four surviving mixed words and both QQ parities; its feasible flows are algebraic incidences, not plane tilings. **No periodicity or plane existence follows.** Reflected QQ holonomy remains uncontrolled; the prior reviewed four-face quotient gate was UNSAT for the mixed words at alpha124, and no larger torus/patch search is justified. This conservation cycle is complete; stop it under §5 unless a new global return invariant appears. Next fresh Astra assessment: **21:52 UTC** while active; Astra remains reserved for periodic strategy, Sol for implementation and hostile reviews.

The new dimer matching justified one exact global-return probe. The [cocycle report and Sage certificate](research/searches/mixed-q7-dimer-return-sol-2026-10-19.md), independently [Sol hostile-reviewed PASS](research/reviews/mixed-q7-dimer-return-hostile-sol-2026-10-19.md), compute the owner-dimer frame transported across a BB→CC seam for each of the four mixed words. An orientation-preserving placement rotates its physical axis by **+72°** for every real alpha and positive metric; a reflected placement reverses the physical signed turn. The prior exact 124/128 immediate seam atlas realizes both local parities, so a conserved physical dimer direction or reflection-independent nonnegative turn is false as a local invariant. This does **not** prove a plane tiling with both parities, nor a global obstruction or period. A parity-compensated native +72° is only bookkeeping without an embedded carrier bound. Stop this specific return route under §5; the missing theorem is a constraint on globally extendable seam sequences or an exact complete transverse carrier.

### Binary square-lattice power-cell construction: exact pair with periodic escape

A fresh direct construction cycle outside the regular-P5 palette produced a strict convex P5/Q7 family from binary weighted square-lattice power cells. The [exact construction and finite census](research/searches/fresh-convex-pair-construction-sol-2026-10-19.md), [extracted periodic counterexample](research/counterexamples/binary-power-cell-pentagon-heptagon-periodic-family-2026-10-19.md), and [independent Sol hostile review](research/reviews/fresh-power-cell-hostile-sol-2026-10-19.md) establish that **every** displayed parameter `0<d<1/4` has a rank-two periodic tiling with periods `(1,−1)` and `(4,0)`. The binary field's four residues give cells Q,P,−P,−Q with exact strictly convex coordinates; the power diagram supplies degree-one coverage. Thus choosing an aperiodic binary field could not make those *same shapes* an aperiodic pair. The exact dependency-free 4×4 binary-field census at `d=1/5` found eight two-class `{5,7}` fields and sixteen three-class `{5,8}` fields among all 65,536 labeled fields; this finite result is not a classification of other fields or contrasts. An initial claim that small contrast forces a quadrilateral power cell was **falsified and corrected** by an exact diagonal-clipping example. Stop this specific source/weight family under §5; reopening requires different shapes and intrinsic forcing, not a new field for these shapes.

A separate broad trivalent-pair sprint [recorded a rediscovery](research/searches/broad-trivalent-pair-theory-sol-2026-10-19.md): unique root-side neighbor continuation would force a periodic tiling, but that predicate is a strict special case of the already [reviewed certain-transition connectivity theorem](research/lemmas/hexagon-five-unequal-adjacent-periodicity-2026-10-15.md). No new theorem, candidate or computation resulted. Stop it under §5; an unrestricted impossibility proof still lacks a reduction of arbitrary convex pairs to a finite deterministic transition regime.

Two further construction probes stopped without candidates. The [irrational-strip record](research/searches/irrational-convex-strip-sol-2026-10-19.md) gives an exact rectangle pair with a translation-free Sturmian row tiling **and** explicit mixed rank-two periods `(1+sqrt(2),0),(0,1)` plus monohedral omissions; it also proves only the narrow fact that a continuous common row interface with two incommensurate periods is straight. No convex five-sided forcing geometry emerged. The [Ammann three-to-two probe](research/searches/ammann-three-to-two-convex-sol-2026-10-19.md) found its first cap-transfer topology duplicates the reviewed H/D incidence obstruction, while a proposed extra recipient had no defined global boundary words or sector ownership. It produced no new pair or theorem and stopped under §5. These are diagnostic stopped routes, not evidence for unrestricted impossibility.

The [broader obtuse-angle probe](research/searches/obtuse-two-convex-periodicity-sol-2026-10-19.md) corrected an initially vacuous hypothesis: if every polygon angle exceeds 120°, no plane tiling exists; if all angles lie `(90°,120°]`, every occurring angle must equal 120° and every occurring tile is an equiangular hexagon. Its complementary-angle dual and multiplicative sine holonomy yielded no new species/placement constraint in that narrow interval and no periodicity theorem for two equiangular hexagons. Stop this analytic cycle under §5. A separate incenter-Voronoi pinwheel gate is active as a distinct constructive source test.

The [exact pinwheel incenter Voronoi gate](research/searches/pinwheel-incenter-voronoi-sol-2026-10-19.md) and [independent Sol hostile review](research/reviews/pinwheel-incenter-voronoi-hostile-sol-2026-10-19.md) now close that **fixed unweighted site rule on the established 125-triangle source patch**. Exact Q(sqrt5) clipping gives 76 fully interior cells: 20 quadrilaterals, 32 hexagons and 24 heptagons, in **eleven** reflection-inclusive congruence classes. A strict outside-site clearance certificate protects 65 cells spanning all eleven classes from every possible site outside the source triangle. Thus any infinite source containing this exact patch retains at least eleven cell classes and a quadrilateral; no two-class all-≥5 output follows from this rule. The result is conditional on patch occurrence and does not classify every pinwheel source or other site/weight choices. Stop this rule under §5; do not grow the patch or tune sites without a new construction principle.

The [two-equiangular-hexagon analytic gate](research/searches/two-equiangular-hexagons-sol-2026-10-19.md) and [independent Sol hostile review](research/reviews/two-equiangular-hexagons-hostile-sol-2026-10-19.md) prove that any tiling by strictly convex equiangular 120° hexagons has full-edge trivalent contacts, an abstract ordinary honeycomb cell complex, and one global set of three unoriented edge directions, including arbitrary reflections. These facts alone do **not** force either occurring shape to be centrally symmetric: the [exact triangular-lattice power-cell counterexample](research/counterexamples/equiangular-hexagon-mixed-noncentral-periodic-2026-10-19.md) has one noncentral A and one regular B, with mixed periods `(3,sqrt(3))` and `(6,0)`. The example is itself killed for the original target by that periodic escape and by B-only omission. General conditional periodicity for a pair with **both** members noncentral remains unproved; the exact missing step is global metric/species line-spacing recurrence or a repeatable complete transverse strip. Stop this analytic cycle under §5 without enlarging finite quotients or assuming abstract honeycomb implies geometric periodicity.

The [staggered Fibonacci-row Voronoi probe](research/searches/staggered-fibonacci-voronoi-sol-2026-10-19.md) stopped at an immediate inherited source period. Its exact sites `(x_n+(m mod 2)/2,2m)` have translation `(0,4)` regardless of the irrational Fibonacci gaps in `x_n`; the ordinary Voronoi tiling inherits that period. A symbolic local inventory in the same note has three hexagon classes, also failing the two-class gate. This fixed rule is internally checked but not hostile-reviewed because its explicit source period alone kills its candidacy. No further row census or tuning is justified under §5.

The [primary-source audit of Cáceres–Márquez's 2002 Voronoi machine](research/literature/aperiodic-tiles-machine-primary-gate-2026-10-19.md) found no unmarked two-convex pair. Its Figure 8/Theorem 6 supplies five **decorated** prototiles; Theorem 4/Corollary 5 rely on inherited drawings, colors and sometimes edge orientations to force aperiodicity. Figure 6 has a rhomb-only periodic omission, and Figure 14 shows a centered-square periodic omission even with a Voronoi-compatibility constraint. The paper leaves minimum cardinality open; it does not establish a two-class specialization with ≥5 genuine sides or shape-only forcing. This is a stopped primary-literature source, not an impossibility theorem for all Voronoi dualizations.

### Two equiangular hexagons with intrinsic side-length matching

The [21:52 Astra assessment](research/searches/progress-assessment-2026-10-19-2152.md) selected the exact honeycomb length-word mechanism and a separate one-T affine-state compression gate. The [two-length hexagon theorem](research/searches/two-equiangular-two-length-gate-sol-2026-10-19.md) and [independent hostile review](research/reviews/two-equiangular-two-length-hostile-imbalance-sol-2026-10-19.md) show: if **each** of two strictly convex equiangular 120° hexagons has at most two distinct numerical side lengths, then the pair is untileable or admits a rank-two periodic tiling. Exact closure forces every noncentral binary word to alternate `(a,b,a,b,a,b)`. Two such species have a bipartite corner-transition graph with at most two edges, incompatible with a trivalent vertex. A central member tiles by opposite-edge flat-torus gluing. The 64-word exact audit supports but is not needed for the symbolic arbitrary-real proof. This closes only the stated restricted family. A new word must use at least three lengths in at least one member and have both members noncentral.

The [imbalance cocycle gate](research/searches/hexagon-imbalance-cocycle-sol-2026-10-19.md) and [independent hostile review](research/reviews/hexagon-imbalance-hostile-sol-2026-10-19.md) show that elementary dual-triangle holonomy is automatic from exact edge matches, so it supplies no scalar centrality or rational-return invariant. The parametric words `A=(c,h,c,h,c,h)`, `B=(c,c,c+b,c-b,c+b,c)` with `c=h+a`, `h,a>0`, `0<|b|<c` have an exact local AAB triangle even with irrational `b/a`, but all branches except `b=a` are globally untileable by a private-side endpoint/corner obstruction. At `h=a=b=1`, the fixed pair `A=(2,1,2,1,2,1)`, `B=(2,2,3,1,3,2)` has 5,184 labeled immediate B-coronas, with a [separate exact clipping verifier](research/reviews/verify_hexagon_imbalance_corona_sol.py). Neither species tiles alone: A has the binary odd-cycle obstruction; B has a mandatory `(3,1)` corner whose neighbor sets have empty intersection in the B-only corner graph. A predeclared small [periodic-carrier search](research/searches/hexagon-imbalance-periodic-small-sol-2026-10-19.md) then found a four-cell mixed carrier. Its independent [integer verifier](research/reviews/verify_hexagon_imbalance_periodic_sol.py) checks all seams, exhausts a complete 1,228-pair separation domain, and proves area coverage for Cartesian period lattice generated by `(5,0)` and `(0,4√3)`. A separate [hostile review](research/reviews/hexagon-imbalance-periodic-small-hostile-sol-2026-10-19.md) reconstructed all 24 directed seams and confirmed the periodic development. **The fixed metric fixture is killed for aperiodicity.** No general periodicity conclusion follows for the whole `b=a` family or arbitrary two noncentral hexagons. Stop this fixture under §5; a new metric or symbolic mechanism is required.

A separate [three-length seed](research/searches/two-equiangular-three-length-seed-sol-2026-10-19.md) has exact words `A=(1,2,2,2,1,3)`, `B=(3,2,2,2,3,1)` and both a 1-2-3 corner triangle and a 2-2 loop. The only current global fact is a parity condition on any finite translation quotient (`n_A,n_B` both even). It has no verified corona or plane tiling. Do not count legal one-vertex stars as existence. The [independently reviewed complete-flat-development lemma](research/lemmas/equiangular-hexagon-honeycomb-development-2026-10-19.md) explains why an **actual infinite legal honeycomb assignment** yields a plane tiling, and why a rank-two periodic assignment kills it; see its [hostile review](research/reviews/equiangular-honeycomb-development-hostile-sol-2026-10-19.md). It does not produce an assignment for arbitrary words or prove universal symbolic aperiodicity.

The [one-T affine-state first gate](research/searches/one-t-affine-state-gate-sol-2026-10-19.md) exhaustively tested 8,190 nonempty proper cuts of preserved P-map 0, selected a minimum size-3 frontier, and found **10 distinct states for its 10 phase/reflection prefixes**. The declared compression rule required nontrivial merging, so the design cycle stopped after this cut, without another solver run, complete parent cover, shared-angle witness, or UNSAT conclusion. An [independent hostile review](research/reviews/one-t-affine-state-hostile-sol-2026-10-19.md) and [separate verifier](research/reviews/verify_one_t_affine_state_hostile_sol_2026_10_19.py) passed. Reopening this same fixed dissection problem requires a changed compression invariant with a concrete first-cut advantage or a simultaneous exact strict angle witness; repeated aggregate SMT timeouts remain blocked under §5.

**Stopped changed hexagon gates (22:07 UTC):** The first proposed five-label A word `(5,2,3,4,4,3)` was caught failing exact vector closure and is **invalid**; no claim or computation may use it. The corrected explicit pair is `A=(5,3,3,4,4,2)`, `B=(1,3,3,2,2,4)`, with closure imbalances `+1,-1` and unique private side lengths `5,1` forcing AA and BB seams. The [private-dimer design report](research/searches/equiangular-private-dimer-recursion-sol-2026-10-19.md) and [independent hostile review](research/reviews/equiangular-private-dimer-recursion-hostile-sol-2026-10-19.md) verify both seam placements, boundary words, and no monohedral tiling. The private labels disappear from the dimer boundaries, and no second forced grouping or substitution was found; that specific recursion route is blocked. A [predeclared small symbolic periodic test](research/searches/hexagon-corrected-private-periodic-small-sol-2026-10-19.md) returned solver UNSAT for all 33 honeycomb HNF quotients of at most six faces, allowing all phases, reflections, and omission; this is **only a bounded negative result**, with no infinite tiling or aperiodicity inference. A separate [vertex-charge ledger](research/searches/hexagon-corrected-private-vertex-charge-sol-2026-10-19.md) has an exact feasible formal witness, so native-corner counts, private-endpoint balance, unsigned edge counts, and Euler balance cannot obstruct this pair; it supplies no actual plane wiring. Stop both mechanisms under §5 pending a materially new global invariant or explicit infinite assignment.

The [reviewed alternating-binary / bipartite-partner theorem](research/lemmas/alternating-binary-hexagon-bipartite-partner-obstruction-2026-10-19.md) proves that A `(a,b,a,b,a,b)` cannot tile with any B whose numerical corner graph is bipartite; see its [independent hostile review](research/reviews/hexagon-binary-partner-bipartite-hostile-sol-2026-10-19.md). Exact closure of B strengthens an initial global charge to a forbidden native corner. A noncentral B with no equal adjacent numerical side lengths automatically has a bipartite corner graph, since closure forbids equal opposite sides and the other odd separations are adjacency. This is a restricted exclusion and does not address B words with equal adjacent sides, such as the killed `(2,2,3,1,3,2)` fixture.

### Nonregular obtuse P5/Q7 palette (22:14 UTC)

The [structural reduction](research/searches/nonregular-p5q7-dimer-structural-sol-2026-10-19.md), independently [hostile-reviewed PASS](research/reviews/nonregular-p5q7-structural-hostile-sol-review-2026-10-19.md), treats angles P=`(100,100,110,115,115)` and Q=`(125,125,125,130,130,130,135)`. The complete trivalent star list has two PPQ and three PQQ types. Pointwise P parity eliminates the PPQ `(110,115,135)` star, forces adjacent 115 corners and a unique PP edge per P, and pairs all P into dimers. Every Q has either one or three PPQ130 corners. The three-corner defects have at most O(R) count in any R-window, uniformly in its center, so a defect-free translated-limit tiling exists whenever any tiling exists. The tested Euler, parity and signed-turn return invariant has no contradiction; its hoped-for periodicity implication is stopped under §5.

A distinct [exact metric](research/searches/nonregular-p5q7-palette-metric-sol-2026-10-19.md) uses cyclic P angles `(115,115,100,110,100)` with sides `(L,1,1,1,1)` and cyclic Q angles `(130,130,130,125,125,125,135)` with sides `(1,a,1,b,1,1,1)`, where `L=2cos35°−2cos65°≈0.7930675651` and `a≈0.9728413872`, `b≈1.2592727236` are fixed exactly by cyclotomic closure. Exact strict convexity, all native corner stars and endpoint-compatible side matches passed [independent metric review](research/reviews/nonregular-p5q7-palette-metric-hostile-sol-2026-10-19.md). That review caught a literal error in the report and script comment: Q side5 needs a same-chirality half-turn mate, not a mirror mate; the report and comment were corrected, and replay remains unchanged.

The [2P+2Q flat-torus certificate](research/searches/nonregular-p5q7-minimal-torus-sol-2026-10-19.md), independently [hostile-reviewed valid](research/reviews/nonregular-p5q7-torus-hostile-sol-2026-10-19.md) with a [separate exact checker](research/reviews/nonregular-p5q7-torus-hostile-sol-2026-10-19.py), pairs 24 native darts into 12 equal-length seams and eight trivalent 360° vertices. The connected orientable quotient has Euler characteristic zero. Its complete flat universal cover is the Euclidean plane, and its deck group is a rank-two translation lattice. **The fixed candidate tiles periodically and is killed for the main objective.** The same certificate transfers conditionally to every strictly convex realization with these angle words and cross-species side equalities `P4=Q0, P3=Q2, P2=Q4, P1=Q6`; no larger metric claim is made. Stop this fixed candidate under §5. The original unrestricted objective remains unresolved. The subsequent changed palette gate is checkpointed below; research is now stopped at the user’s end-of-day request.

### End-of-day handoff: alternate obtuse palette gate and stopped routes

**Unresolved — termination is the user’s requested end-of-day stop.** The
[alternate bounded cycle](research/searches/alternate-obtuse-p5q7-palette-cycle-2026-10-19.md)
and [hostile review](research/reviews/alternate-obtuse-p5q7-palette-cycle-hostile-2026-10-19.md)
cover exactly 919 angle-multiset pairs: 266 fail angle participation, 200 fail
rational balance, and 453 pass; all 453 admit formal two-of-each integer
corner inventories. These are necessary local counts, not edge gluings or
plane existence. The one realized unit-incircle pair, with cyclic angles
P=(95,105,110,115,115), Q=(125,125,125,125,130,130,140), has disjoint P/Q
side lengths and no monohedral stars, hence cannot tile even with unrestricted
contacts and reflections. Other metrics, relative scales and surviving angle
palettes are unclassified. Stop this exact cycle under §5: a restart needs a
new side-length matching or global forcing mechanism.

The preceding nonregular fixed metric is separately killed by its reviewed
periodic torus, not by this negative metric gate. Its conditional transfer is
limited to the stated angle words and four cross-species side equalities.
The dimer/defect result alone supplies no universal return theorem. The
one-T compression, corrected private-dimer recursion/charge/at-most-six-face
quotients, mixed-Q7 seam invariant, and source-specific Voronoi/power-cell
routes remain stopped at their recorded gaps or counterexamples. Preserve
all certificates, exact checkers and hostile reviews; do not reinterpret
bounded negatives as aperiodicity or restricted exclusions as unrestricted
impossibility. A future research session needs an explicit new global
construction or invariant before reopening those mechanisms. Historical
scheduled resets in the body are inactive at this handoff. Start instead
with the shape-first patch exploration recorded at the top of this log.

Latest replay commands (run from the repository root, assertions enabled):

```text
mise exec -- conda run --no-capture-output -n arisearch python research/searches/nonregular-p5q7-torus-check-sol-2026-10-19.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/nonregular-p5q7-torus-hostile-sol-2026-10-19.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/alternate-obtuse-p5q7-palette-cycle-2026-10-19.py
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/alternate-obtuse-p5q7-metric-cycle-2026-10-19.sage
mise exec -- conda run --no-capture-output -n arisearch python scripts/replay_research.py
```

End-of-day verification: both retained nonregular torus checkers, the alternate
919-palette replay, and the alternate metric Sage replay passed; `git diff
--check` passed. The full copied-evidence registry replay was started and
stopped after its first two passing entries to keep the requested wrap-up
proportional; it was not completed. No full-registry pass is claimed.
Only this log and four latest status reports were edited during this tidy.
All research artifacts are preserved; no commit, push, reset or cleanup was
performed.

## Two disjoint flat hosts joined by one pentagon

**Active exact patch experiment.** A convex P5 with native angles
`(90,120,90,120,120)` supplies a right corner at each of two
nonparallel host sides on distinct Q7 copies. The Q host lengths
are `2(sqrt(3)-x/2)` and `2`, with rational positive `x` in the
current sweep. The ratios are irrational. Reflecting the shared
pentagon across each perpendicular arm supplies the other two
right corners. This changed incidence avoids the single-right
compulsory cap architecture and the whole-rail hypothesis.

The first [exact sweep](research/searches/two-host-incommensurate-pentagon.sage)
tested 17,556 prescribed flank words, found 56 positive closures,
and verified all 56 five-tile patches. Each has a simultaneous
nine-tile completion of the four prescribed corner gaps. Additional
whole-plane local angle checks are stronger. The bounded corner
growth found a seven-tile patch with no already formed gap below
90° in 192 total visited nodes. A completed corner in the patch
can be adjacent to an angular defect at a different vertex.
The nine-tile evidence alone makes no extension claim.

**Checkpoint.** The incoming first-arm variant changes the first
host length to `sqrt(3)*x` and makes the two perpendicular seams
meet at P1. It tested 8,124 flank words, found 56 exact five-tile
seeds, and gave 55 prescribed nine-tile completions. Its checked
growth reached eight tiles. In the two variants the compulsory
sector trees closed in 192 and 524 nodes respectively, with zero
open leaves and no budget cutoff. Thus no plane tiling can contain
one of the enumerated seed patches. This does not exclude other
patches of these shapes or unsampled metrics. A finite periodic
assembly attack found no centrally symmetric convex carrier among
1,404 witness subsets and recognized its rectangle control. These
period results concern only the stated carrier test.

[Exact domain and restart](research/searches/two-host-incommensurate-pentagon.md)
includes the Sage replay and the [independent polyhedral witness check](research/reviews/two-host-incommensurate-pentagon-witness.sage).
The three congruent sectors at the incoming variant's common seam
tip force its angle to be 90° or 120° in any minimum-angle-90°
extension. Retire the examined seeds. A changed construction can
keep the 90°+90° host and design a second 75°+105° host with
a nonreflected companion. Recompute the now-acute sector domains
and require a common exact two-host patch before any larger sweep.
No candidate meets the acceptance gates.

### Asymmetric split at the second flat host

The exact [asymmetric split experiment](research/searches/two-host-asymmetric-split.sage)
uses a P5 with angles (90,135,75,105,135) and lengths
(sqrt(3)/2,1,1,1,1/2). Its shifted copy supplies the 105° sector at
the 75° corner. The two Q7 hosts have lengths sqrt(3) and 2.
At the first Q host endpoint, two 135° pentagon corners already
meet. The host must have angle 90° there in this palette, whose
minimum is 75°. The initial obtuse endpoint premise therefore fails
structurally. Enabling the right endpoint gave 30 exact five-tile
placements through the first successful Q angle word, in 3,200
metric trials (including repeated trial values). The compulsory
sector search visited 68 nodes with no open leaves. No placement
grew to six tiles while passing the angular gap test.
The first witness had no centrally symmetric convex carrier among
its 31 nonempty subsets. This tests that witness only.
The [standalone witness check](research/reviews/two-host-asymmetric-split-witness.sage)
retains the exact first placement. The asymmetric P5 itself tiles
periodically. Its adjacent 75° and 105° corners straighten when
two copies are joined by a half-turn about their common side's
midpoint. The resulting centrally symmetric convex hexagon tiles
by translations. This escape applies to every positive stretch
of this P5 and every potential partner. Retain this P5 as an
omission control. The original two-right-corner P5 has a different
angle word and requires a separate analysis.

### Inverse metric from four prescribed pentagon caps

The [inverse metric sweep](research/searches/two-host-full-flank-inverse.sage)
solves both polygons' vector closures with exact length constraints for
the four prescribed pentagon caps. The first 18,000 distinct systems gave
47 distinct five-tile seeds with disjoint hosts, and a one-cap overhang
variant gave 14. In each variant some seeds admitted three prescribed
caps individually. Every seed had a gap below 75° and none admitted all
four caps together. Both system budgets bound these results. Next test an
overhang on the seam between the 75° and 105° sectors themselves, which
moves the first endpoint incidence and changes which gap is compulsory.

#### Host seam overhang and pentagon-only period

Overhangs on the asymmetric seam and two endpoint flanks gave 103
distinct five-tile seeds and 66 labeled four-cap completions in a
28,000-system prefix. The independently checked nine-tile witness
closes both endpoints of both disjoint, incommensurate hosts. A
60° gap remains between two reflected 150° corners at the first
seam tip. This excludes all extensions of that incidence in a
minimum-angle-75° palette. The 135° tip variant gave 12 angularly
viable seeds and two nine-tile cap completions in 16,000 systems.
All twelve compulsory trees closed at the five-tile root.

The exact reversal attack yields a P-only period in both variants.
Halfturn across the edge shared by the 75° and 105° corners gives
a convex centrally symmetric hexagon, which tiles by translations.
This escape holds at every strictly convex metric of the adjacent
supplementary pentagon class. An independent checker confirms the
nine-tile geometry and checks a period lattice over eight possible
nonzero overlapping shifts for an exact 135°-tip metric.
[Search, proof and replay](research/searches/two-host-full-flank-inverse.md).
[Standalone witness verifier](research/reviews/two-host-overhang-caps-witness.sage).

The changed premise places the two supplementary corners at P2 and
P4, and excludes any other adjacent supplementary P corners. For a seam
overhang the shorter seam tip must be at most 105°. In the first
unfiltered separated-split template both far angles exceed 105°, so
skip that template before solving metric systems. Restart from the
separated split with the angular prefilter, and prioritize covering
the seam tips together with the four host endpoints. Unrestricted
plane existence and aperiodicity remain unresolved.

The 6,000-system separated-split pass reached an exact five-tile seed
passing the angular gap test with P=(90,120,75,150,105). A separate
eight-tile partial completion closed three prescribed host endpoints.
For the first angularly admissible seed the direct carrier test covered
31 subsets, and the reversal test covered 58 assemblies with no carrier.
The eight-tile partial patch has also passed the direct carrier test.
The replay emits exact lengths and poses. These are interim witness
results from the capped domain.

```text
mise exec -- conda run --no-capture-output -n arisearch env SEPARATED_SPLIT=1 SEAM_OVERHANG=1 FLANK_OVERHANG=0,2 FULL_FLANK_SYSTEMS=6000 sage research/searches/two-host-full-flank-inverse.sage
```

### Fivefold crowns with two side lengths

The [regular pentagon and hexagon corona search](research/searches/regular-pentagon-two-length-hexagon-coronas.md) found two exact omission-resistant pairs passing the cyclic side test in its finite metric domain. Five congruent hexagons close around the regular pentagon in each pair. A subsequent exact sector search excluded both complete crown seeds from any plane tiling, allowing reflections and unrestricted contacts. The test only excludes those prescribed rings. Reconsider the construction if a different outer seam or a heterogeneous central corona supplies a positive extension.

### Sliding T junctions in a mixed Voronoi hexagon dissection, 20:45 Madrid

Clipping two triples of Voronoi sites to a regular hexagon gives two convex pentagons and four independent physical flips of the six-tile filling. Neither species can tile by itself, by exact corner sums. The original pair tiles periodically. Keeping the four T-junction split ratios fixed while deforming two adjacent fillings breaks one old seam but makes the cyclic side-cover test fail around P. Letting those ratios slide instead leaves three shape parameters including scale after restoring the P-to-P internal seam. [Construction and scoped exclusions](research/lemmas/voronoi-hexagon-seam-deformations-2026-12-01.md)

In the Euclidean chart `(x,√3y)`, the new pentagons are P = [(1,3),(−45/17,3),(−18/17,6/17),(−1/34,1/102),(1,6/17)] and Q = [(6,0),(3,3),(18/17,3),(18/17,6/17),(99/17,−3/17)]. Both pass cyclic native-side reconciliation. The original six-tile pattern now gives a convex 120° hexagon with alternating side lengths 6 and 101/17. Such hexagons alone cannot tile: 120° excludes T junctions, while three incident corners cannot alternate the two lengths. An alternative regrouping could still yield a period. [Parent and exact two-parent assembly](research/certificates/voronoi-sliding-macro-seam-2026-12-01.json)

A first 21-tile beam run produced a 60° exposed gap, smaller than every native angle. Starting again from the 12-tile double parent and pruning all currently uncovered angles produced a 23-tile patch with root clearance squared 1290172/1148175 in squared tile diameters. It has eight edge-surrounded tiles and seven whose whole geometric corner stars also close, including both species. Every remaining exposed gap has an admissible angle sum. This is a finite patch. Its extension to the plane and the existence of periodic regroupings are open. [Exact patch](research/certificates/voronoi-sliding-seam-angular-growth-2026-12-01.json) · [Growth and angular audit](research/searches/voronoi-sliding-seam-angular-growth-2026-12-01.py)

**Sliding parent follow-up for the next review.** Independent local consistency testing reduced 134 directed side profiles to 27 and reports compulsory full P1–Q3 and P2–P3 reversed seams. The P2 neighbor is a 120° rotation about P3, giving a triple of P tiles; each P1 then determines its Q neighbor. If this forces disjoint six-tile parents in every tiling, the alternating-length parent obstruction closes the candidate, including the angularly admissible 23-tile patch. Exact arc enumeration and independent regrouping review are in progress. Constructive redirection: preserve competing interior seam assignments or a second true assembly before expanding the search.

#### Six-site closure and rotated right arm

The [fixed-site search](research/searches/two-host-separated-tip-closure.md)
and [independent witness checker](research/reviews/two-host-separated-tip-witness.sage)
verify an eight-tile patch closing three host endpoints and the reflected
seam tip together, using three added pentagons for the four sites.
The fourth host endpoint and the short asymmetric seam tip each have a
90° gap with no fitting placement even in the five-tile seed. Exhaustive
site joining for the three exact metrics found simultaneous closures
of at most two, four and three sites respectively. The three largest
witnesses gave no carrier in the stated subset and hull-edge reversal
tests.

The reflected prefix ended at 6,000 metric systems. All 225 distinct
angular survivors failed a compulsory sector at the seed. The new
rotated right companion uses the other right arm and replaces the
reflected tip by an overhang. Its 4,500-system prefix with 450-system
template caps found 77 angular seeds. Their compulsory trees exhausted
124 nodes, reaching seven tiles, and the separate cap test reached
eight. The first rotated metric can close either three host endpoints,
or two host endpoints and the new right seam tip. It dead-ends at the
same two 90° sites as the reflected metrics. These conclusions exclude
the tested seed occurrences only.

Restart at the short asymmetric seam before prescribing caps on all
four flanks. In the retained templates its short far corner requires a
90° filler at a straight host-side continuation. Force that filler
first and test it jointly with the cap at the first Q0 endpoint. Change
which arm is short or the angle of its far corner if both possible P0
poses continue to overlap the seed. The search file retains all three
exact metrics and the rotated sweep command. Plane existence and
universal aperiodicity remain open.

#### Short seam and Q0 cap solved before flank lengths

The inverse-placement search produced a new exact 11-tile patch closing
both seam tips and all four endpoints of two strictly disjoint Q hosts.
It first joined the short-seam filler and Q0 cap, then solved the other
placements. The pentagon angle word changed to (90,105,60,165,120) and the
right companion uses the other right arm. This first complete witness
still has the asymmetric companion arm short. The coordinate certificate
is in [two-host-compulsory-sites.json](research/certificates/two-host-compulsory-sites.json).
The scout reached it in 102 pose systems and 377 linear-programming nodes.
Exact checks passed for pairwise separation and target coverage. Independent
geometry, new short-arm alternatives and periodic escape tests follow.

### Overnight research allocation, effective for the 21:03 Madrid review and later

For every live branch state (1) the specific uncertainty the last cycle removed, with its supporting artifact or observation, (2) the cheapest discriminating experiment and the outcomes that would change the allocation, and (3) why spend the next cycle here or why hold/retire it. Finish with precisely one explicit allocation decision for the next 15 minutes. Identify the selected branch, what the primary Sol will do, what a pass and a failure trigger, and the opportunity cost. A whole-family exclusion earns credit when it retires future work. A construction earns credit when it survives a predecessor's failure. Candidate totals or patch sizes alone cannot earn another cycle. Include this decision in both the early direction file and the final handoff; update the decision if verification changes the evidence. The first handoff can be brief and may request a specific falsification check on the chosen branch.

At the changeover, live experiments include the replacement two-host pentagon/heptagon contact, the competing notch fillers of the deformed pentagon dimer, and the three-length regular-pentagon crown that survived its predecessor’s base-contact obstruction. Check intervening artifacts for changes and retirements. The earlier forced alternating-parent pentagon pair and the complete two-length hexagon crowns are closed under their stated scopes.

#### Two-host checkpoint, exposed-sector gate

The independent [geometry audit](research/reviews/two-host-compulsory-sites-witness.sage)
verified the 11-tile six-site witness and a 10-tile, five-site witness
with the primary asymmetric arm short and its far angle 105°. Both
bury four of the five root corners. Their normalized interior disk
radii are 0.238758 and 0.106361. Each exact witness exposes a 15° sector,
at Q0 vertex 6 and tile 6 vertex 2 respectively, against a minimum native
angle of 60°. Retire both exact patch occurrences. The finite period
tests found no cell. The only balanced patch subsets were (2,10) and
(3,8), respectively. Neither had a verified vertex-difference basis.
[Exact scope, coordinates, drawings, and replay](research/searches/two-host-compulsory-sites.md)

The changed experiment maximizes the least side length and overhang
and rejects exact witnesses with a boundary angle that cannot be
filled. Its first retained seven-tile state closes the two compulsory
sites simultaneously and passes that angular screen. P=(6,7,4,11,8),
Q=(6,5,11,5,11,11,11) in units of 15°. Restart from
[its exact coordinates](research/certificates/two-host-angulargate-sites.json)
with COMPULSORY_ANGULAR=1, COMPULSORY_POSES=1700, COMPULSORY_LP=12.
The next discriminating test is to close the remaining four sites
while keeping all exposed sector sums admissible. Then check their
actual filler poses and repeat the period attack if a patch survives.
The balanced-metric scout is bounded and metric infeasibility remains
unclassified. Plane existence and universal aperiodicity remain open.

#### Compulsory Voronoi parent, algebraic dimer escape, and triad/tetrad shell

Reciprocal native-side pruning forces P2 to reversed P3 and P1 to reversed Q3 at the explicit rational 6 versus 101/17 metric. These joins force a three-P ring with exactly three Q occupants. Every Q belongs to such a ring. This excludes the rational pair because its forced alternating hexagon cannot tile, despite the 23-tile patch with seven fully saturated native stars. [Independent exact pruning and reconstruction](research/searches/sliding-pentagon-reciprocal-covers-2026-12-01.py) · [Six- and 23-tile illustration](research/figures/voronoi-cross-seam-pentagons-2026-12-01.svg)

One algebraic change makes the old root-P2 proof fail. Scale the original headings so P1 has length 2√21. With a in (0,6) and b=a/√3 the two sides P2 and P3 and the side Q0 now all have length 2a. For the four retained metrics, exact local pruning allows P2 to choose Q0 or reversed P3, while the P1/Q3 joint still forces a concave seven-sided dimer. Its only reflex angle is 240°. At a=3, exact successive-notch paths have counts 3, 7, 12, 14, 14, 14, 14 through seven steps, ending a path on first repetition. Pure threefold and fourfold cycles are the only closed words through that depth. [New metric, physical notch tests and exact coordinates](research/certificates/voronoi-resonant-dimer-2026-12-01.json) · [Path enumerator](research/searches/voronoi-mixed-notch-paths-2026-12-01.py)

At a=(15−5√3)/2 the square hole inside the four-dimer cycle closes. The three-dimer H and four-dimer T have compatible short edges. Three T copies fit simultaneously around the three short H edges, producing a 15-dimer, 30-pentagon patch with all open corners angularly admissible. There are exactly two such nonoverlapping triples up to the fixed H pose. Requiring every other short edge on the three T copies to meet a short H edge forces nine further H copies, giving three exact overlap conflicts for either original triple. The stronger macro-level angle argument excludes every H in an H/T-only plane tiling. The short-edge endpoints cannot be overhung, all short edges must match whole, and the three short rays belonging to three convex 120° corners at a vertex cannot be paired. [Both shell configurations and forced overlaps](research/certificates/voronoi-regularized-mixed-macros-2026-12-01.json) · [Exact geometric replay](research/searches/voronoi-regularized-mixed-macros-2026-12-01.py)

Retire the pure H/T route at this metric. The remaining discriminator for the native pair is whether a P2–Q0 dimer contact can persist through a second complete surrounding ring without resolving into a triad/tetrad layout or a known strip. One exact cross-macro extension or an obstruction covering those remaining mates would change the allocation.

**Critical dimer regrouping.** Tuning the four-dimer cycle to close its central square creates exact three- and four-dimer macrotiles whose long and short contacts fit. The whole proposed macro system nevertheless fails: shortest sides must pair, three 120° macro corners cannot meet, and the fourfold parent alone forces a square lattice of incorrect covolume. [Proof and exact replay](research/lemmas/voronoi-triad-tetrad-shortest-sides.md). Retire this regrouping even with mixed or slid placements. A continuation on the native shapes needs an assembly outside both macro types.

#### Replacement bridge and compulsory far-host endpoint

The independently audited seven-tile restart is exact. It closes sites 1
and 2 and has normalized root radius 0.11853036. The five-tile seed has
a 90° short seam at site 1 and a 165° Q0 cap at site 2, so the restart
changes the original two-right-cap premise. It still cannot extend:
site 5 is a 90° fan on ray 12 at tile 0 vertex 1 and tile 4 vertex 4.
The least angle is 60°, so one 90° corner is compulsory. The four reflected and unreflected
90° poses of the two species all intersect tile 1 of the original seed.
Adding tiles at the other sites cannot remove either collision.
[Exact continuation](research/searches/two-host-bridge-continuation.sage)
· [Coordinates](research/certificates/two-host-angulargate-sites.json)
· [Audit drawing](research/certificates/two-host-angulargate-sites.svg).
The bounded period attack tried 48 relative poses for each two-tile
inventory and 127 patch subsets, with no verified cell.

The priority is the true P4–Q(75°,90°) bridge, joining the two right
caps before solving flank lengths. The scoped experiment keeps the
original P word and caps Q angles at 150°. The 75° and 90° bridge
ends force the five other Q angles to be 135°,150°,150°,150°,150°.
[Inverse bridge search](research/searches/two-host-two-edge-bridge.sage).
The seven-tile metric is retired. The periodic escape question for other
metrics, plane existence and universal aperiodicity are open.

**Bridge allocation decision.** [Exact replay and proof scope](research/searches/two-host-two-edge-bridge.md).
All 266 systems at ceiling 150° fail strict metric feasibility by exact
nonnegative row-space certificates before overlap testing. Retire that
template domain. At ceiling 165° the first 70 systems also have exact
certificates. Resume the changed ceiling with BRIDGE_ANGLE_CEILING=11
and BRIDGE_POSES above 70, or skip this certified prefix. Allocate the
next cycle solely to this changed bridge premise. A positive metric
triggers flank closure, clearance and periodic escape checks. A full
exclusion redirects the next decision to a different contact incidence.
This defers crown growth and the native cross-macro dimer assembly.

#### Three-length regular-pentagon crowns, reopened first ring

The exact nearest-root corner-fan tree exhausts all four prescribed
six-tile crown seeds after removing all fifteen prescribed outer poses.
In certificate row order, the tree sizes are 22, 23, 18 and 131, with
no cap or straight-compatible terminal leaf. Each selected sector
forbids a straight contributor by its angle sum. This excludes every
occurrence of each prescribed first ring at its own metric, including
extensions by reflected tiles and partial contacts elsewhere.
[Exact fan replay](research/searches/regular-pentagon-three-length-crown-fans.py)

Removing four of the five crown contacts changes the outcome. The
row-4 single-base branch reached 161 exact tiles and root clearance
3.946041347 tile diameters. It does not contain the excluded first ring.
The run stopped after checkpointing node 200 and did not exhaust the
single-contact tree. The mixed translation-cell attack found no verified
cell in 40 relative orientations and 11,904 vertex-difference bases
for the selected small motifs. That finite search leaves other periods
open. [Exact anchored poses](research/certificates/regular-pentagon-three-length-base-4.json)
· [Search scopes and replay](research/searches/regular-pentagon-three-length-crown-fans.md)

The prescribed-crown allocation is exhausted. For allocation review,
the changed single-contact incidence is the positive restart. Its
continuation needs an exact forced-frontier check before expanding
the saved patch, and neither plane existence nor universal
aperiodicity is established.

**Row-4 frontier and translation audit.** The 161-tile patch has 85 P
and 76 Q. Its five whole-side root neighbors are Q,Q,P,Q,Q, all
buried. The exact audit confirms coverage of the old failure wedge and
a compatible fan individually at each of 70 compulsory frontier gaps.
All 26 signed short translations survive exact patch-overlap testing.
This strongly redirects the next decision toward verifying a mixed
quotient by folding the saved patch along two independent surviving
vectors, before further growth. The small-motif negative result leaves
this larger translation-cell opportunity open. The primary prescribed
crown sweep is closed and the changed contact goes back to review.


#### Reflected native dimer at the square-hole metric

The slot-004 review retired the exact fourth crown pair after the
[standalone mixed cell](research/counterexamples/regular-pentagon-fourth-crown-mixed-period-2026-12-01.md)
established periodic coverage with 2P+2Q. The row-1–3 prescribed crown
exclusions leave other incidences open. The 150° bridge template has 266
certified failures, and the 70 systems at 165° remain a prefix.

At the locked metric (a=(15-5\sqrt{3})/2), start with the reflected
notch mate (B=(7,1,1)). The first exact successor sweep closed all six
non-(B) successors by compulsory fans. The repeated-(B) successor
remains open at a patch-size limit. The sweep branches on complete
corner fans and allows partial side contacts. No successor returns to
either original pose for this seed. The best current retained state
has three gaps along the original dimers and two exposed root intervals.
Prioritize those intervals before taking further forced additions on
the remote strip frontier. [Exact search](research/searches/resonant-dimer-reflected-two-bank.py)
· [Poses and terminal sectors](research/certificates/resonant-dimer-reflected-two-bank.json).


**Verified periodic escape.** The root-first exact fan sweep found a
10-dimer patch for the repeated reflected successor and an 11-dimer
patch for the direct successor (9,0,2). Each buries both original
dimers and their seam endpoints. This supersedes the first sweep as
evidence about attainable two-bank interiors. An independent
constituent-polygon audit checked both patches. The 10-dimer patch had
zero conflicts in 74 axial translate checks, after coincident poses
were identified. The 11-dimer patch had 18 ordered conflicts in 102
checks. Folding the first patch along the glide-square translation
and a transverse vector gives a four-dimer cell of covolume and area
900. The standalone audit reconstructs the eight pentagons over
`Q(sqrt(3))` and verifies all 48 ordered polygon translate tests
remaining after exact projection separation.
[Exact cell and coverage proof](research/counterexamples/resonant-dimer-reflected-plane-cell.md)
· [Cell certificate](research/certificates/resonant-dimer-reflected-plane-cell.json)
· [Both exact patches and terminal gaps](research/certificates/resonant-dimer-reflected-two-bank.json).

The experiment resolves whether the reflected seed can have a
two-sided interior and extend periodically at this metric. Retire
the entire square-hole pair, including direct notch seeds, because
one periodic tiling suffices. The exact restart state is the two
certificates and standalone replay above. The locked allocation stops
at the verified cell. No new branch is selected before review.
The next allocation still has the row-1–3 replacement-contact and
exceptional 165° bridge decisions available under their existing
reopening criteria. The unrestricted convex-pair problem remains open.

#### Row-1 regular-pentagon replacement contact

The exact row-1 side-3 seed also closes a third whole unit seam, between
Q side 4 and the second P, because both end at the same vertex. The
locked search found a common 11-tile burial of the three original tiles
and all seam endpoints after 10 fan-tree nodes. The retained branch uses
corner contributors and allows split edges. The seed-adjacent boundary
is empty. The native-coordinate replay verifies that none of the 22
exposed boundary intervals meets a seed tile and all 12 patch sites
on the seed have saturated incident sectors.
[Search](research/searches/regular-pentagon-row-1-replacement.py) ·
[Exact patch and exposed intervals](research/certificates/regular-pentagon-row-1-replacement.json)

**Verified periodic escape.** The 11-tile patch gives three
same-oriented displacement vectors up to sign. Their first tested
independent pair has mixed area 2P+2Q. The first seed-containing
four-tile quotient subset yields exact representatives 0,1,2,3.
Independent reconstruction in `Q(zeta20)` checks all 26 ordered native
polygon translate cases remaining after lattice-box separation and
verifies the exact covolume equals 2P+2Q. The resulting plane tiling
extends the original seed. Ten of the eleven buried patch tiles
belong to this cell's periodic family. The hexagon at patch index 5
has a different orientation. The [18-tile bounded continuation
checkpoint](research/certificates/regular-pentagon-row-1-replacement-frontier.json)
also gives the same seed-containing cell subset. Its separate
nine-node forced-fan scout ended at an angular death. The retained
plane witness settles the metric independently of that scout.

The allocation resolves whether the row-1 replacement incidence can
be buried and then occur in a periodic tiling. The cell retires the
whole row-1 metric across seed choices. Earlier exploratory output
with zero mixed-area bases used the row-4 areas. The row-1 exact
replay supersedes that output. Restart from the
[standalone cell and replay](research/counterexamples/regular-pentagon-row-1-replacement-cell.md)
and [11-tile certificate](research/certificates/regular-pentagon-row-1-replacement.json).
The locked allocation stops at the verified cell. Rows 2–3 still
require replacement incidences, and exceptional 165° bridges retain
their previous reopening criterion. The unrestricted problem is open.


#### Row-2 regular-pentagon half-turn replacement

**Verified periodic escape.** The positively oriented row-2 hexagon
contacts the root on unit side 3 with Q3=P1 and Q4=P0. The half-turn
pentagon shares P1P2. A second hexagon obtained by a half-turn across
placed Q edge 1 completes a 2P+2Q translation cell. In order P,q,p',q',
the basis is u=P3−q1 and v=P4−q'5. Its determinant is exactly the sum
of the native tile areas. Independent replay checked all 34 ordered
lattice shifts surviving closed projection-box separation and all 22
directed quotient edges. The two hexagon edges of index 4 split.
A 13-face patch covers the seed bounding rectangle enlarged by 1/10
on each side and buries all three seed tiles and seam endpoints.

The edge-0 motif exhausted 2,278 vertex-difference pairs with six
area matches and zero packings. Its 108° gap at placed Q1 independently
forces a pentagon that intersects p'. The edge-1 search stopped at its
first witness after 840 pairs. Edges 2–5 were not needed and remain
untested. The witness settles whether this replacement seed extends
periodically. Retire the entire row-2 metric across all seed choices.

Restart from the [exact cell and replay](research/counterexamples/regular-pentagon-row-2-half-turn-cell.md),
[cell certificate](research/certificates/regular-pentagon-row-2-half-turn.json)
and [collar certificate](research/certificates/regular-pentagon-row-2-half-turn-collar.json).
The locked allocation ends at the verified cell. Row 3 and the
exceptional 165° bridges retain their prior evidence and await review.
The unrestricted convex-pair problem remains open.

#### Row-3 regular-pentagon half-turn replacement

The changed three-tile seed separates at row 3. Rotate positive Q by
108° and glue its directed edge 3 from P1 to P0, then add the half-turn
of P across edge 1. The trial edge-1 Q half-turn overlaps the second
pentagon and the inherited basis misses the row-3 covolume. Edges 2
and 3 also overlap the seed. Edges 0, 4 and 5 pack and have 2, 4 and 4
legal native fans at the compulsory 90° wedge at placed q2, including
reflections. Each admits the same explicit fifth tile
$q_2+z^2(Q-Q_5)$, where $z=\exp(2\pi i/20)$.

The six-motif test is exhausted. For the three legal four-tile motifs,
6,568 pairs of vertex differences up to signs and swap gave 27 exact
covolume matches. The independent replay verifies a common strict
interior point at a lattice translate for every match. This resolves
the bounded paired-half-turn cell test and leaves row 3 unretired.
The prior exclusion of the five-Q crown and the status of the 165°
bridges are unchanged. Any later row-3 allocation can restart at the
three five-tile patches and test whether several compulsory fans
coexist before proposing a larger periodic inventory.

[Exact geometry, scope and replay](research/searches/regular-pentagon-row-3-half-turn.md)
· [Certificate](research/certificates/regular-pentagon-row-3-half-turn.json)
· [Independent checker](research/reviews/regular-pentagon-row-3-half-turn-check.py).

**Superseding result on the four crown rows.** The independent slot-007 reviewer completed the alternative row-3 seed beyond the bounded four-tile search and exhibited an exact translation cell of four pentagons and four hexagons. [Eight-tile certificate and replay](research/reviews/slot-007-row-three-periodic-cell-hostile-2026-12-01.md). This retires the last of the four exact crown metrics across all contacts. The square-hole dimer also has a [periodic eight-pentagon tiling](research/reviews/slot-004-square-hole-glide-period-hostile-2026-12-01.md). Retain these as constructive controls. See the [15-minute allocation record](research/reviews/convex-pair-overnight-allocations-2026-12-01.md) for active experiments.


#### Two-host P4/Q bridge at exceptional 165° alignment

The exact angular audit resolves whether a facing ray for the locked
P4/Q(75°,90°) bridge can require an extra perpendicular equality.
Seven labelled P-seed choices have the short 90° gap. Only two
actual P placements face the other 90° gap, with three first-seam
variants. In each, site 1 is N0, site 2 is root P1 and the ray from
site 1 has heading 16 in units of 15°. With z = exp(πi/12) and
native pentagon lengths l_i, the displacement is z^16(l_1−l_4)
by the pentagon closure equations. Both bridge orders and all
allowed reflections give the longitudinal equation a+b=l_1−l_4.
The split sectors meet on heading 21 or 23, according to order.

The independent replay exhausts 2,835 labelled Q words with ceiling
165° and all four second-host side indices. It reproduces 2,200
angular attachments in each order and zero with independent
perpendicular displacement. The original catalogue agrees and its
native metric rows agree on 12 pose representatives. The slot stops
at this empty exceptional domain, before any exceptional metric,
seven-tile packing or period test. The 266 exclusions at 150° and
the 70-system automatic prefix at 165° retain their existing scope.
No metric is retired by this slot.

The exact restart is the [facing table and native equations](research/searches/two-host-two-edge-bridge-exceptional.md)
and [standalone replay](research/searches/two-host-two-edge-bridge-exceptional.py).
Reopening an exceptional alignment requires a changed incidence
with a perpendicular row outside the seed equalities. The other
automatic 165° systems remain open at the metric and packing gates.
No other branch was started during this allocation.


#### Two-length regular-pentagon double contact at Q3

**Exact incidence obstruction.** For case 0, put the hexagon Q in its
native pose and place the unit pentagons at Q3+z^17 P and Q4+z^19 P,
where z = exp(pi i/10). Q3 is saturated. The gaps at Q2 and Q4 begin
on headings 11 and 5 and have angles 180° and 90°, respectively.
All four Q4 poses pack. In the order (corner, handedness, rotation),
they are (0,+,5), (0,−,10), (5,+,10), and (5,−,5).
Each admits 20 geometrically distinct corner completions at Q2 in
the same patch. Every one of these 80 six-tile patches leaves a
seed-side midpoint exposed. The explicit witness in the review
leaves the midpoints of Q sides 0 and 5 exposed.

An independent native-coordinate replay exhausts the four Q4
subtrees in 29, 8, 8, and 5 nodes in the order above. Each search
constrains only gaps whose angle excludes a straight contributor.
Every selected fan is forced in any plane extension. Each branch
closes within the 1,200-node cap per subtree. This contradiction
holds without prescribing a Q2 filler and therefore also covers every
possible offset of a straight contributor at Q2. Both previous exact
traversals replayed successfully with 25 and 43 nodes including the
seed. No plane extension of this seed exists, so it admits no
competing translation cell.

This resolves the full-seam 144°+108°+108° contact only. The first
two-length metric remains open. Restart from the
[native poses, explicit patch, and proof](research/reviews/slot-009-two-length-double-pentagon-hostile-2026-12-01.md)
and the [standalone projection and fan replay](research/reviews/regular-pentagon-two-length-double-contact-check.py).
Replay with
`mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/regular-pentagon-two-length-double-contact-check.py`.
The other Q3 partitions, 144°+72° and 72°+72°+72°, await a later
allocation. Stop at this verified exclusion under the locked allocation.


#### Far endpoint of the native case-0 Q3 star

**Case-0 metric retired as untileable.** Starting with native Q alone,
two exact traversals generated the same 17 stars at the 144° vertex,
including both hands of each Q contributor. The 16 new stars pack and
saturate Q3. The last contributor in each of those fans covers the unit
seam Q3–Q4, but at Q4 leaves 18° or 54° when it contributes 72° at Q3,
and 36° or 126° when it contributes 144° there. Each Q4 gap is too
small for a straight sector and admits no sum of native corners.
This includes the long-side overhang, where the last tile already
contributes a straight angle at Q4. The other seam endpoint Q2 was
recorded and left unrestricted.

The only other star is the predecessor's 108°+108° seed, with the
same exact pentagon tile sets. Its independent projection replay
closes all four subtrees in 50 nodes with zero open leaves. The
alternative support-line replay completes in 43 nodes. Since a plane
tiling containing any Q would have to complete its native Q3, and a
P vertex cannot be completed in a pentagon-only tiling, the exact
first two-length metric is excluded across all contacts. No star
remained open or capped. No collar survived to a period test.

This resolves whether another angle partition can save the first
two-length metric. The conclusion follows from exhaustive local
obstructions and applies to unrestricted plane tilings by these two
shapes, including partial edges and reflections. The exact restart
state is the [endpoint proof and replay instructions](research/lemmas/regular-pentagon-two-length-q3-endpoint-obstruction.md),
[opposite-ray verifier](research/searches/regular-pentagon-two-length-q3-stars.py),
[16 native-pose records](research/certificates/regular-pentagon-two-length-q3-stars.json),
and [double-pentagon verifier](research/reviews/regular-pentagon-two-length-double-contact-check.py).
The other two-length metric and the automatic 165° bridge retain
their prior status for the next review. Slot 010 stops at full Q3
exhaustion. The unrestricted convex-pair problem remains open.


#### Short-flank incidence at the native case-1 Q1 star

**Case-1 metric retired as untileable.** At the 162° vertex of the
second metric, the vacant 198° sector forces a pentagon and a right
corner of Q. The opposite-ray traversals agree on eight labelled
stars, four geometric stars after the exact reflection
(xmapsto Q_4+z^{18}ar x). This reflection exchanges Q0 and Q4.
The two stars with P on the unit side have the same base pair as
the predecessor after the half-turn (xmapsto1-x), verified as
geometric sets. The predecessor and native-frame searches both take
19 nodes. The native search has nine 36° dead leaves and no open or
capped leaves, with all possible straight-contributor offsets left
unrestricted.

For P on short side 1, the common pose is (1+z^{15}P). The right
corner's short flank ends at (1+bz^{15}) against that pentagon, or
at (1-b) against the root hexagon. In both cases the 144° corner
at the tip meets an actual 180° edge-interior sector, leaving 36°.
The first star permits the exact five-tile packing obtained by adding
(z^5P) and (Q_2+zP) to ((Q,1-Q,1+z^{15}P)). It fills both
outer endpoints Q0 and Q2 simultaneously with the short-side
overhang intact. Root side midpoints 3 and 4 remain exposed, and the
36° obstruction persists. No extendible collar survives to a
period test.

This settles whether the short-side alternative saves the second
metric. Every tiling using Q needs one of these four stars and the
regular pentagon cannot tile alone. Both exact two-length metrics
are now closed across unrestricted contacts. The automatic 165°
bridge retains its 70-system infeasible prefix only and awaits
review. Its restart condition is a positive exact (q=l_1-2l_4)
and a simultaneous seven-tile packing. The unrestricted problem
remains open.

The exact restart for this closure is the [short-flank proof](research/lemmas/regular-pentagon-second-two-length-q1-obstruction.md),
[dual-ray replay](research/searches/regular-pentagon-second-two-length-q1-stars.py),
and [pose and terminal-gap certificate](research/certificates/regular-pentagon-second-two-length-q1-stars.json).
Slot 011 stops at full Q1 exhaustion.


#### Metric cone of the automatic 165° two-host bridge

The locked positive-cone experiment recovered 2,200 native metric
systems from 4,400 labelled placements. Each system lifts to both
orders on the N0–P1 segment. For Q host sides 0 and h and bridge
side j, impose the three separate rows q0=l0+l_c, qh=l2+l3 and
qj=l1−2l4, with both prototype closures and all strict length and
seam inequalities. The 1,248 systems with h=j keep both
prescriptions. The exact generator recovered a normalized
nonnegative row-space dual for every system, with zero positive
metrics and zero undecided metric solves. The two crossed variants
contribute 723 each and the reflected variant contributes 754.

[Metric formulation and replay](research/searches/two-host-two-edge-bridge-automatic.md)
· [Sparse exact duals](research/certificates/two-host-two-edge-bridge-automatic.json)
· [Solver-free cyclotomic checker](research/reviews/two-host-two-edge-bridge-automatic-check.py).
The parent angular replay recovered both orders and zero exceptional
systems. The independent checker reconstructed the metric domain from
scalar flank angles and verified every dual in Q(zeta24), with zero
uncertified systems. P closure also gives strict signed projections
excluding the companion-short crossed variant and all h=j systems.

This resolves whether either order can realize the automatic 165°
bridge in the locked two-host domain. The allocation stops at exact
metric exclusion, before packing, straight-sector or period tests.
There is no unresolved metric in this finite template. Restart
from the replay and the three variant keys above. A fresh contact
incidence or altered angle domain requires a new allocation. Both
two-length closures and the four periodic three-length rows retain
their decisions. The unrestricted convex-pair problem remains open.


#### Fixed-heading metric of the row-3 two-fan patch

Slot 013 recovered the five-face incidence from the actual native
poses, including the single strict edge-interior incidence. The
marked eight-face torus has 44 directed side covers and 48 positive
intervals. With all 11 lengths released, the exact linear dimensions
including scale are 2 for the local patch and 1 for the torus metric
projection. The seam between face 3 side 1 and face 6 side 4 implies
Q3 = P4, whereas the local seam between face 0 side 0 and face 1
side 3 gives Q3 = P0. The
[incidence replay](research/searches/row-three-fixed-heading-deformation.py)
uses the old periods only to recover the marked incidence. The
exact sample has P0 = 1 and P1 = 1 + 1/1000.

**Verified periodic escape.** The exact sample preserves the seven
seams, strict face-4 vertex in face-3 edge and both closed fan disks
of radius 1/10. The independent check preserves these incidences
along the segment from the old metric. At face 4 vertex 4 the
unreflected 72° Q filler exposes an impossible 36° gap. The
reflected filler grows along the certificate's six additions to
eleven faces. Equal-pose displacements fold faces 0–4, 5, 7 and 10
into a new four-P/four-Q torus with a reflected pentagon and two
reflected hexagons. Its independent replay certifies all 60 ordered
meeting-translate separation checks and exact area equality. The
44 directed side covers have 48 opposite intervals.

This resolves whether the sampled off-incidence perturbation
escapes the periodic obstruction. At that metric the old cell is
excluded by its full seam, and a different cell supplies a plane
tiling of the same pair. The normalized line away from this sample
and zero remains unclassified. Stop the locked allocation at the
verified periodic escape. Restart from the
[metric and search scope](research/searches/row-three-fixed-heading-deformation.md),
[exact poses and periods](research/certificates/row-three-fixed-heading-deformation-cell.json),
and [independent replay](research/reviews/row-three-fixed-heading-deformation-check.py).
The unrestricted convex-pair problem remains open.


#### Released far endpoint of the row-3 two-fan seam

**Slot 014 decision.** Retire this shortened contact throughout the
positive metric cone. With the other five full seams and old overhang
retained, put $t=p_1$ and $\delta=1-p_3$ after normalizing $p_0=l_0=1$.
Both polygon closures give $p_2=l_2=t+\phi\delta$,
$p_4=\phi(t+\delta)+1-\phi$, and $l_4=\phi^2+\phi p_2$ with
$\phi=(1+\sqrt5)/2$. The positive chamber has $t>0$, $0<\delta<1$,
and $t+\delta>(\phi-1)/\phi$. Reconstruct the five native transforms
and both added Q4 poses from the
[geometry and replay instructions](research/searches/row-three-released-tip.md).
Twenty exact affine separators certify packing for each of the two
six-face patches across this chamber. At $t=1,\ \delta=1/1000$, both
original fan disks have radius $1/10$ and either Q4 filler gives the
new tip a disk of radius $1/4000$.

Both hands are compulsory alternatives at the 72° gap. Along the host
ray their flank lengths are $1$ and $l_4$, both longer than $\delta$.
The 162° host tip therefore meets a filler edge interior and leaves a
compulsory 18° gap for every metric in the chamber. Equality with a
filler flank is outside the positive chamber. The
[independent endpoint checker](research/reviews/row-three-released-tip-check.py)
replays all sample far endpoints, both formal equality comparisons,
and the 15 face-pair comparisons per hand, with zero
observed equal-pose pairs. No compatible plane extension reaches a
lattice test. The separate
[hostile review](research/reviews/slot-014-row-three-shortened-seam-hostile-2026-12-01.md)
replays both hands and proves the same obstruction directly, including
the reverse $p_3>l_0$ contact. At $p_3=l_0$ the slot 013 rotated face-6
period applies throughout its positive contact chamber.

This settles whether releasing this endpoint saves the original
angle word and the specified seed. For strict shortening, tilings
from other incidences of these shape pairs remain unclassified.
The locked slot stops at the full contact obstruction. The hostile
review records a changed Q angle word as a future allocation
candidate. The unrestricted convex-pair problem remains open.


#### Changed angles at the released row-3 two-fan seam

**Slot 015 decision.** Retire this strict shortened contact for
Q angles $(90,108,162,144,72,144)$ and the same length words with
changed Q closure. At $t=1,\delta=1/1000$ all four successive
Q4 hand combinations give exact seven-face packings. Each covers
the two original fan disks of radius $1/10$ and both successive
tip disks of radius $1/4000$ in the same packing. This resolves
the old host-tip uncertainty positively at the patch level.

The new terminal obstruction is on ray 18 from the host tip.
Both first-filler flanks along the host ray overrun the strict
residual $\delta$ because $c>g>\delta$ and $1>\delta$. Each
second filler shares the host's outward flank of length $b$.
A shorter, equal, or longer filler flank leaves 36°, 54°, or
18°, respectively. The 54° equality case uses the 162° host
Q2 and the 144° filler corner. No native sector fits any of
these gaps. This excludes every strict shortened realization
of the prescribed incidence, irrespective of how a period
cell would be assembled. The four sample patches also exhaust
17,314 two-vector translation bases from opposing side
endpoint alignments, with zero inventory-area matches.

Restart from the [exact contact, proof, and finite domain](research/searches/row-three-changed-angle-two-fan.md)
and [standalone native replay](research/reviews/row-three-changed-angle-two-fan-check.py).
The changed-angle equality $\delta=0$, reverse order, and other
contacts remain unclassified. Slot 015 closes at the complete
scoped obstruction. There is no surviving branch of this
allocation and the unrestricted convex-pair problem remains open.



#### Full-seam Q2 star of the changed-angle pair

**Slot 016 decision.** At $t=1,\ \delta=1/1000$, the prescribed
native Q2/Q0/P2 full-seam star passes simultaneous disk coverage
and has no plane extension. With $z=\exp(\pi i/10)$ and the center
at zero, use native maps $w-Q_2$, $z^{19}\bar w$, and
$z^{13}\overline{(w-P_2)}$. At the joints $B=bz^{14}$, $G=gz^5$,
and $U=z^{19}$ the gaps are 108°, 108°, and 144°. The $12\times
12\times8$ choices include both hands and the four double-Q4 fills.
Of 1,152 choices, 1,140 cover radius-$1/4000$ disks at all four
joints in the same packing. The other 12 overlap.

The first ray checks leave 420 packings, grouped by unit filler
Q3D, Q5D, Q5R in counts 144, 144, 132. The five other unit choices
all force 18° or 36° on ray 15, with the exact two-corner seam
equalities checked separately. Every surviving choice has a 72°
gap from ray 3 to ray 7 at $X=z^{19}+z^3$. The two compulsory Q4
hands at $X$ yield 588 overlaps and 252 seven-face packings, the
latter with an additional radius-$1/4000$ disk at $X$. Every
seven-face case leaves an 18° or 36° wedge. The two sectors
that force each terminal gap already rule out an arbitrary plane
extension, independent of the choices at $B$ and $G$.

Restart from the [exact star, positive poses, terminal table and finite
period scope](research/searches/row-three-changed-angle-q2-star.md)
and [standalone native replay](research/reviews/row-three-changed-angle-q2-star-check.py).
The bounded screen of six fixed inventories checks 25,654 bases
from opposing side endpoint alignments and finds zero exact area
matches. This resolves whether the locked full-seam triple can
extend at the sample. The changed-angle equality, reverse shortened
contact, and other stars remain outside the allocation. Slot 016
closes at complete obstruction for the prescribed star. The
unrestricted convex-pair problem remains open.

**Overnight stop.** The 1–2 December session ended at its scheduled 05:00 Madrid cutoff.

#### Compulsory Q2 star of the changed-angle pair

**Slot 017, scoped exclusion.** At \(t=1,\delta=1/1000\) the
changed-angle pair is untileable. The two cyclic orders, both native
hands and six 108° corners give 48 labeled centered stars. The
independent length-and-angle replay excludes 16 immediately, 28
after one required fill and four after two. The 26 strictly signed
affine comparisons and identically zero ties also certify
\(0<\delta<z^3-z^7-1\) on \(t=1\). A tiling containing \(Q\) must
have one of these stars. A \(P\)-only tiling cannot complete a 108°
corner using 108° and 180° sectors.

At the sample, 3,808 labeled packings cover the center and three
first joints with radius-\(1/4000\) disks. Of these, 1,128 pass
the first angular frontier check. Two surviving pentagon labels
give the same physical incidence with the old unit seam shortened
to \(1-\delta\). It replaces the 144° tip with two successive 72°
tips. The second Q4 has flank 1 or \(c<b\) against \(b\), leaving
36°. The 2,256 compulsory continuations give 1,176 overlaps and
1,080 labeled seven-face packings with a fifth disk and a terminal
angular obstruction. The fixed-inventory period screen has zero
exact area matches among 75,632 bases across 18 labeled inventories
(nine geometric inventories). The exclusion rests on the local
flank proof.

Restart from the [exact scope and proof](research/searches/row-three-compulsory-q2.md),
[independent flank replay](research/reviews/row-three-compulsory-q2-flanks.py),
[geometric replay](research/searches/row-three-compulsory-q2.py)
and [exact representative poses](research/certificates/row-three-compulsory-q2-poses.json).
There is no surviving frontier in this allocation. The changed-angle
equality at \(\delta=0\) remains outside the certificate, with its
merged-tip star the next discriminator if allocated. The upper
endpoint of the comparison interval is also open. Slot 017 closes
at complete exclusion of the sample. The unrestricted problem
remains open.


#### Row-three changed-angle flank equality

**Slot 018, positive checkpoint.** At \(t=1,\delta=1/1000\), replacing
\(Q[3]=1\) by \(Q[3]=g\) with exact reclosure makes the former
\(36^\circ\) loss at \(Y\) a \(108^\circ\) gap. The short pentagon
edge from \(G\) to \(Y\) has displacement \((1-\delta)z\).
Its two endpoint labels denote one and the same pentagon, which
closes both gaps in the same packing. The simultaneous labeled
enumeration gives 576 eight-tile packings with seven covered disks.
Of these, 288 pass the angle test at every vertex, representing
21 geometric packings. The independent length-and-angle recursion
eliminates 46 of 48 compulsory labeled \(Q_2\) seeds through depth
four. The two labels left denote the same geometric seed. Further
growth and a bounded period attack are in progress within this slot.

[Exact native replay](research/searches/row-three-flank-equality.py) ·
[Poses](research/certificates/row-three-flank-equality.json) ·
[Independent recursion](research/reviews/row-three-flank-equality-recursion.py)

**Slot 018 closure, verified periodic escape.** The most constrained
next joint on the retained path is the (72^circ) gap starting on
ray 12. Both hands pack and only (Q_4R@12) passes the subsequent
angular test. Four growth rounds reach a twelve-tile patch with
twelve covered disks. Its fixed-inventory endpoint-alignment screen
has zero area matches among 20,910 bases.

The nearby compulsory (Q_2) clusters give a different inventory.
Fold their four rigid-motion copies using the translation of
(Q_5D@15) and the square of the half-turn composed with the
reflected partner. This gives a cell of four (P) and four (Q).
Its area equals the lattice covolume and the independent verifier
checks all 48 ordered potentially meeting translates. The planar
lift contains every prescribed cluster face and independently
certifies the seven closed disks. Thus the equality escapes the old
angular obstruction and admits a doubly periodic tiling at the
locked metric. The period is the stopping test for this allocation.

Restart from the [exact cell construction](research/counterexamples/row-three-flank-equality-cell.md),
[periods and representatives](research/certificates/row-three-flank-equality-cell.json),
and [independent replay](research/reviews/row-three-flank-equality-cell-check.py).
The result closes the sampled flank-equality candidate. The original
changed-word equality, reversal, and free-(t) corner were deferred.
The unrestricted problem remains open.


#### Reversed row-three flank with (Q[3]=1)

**Slot 019 decision.** At (t=1, delta=-1/1000), reversing the
flank order creates the (72^circ) opening at (Y=X+gz^7).
The exact five-face seed packs and covers radius-(1/4000) disks at
(0,U,X). Closing (B,G,Z=U+cz^3) simultaneously gives 245 distinct
eight-face packings with six covered disks. The angular check at all
vertices leaves 63, in nine groups of seven. Every one retains
the opening from ray 7 to 11 at (Y).

Both compulsory (Q_4) hands at (Y) strictly overlap the central
(Q_2D@5). On ray 7 both overrun (X+z^7), where the earlier
(Q_4) corner leaves (36^circ) against the filler edge.
On ray 11 the direct hand ends before (G) with a (36^circ)
gap, while the reflected hand overruns (G) and overlaps the
central hexagon there. Thus the reversed joint fails despite the
simultaneous positive companion closures.

The independent conservative recursion, retaining every possible
straight-sector slide, eliminates 40, six, zero and two of the
48 labeled (Q_2) stars at depths zero through three. The two
late labels represent the same star. A pentagon-only tiling cannot
complete a (108^circ) corner. This excludes the whole sample pair,
and 25 exact signed affine comparisons certify the same exclusion
for (lambda<delta<0), with
(lambda=-4z^7+4z^6+z^5-4z^4+2z^3+2z-3) and
(z=exp(pi i/10)). Thus no admissible extension reaches a period
test. The sign chamber endpoints and more negative metrics are
outside this certificate. The unrestricted problem remains open.

Restart from the [scoped proof and replay](research/searches/row-three-reversed-flank.md),
[exact poses and strict overlap witnesses](research/certificates/row-three-reversed-flank.json),
and [independent flank recursion](research/reviews/row-three-reversed-flank-recursion.py).
The first lost contact is the compulsory (Y) fill. The exact
companion-closure representative remains in the certificate.


#### Asymmetric pentagon against the exceptional unit-flank hexagon

**Slot 020, sample excluded.** The exceptional \(t=1,c=1\) parent
cell replays with exact area and 56 meeting-translate checks. Keeping
that hexagon fixed and setting \(t=1001/1000\) preserves the full
contacts at \(B=bz^{14}\) and \(G=gz^5\), and leaves a \(72^\circ\)
gap at \(U=z^{19}\). Both native \(Q_4\) hands pack there. Their
unit flank on ray 15 overruns the shorter \(Q_0R\) flank and forces
an \(18^\circ\) vacancy from ray 14 at \(A=U+bz^{15}\).

The independent directed-length census retains every straight-sector
slide. It eliminates 46 of 48 labeled compulsory \(Q_2\) stars at the
first endpoints and rejects the remaining \(P_2R\) and \(P_3D\) centers
at the same compulsory \(U\) fill. The pentagon-only vertex equation
has no solution. Across these two centers and the two \(U\) hands,
all 576 labeled simultaneous six-tile packings at \(B,G,U\) cover
four radius-\(1/4000\) disks. Eight explicit seven-tile extensions
also close the overrun endpoint with a fifth disk. The \(18^\circ\)
gap persists and the extensions add a \(36^\circ\) gap. The angular
obstruction closes this exact sample before the period test.

Restart from the [exact metric, poses and scoped proof](research/searches/row-three-exceptional-asymmetry.md),
[geometric replay](research/searches/row-three-exceptional-asymmetry.py)
and [independent 48-star replay](research/reviews/row-three-exceptional-asymmetry-flanks.py).
No frontier survives within the locked allocation. Other asymmetric
metrics require a separate decision and the unrestricted convex-pair
problem remains unresolved.


#### Changed row-three hexagon tip and compulsory Q5 flank

**Slot 021, sample excluded.** For the new angle word \((8,6,6,7,4,9)\)
and locked \(t=1001/1000\), exact closure gives
\(b=-z^7+z^6-z^4+z^3\), \(g=1+b\), with \(0<b<1<g\).
Both polygons have positive lengths and strict support.

Both \(Q_4\) hands at \(U=z^2\) turn the former tip obstruction into
fillable \(72^\circ\) gaps at \(A=U+bz^{18}\) and \(E=tU\).
Placing the two fills together gives eight distinct six-face packings,
each with four radius-\(1/4000\) disks. The old seed's other seam at
\(B=bz^{14}\) has a \(90^\circ\) gap. Both hands at \(U\) also lose
at their remote ends, with widths \(18^\circ\) and \(54^\circ\).

Every normalized \(Q_5\) star needs \(Q_4,Q_3\) in one of two orders.
In all eight labeled stars, the host's forward flank \(b\) ends at
\(Q_0\) strictly inside the opposing length-1 or length-\(g\) edge.
The resulting \(36^\circ\) gap excludes a tiling with \(Q\), with all
straight edge sectors allowed. The pentagon-only vertex equation
excludes omission of \(Q\). The sample has no surviving frontier and
no period test is reached. Changing pentagon lengths alone cannot
remove this flank obstruction. Reopening this mechanism requires a
changed compulsory complement or reversal/equality of the short-flank
comparison. No second branch was started.

Restart from the [exact metric, poses and endpoint table](research/searches/row-three-changed-tip.md),
[geometric replay](research/searches/row-three-changed-tip-patch.py)
and [independent directed-flank replay](research/reviews/row-three-changed-tip-q5-flanks.py).
The unrestricted convex-pair problem remains unresolved.

#### Mixed-angle pentagon at the redesigned compulsory Q5 center

**Slot 022 working checkpoint.** At the locked metric, exact reclosure
gives positive edge lengths and strict support for both shapes. For
the prescribed three-hexagon center the first endpoints are
\(1,\ z^9/2,\ z^{13}\), with gaps \((14,6),(3,7),(10,7)\) in
(start, width) units. The overhang on ray zero is \(1/1000\).
\(P_2D@14\) at 1 matches both flanks. Every pair of seven-unit
fillers at the tied ends extends this to a six-tile packing that covers
four radius-\(1/4000\) disks and passes all exposed angular checks.
The reverse pentagon hand leaves a width-2 gap.

All 56 normalized labeled compulsory stars were checked. Ten pass
the first angular checks, including four with the new 5+6 complement.
The [exact geometry replay](research/searches/mixed-angle-q5-center.py)
and [directed-length cross-check](research/reviews/mixed-angle-q5-flanks.py)
retain the state. Growth and the competing period check are in progress.

**Slot 022 closure, locked sample excluded.** Two exact replays
eliminate the 56 compulsory Q5 stars in counts 46, 18, 6, 6, and 4
at depths zero through four. Every eliminated branch has an
impossible sector, and every expansion leaves straight-sector
alternatives elsewhere open. In the four new 5+6 or 6+5 survivors,
the first Q4 fill overruns P4 because \(0<v-e<1/2\). Both hands
force a width-3 gap. The redesigned angular budget therefore
permits the observed local cluster but fails to buy extension at
this metric.

The two deepest six-tile packings each still cover four closed
disks. Their four forced children all fail. The bounded period
attack on these two packings and the 16 simultaneous tied-end
fills tests 362 repeated-motion bases. Zero satisfy the exact
area condition. The sample exclusion rests on the local angular
proof. For P-only, a width-6 corner needs two width-7 neighbors.
At P1 the width-7 neighbor overruns the short edge \(e\) and
leaves an unavailable width-4 sector at P2.

The [scoped proof and replay](research/searches/mixed-angle-q5-center.md),
[exact poses and terminal gaps](research/certificates/mixed-angle-q5-center.json),
and [independent audit](research/reviews/mixed-angle-q5-center-review.md)
preserve the restart state. No frontier survives. A future review
of this mechanism would need a changed first-endpoint comparison
or a changed forced complement. No second allocation was started.
The unrestricted convex-pair problem remains unresolved.

#### Equal pentagon flanks at the mixed-angle Q5 center

**Slot 023 working checkpoint.** At the locked e=1/4 sample,
exact closure gives positive strict convexity. In the prescribed
Q5D/Q4D/Q3R star put P4D at C=z^13, P0D at D=C+a z^10, and
fill the matched endpoint E=D+a z^15. Its sector is (12,7).
All four native handed fillers at E admit simultaneous packings
with the original joints at 1 and z^9/2. For each of the four
fillers, all 40 labeled eight-face packings cover six closed
radius-1/4000 disks and eight pass the angular checks at all
exposed vertices. The old width-3 endpoint loss is removed.

Independent directed-length recursion excludes all 56 compulsory
Q5 stars at depths zero, one and two in counts 44, 10 and 2.
Geometric recursion corroborates exclusion, reaching two
six-face intermediate packings and no frontier after four fills.
The geometry of the companion-joint obstruction and the bounded
period screen of the enlarged positive patches are being checked.

**Slot 023 closure, fixed sample excluded.** The 32 angularly
viable eight-face patches use P1R or P2D at A=1. Each has a
five-unit opening on the ray-14 side of A. Both P0 hands there
give 64 nine-face packings with seven covered disks, each with
an impossible sector. For P1R the new P0 overruns the Q5 flank
because \(1/2-a<a\), leaving one unit. For P2D it overruns P4
because \(u<a\), leaving three units. The seam at E is therefore
repaired locally, while the independent companion joint fails.
Changing one of those directed comparisons, or changing the
compulsory angular complement at A, is the concrete discriminator
for any later redesign. This turn tested only \(e=1/4\).

The directed check eliminated all 56 stars, including the other
5+6 survivor, with every straight-sector alternative retained.
The geometric search also has no frontier. The length-independent
P-only corner count excludes omission of Q. The bounded attack
on the 32 eight-face and two deepest six-face patches rejects
all 1,544 repeated-motion lattice-basis trials and all 326
full-patch straight-strip trials by exact area. The separate
replay agrees on both counts. No candidate survives this metric.

Restart from the [exact metric and endpoint tables](research/searches/mixed-angle-matched-pentagon-flank.md),
[geometric certificate](research/certificates/mixed-angle-matched-pentagon-flank.json),
and [replay audit](research/reviews/mixed-angle-matched-pentagon-flank-review.md).
The allocation stopping test is met. The unrestricted problem
remains unresolved.

#### Quarter-side equality at the mixed-angle Q5 center

**Slot 024 working checkpoint.** For shared side \(b=1/4\), exact
closure of \(P=(a,e,b,a,a)\) and \(Q=(x,y,1,1,b,1+e)\) gives
positive lengths and strict supports. At the prescribed star, eight
of the sixteen simultaneous \((B,E)\) choices pack and pass all
exposed-angle checks. At \(W=1+bz^{14}\), both hands of \(P_0\)
pack and close a seventh disk. At the tied endpoint
\(S=W+az^{13}\), the reflected hand leaves three units. The direct
hand leaves four units and both hands of its actual \(Q_4\) fill
pack and close an eighth disk. Their far ends expose one unit at
\(S+bz^{13}\) or \(S+bz^{17}\), respectively. The other tied
endpoint \(T=W+az^{18}\) admits 64 angle-eligible ten-face
packings with eight covered disks. Closing \(S\) and \(T\)
together gives 136 eleven-face packings with nine disks and an
impossible exposed sector in every case.

All 56 normalized compulsory stars fail in a separate directed
endpoint replay. Geometric growth also exhausted its roots by four
additions, preserving any straight-sector alternatives until a
finite compulsory move ruled the branch out. The bounded attack on
the 82 specified angle-eligible patches and the certificate checks
are in progress. Restart from the
[geometric experiment](research/searches/mixed-angle-quarter-side-two-seams.py)
and [directed-length and support replay](research/reviews/mixed-angle-quarter-side-two-seams-check.py).

**Slot 024 closure, fixed quarter-side sample excluded.** The
length equality is at \(T\), and the opposite endpoint \(S\) lies
inside the continuing flank. This resolves whether the old overrun
was the only obstruction. It was sufficient to create a new covered
joint at \(T\) in the same patch as \(E\), while the other endpoint
still forces a forbidden sector after every compulsory continuation.
The directed first-loss counts are 39, 15, 1, 1, and the geometric
recursion also gives an empty frontier. The length-independent P-only
corner count excludes omission of Q. The finite repeated-motion attack
on 82 specified patches rejects 17,613 vector pairs and 1,606
straight-strip trials by exact area. No period candidate reaches the
meeting-translate stage.

Restart from the [exact metric and replay](research/searches/mixed-angle-quarter-side-two-seams.md),
[poses, disks and forced gaps](research/certificates/mixed-angle-quarter-side-two-seams.json),
and [audit](research/reviews/mixed-angle-quarter-side-two-seams-review.md).
No frontier survives at this metric. A successor in this mechanism
would need to change the continuing ray-13 flank comparison or its
compulsory angular complement. This allocation leaves other metrics
and the different two-host incidence deferred. The unrestricted
convex-pair problem remains unresolved.

#### Changed-angle two-host pentagon/heptagon packing

**Slot 025 checkpoint.** Exact reconstruction matches each ordered vertex
of the seven-tile 90°/165° restart, the numbered sites and the two
filler isometries. With Q=(6,7,11,5,11,11,9), the reflected P0 and Q0
caps each close sites 1, 2 and 5 in an exact simultaneous packing.
The first samples have forbidden exposed sectors. The next experiment
enforces directed length comparisons at shared rays before solving.
A completion of the width-9 gap at site 3 spends two of the available
5/7/9 corners at a star without an 11, whether the gap is filled by
9 or by 4 and 5. The equal charge count therefore excludes this seed
from every rank-two periodic tiling. Its zero-density version leaves
isolated or line-supported defects undecided.

**Slot 025 closure, fixed incidence excluded for every positive metric.**
The far-cap collision was reparable in both reflected hands in a
geometric packing, and four exact nine-tile samples also cover site 3.
All seven retained samples have forbidden exposed gaps. Both direct
hands collide with tile 1 for all metrics. The reflected Q0 hand
either collides with tile 1 or leaves a three-unit opening. The
reflected P0 hand survives this particular comparison, and the branch
then closes at site 3 independently of that hand or of the metric.

Site 3 has width 9 with a width-11 tip at the far end of each boundary
flank. The complete fills (9), (4,5), and (5,4) each force an opposed
11/11 flank, giving one unit at a strict overhang or two units at
equality. This proves exclusion already for the five-tile incidence,
with unrestricted contacts. The saturation count also excludes
Q-only tilings and any rank-two periodic occurrence of the seed,
while zero areal defect density alone leaves isolated and line
defects open. On the two selected exact metrics, the bounded attack
found no cell among the three prescribed star words, the patch
subsets, endpoint-anchored two-tile motifs, repeated-motion bases or
straight-strip shifts.

There is no frontier for this incidence. A future review would need
a new site-3 boundary tip or a changed angular completion. No second
allocation was started. Restart at the [exact experiment and proof
scope](research/searches/two-host-changed-angle.md), [seven
certified packings](research/certificates/two-host-changed-angle.json)
and [independent replay](research/reviews/two-host-changed-angle-review.md).
The unrestricted convex-pair problem remains unresolved.

#### Charge-saturated Q6 corona of the changed pair

**Slot 026 checkpoint.** All 32 normalized stars fail an outer
seam completion at each of metrics 6 and 3, with the full 12-sector
alphabet. Free native closure with the host equations removed
produced a seven-face simultaneous collar with four buried disks.
Its next joint (tile 1 P4) requires a P2. The reflected hand
forces an 11/11 flank, and the direct hand requires q3=p3+p1.
On that tie there is an exact eight-face packing with five
buried disks and no angularly forbidden exterior fan. Native
closure and the selected comparisons plus the tie leave one
scale degree of freedom. At tile 1 P0 the width-6 sector on
ray 20 has four native fills, all overlapping. This closes the
selected labeled comparison branch. Other free collars, including
the other comparison regions at the same root, remain open.
The finite period attacks at the two free samples found no cell.
The Table 2 filter detects a reflected Type 2 P-only gate,
p1=p3, at both free samples. No exact P-only cell was constructed.
The defect count supplies large saturated disks and only guarantees
a saturated limit, with P-only limits handled separately.

Restart at the [exact experiment](research/searches/changed-angle-q6-corona.md),
[free root comparisons](research/certificates/changed-angle-q6-free-roots.json),
[collar and selected outgoing equalities](research/certificates/changed-angle-q6-free-collar.json),
[tied eight-face packing](research/certificates/changed-angle-q6-tied-collar.json),
and [algebraic-real replay](research/reviews/changed-angle-q6-corona-check.sage).
The allocation leaves the unrestricted problem unresolved.

**Slot 027 checkpoint, doubly saturated off-locus collar found.** With
both corner inventories imposed, the saved eight-face core fails at tile
1 P0: the existing (6,12) sectors leave only (6), and (6,6,12) is
charge-positive. The new free-metric search retained 20 of the 44 saved
root regions and obtained 45 exact simultaneous collars outside all three
P-only loci. At the prescribed root (0,1,2,-1,+1) with all three ties,
eight labeled comparison combinations yielded such packings. The first
six-face collar closes a fifth joint by adding direct Q3 with rotation
13 on a ray-2 gap of width 5 against (8,11). The new seven-face patch
passes every exposed two-charge test. The reflected Q3 is also a packing
but exposes two forbidden sectors. One-joint growth at the retained
samples produced 15 angle-eligible extensions, each with five buried
disks. The finite mixed-cell, repeated-motion and strip attacks on the
first three extensions found no exact period. Independent reconstruction
and the exact handoff are in progress.

The restart objects are the [simultaneous comparison and collar
certificate](research/certificates/changed-angle-q6-double-charge.json)
and the [one-joint extension and period
certificate](research/certificates/changed-angle-q6-double-charge-growth.json).

**Slot 027 closure, scoped pass.** The independent algebraic-real
replay agrees on the two charges, all 377 labeled comparison
decisions, the old tile 1 P0 obstruction, the 45 initial packings,
and the 15 one-joint extensions. Eight extensions have five buried
disks and seven have six. In entry 4 of the prescribed root, direct
Q4 at rotation 13 simultaneously closes (6,7,11) at tile 1 P0 and
(5,8,11) at tile 1 P4. Its two anchored placements agree by the
retained tie q3=p4. This resolves whether the new inventory filter
still permits a joint extension off all three P-only loci.

Use entry 4 of the
[growth certificate](research/certificates/changed-angle-q6-double-charge-growth.json)
as the restart. Tile 2 Q4 and tile 4 P0 share an exposed (11,6)
joint with gap (ray 8, width 7). Continuing at that joint and closing
the remaining exposed fans at a common metric are open. The finite
period attacks at seeds 0, 1 and 4 leave general rank-one periods and
larger cells open. The [experiment notes](research/searches/changed-angle-q6-double-charge.md)
give exact replay and scope. No second mechanism was started.

The independent charge, comparison and geometry replay completed.
The separate optional period replay had yet to finish at checkpoint.
The main exact finite period run completed.

**Slot 028 checkpoint, adjacent interior pair.** Exact support tests at
growth seed 4 certify the five sides of tile 1. Of the four initial
width-7 poses, reflected P1 at rotation 20 is the only one with
every exposed star admitting a doubly saturated angular completion.
Direct Q6 at rotation 12 closes the nearby (4,11) joint and is the
same copy as the direct Q5 fill at (4 P1, 7 P0). Its side with tile 4
covers the last open side of that pentagon, which shares its entire
P3 side with tile 1 P3. Full contact replay and the finite repeated
motion and strip attack are in progress.

**Slot 028 closure, scoped pass.** At the seed-4 metric, reflected
P1 and direct Q6 produce a verified nine-face packing with two
adjacent whole interior pentagons, tiles 1 and 4. Every interval of
each boundary has an opposite support, and at every subdivision
endpoint a complete fan covers a disk. Their P3 sides coincide in
full. The two anchors for the last heptagon are linked by q5=p1.
The other end of its Q6 side ties at tile 6 Q1 by q6=q1. The
independent algebraic-real audit reconstructed all four initial
poses and all 18 outgoing trials, including collisions, exposed
stars and contact subdivisions. This resolves whether the off-locus
corona can enclose a second tile at its unchanged metric.

The finite attack on the nine-face patch tests 144 relative poses,
511 face subsets, 78 repeated-motion bases and 13 folded straight
bands. No cell is found in that domain. No slides occur in the
three completed joint enumerations. Plane extension and general
periods remain open. Restart from the
[exact nine-face patch](research/certificates/changed-angle-q6-adjacent-interiors.json)
at tile 6 Q1 = tile 8 Q0, with (6,7) and a width-11 opening on
ray 1. See the [experiment and replay](research/searches/changed-angle-q6-adjacent-interiors.md)
and [independent verifier](research/reviews/changed-angle-q6-adjacent-interiors-check.sage).
No second allocation was started.

The independent replay also verified all 78 repeated-motion area
tests and 13 band area tests, and confirmed the 23 balanced subsets.

**Slot 029 checkpoint, directed P3 repeat.** The seed-4 half-turn mate
and the reflected P3 at the ray-1 width-11 opening both give ten-face
packings with all exposed fans admitting doubly saturated completions.
All six heptagon poses give forbidden outgoing fans. The two full P3
mates across tile 7 both overlap fixed tile 8, including tile 4+v.
The bare dimer copies at step v pack, but two neighboring width-11
fans each select the same pose of direct Q4 translated by v; those
heptagons overlap. An initial enumeration finds the same unique fill
even with the unsaturated angle alphabet. The finite proof domain,
quotient boundary check and independent replay are being hardened in
[the directed-repeat search](research/searches/changed-angle-q6-directed-repeat.sage).

**Slot 029 closure, exact scoped obstruction.** Put (D=(P_1,P_4))
and (v=P_7[0]-P_1[0]) at the saved seed-4 metric. The six
pentagons in (D-v,D,D+v) pack. At (P_1[0]) and its translate
by (v), the (6,7) fan leaves ray 3 with width 11. Both hands
and all five unrestricted angle words give 40 native trials per
anchor, with no side-interior contribution possible in the
opening. Each anchor forces direct Q4 at rotation 13. The two
copies are (P_6) and (P_6+v), and exact clipping gives a
point strictly inside both. This excludes the three-dimer
configuration in any seed-4 tiling, independently of saturation
or translation symmetry.

The direct half-turn mate and reflected P3 both preserve the
certified interiors of 1 and 4 and pass all doubly saturated
fan tests. Neither permits either full P3 mate at tile 7
(blocked by tile 8) or at tile 3 (blocked by tile 0). The
projection bounds are 5 for the full motifs and 2 for the
bare dimer. After eliminating identical faces, the original
motif has 12 positive-area overlaps at step (v). The bare
chain packs and has two three-edge exposed quotient cycles,
with windings −1 and +1 and no bounded holes. No tested single
bank mate matches under translation, reflection or glide with
linear part preserving the (v)-axis. The local forced clash
also rules out using staggered pieces to complete that chain.

The [replay notes](research/searches/changed-angle-q6-directed-repeat.md),
[exact certificate](research/certificates/changed-angle-q6-directed-repeat.json)
and [independent clipping verifier](research/reviews/changed-angle-q6-directed-repeat-check.sage)
retain both ten-face completions, every native forcing decision
and the quotient comparison. Both exact commands completed.
The obstruction is specific to the tested displacement and
dimer placement. Either ten-face packing is available for
future work with a changed repeat premise. Other contacts,
plane tilability and general periods remain open. No second
allocation was started.

**Slot 030 checkpoint, transverse P4 tips.** Exact algebraic-real
clipping finds all four paired P2 hand choices pack against each of
the nine-face parent and the two ten-face seam fills. At the saved
metric both hands already leave an unrestricted width-1 gap at each
host P3. A reflected P2 also leaves a width-5 gap at its P1 against
a heptagon side, allowed by ordinary angles and excluded by charge.
Testing the opposite endpoint of each shared ray will determine
whether the geometric obstruction requires these sample comparisons.

**Slot 030 closure, intrinsic transverse obstruction.** Tile 3 P4
against tile 0 Q4 and tile 7 P4 against tile 8 Q4 have an (8,12)
fan. Both native P2 hands pack at either tip, singly and in all four
pairs, against each of the three parents. At the saved metric both
hands leave width 1 at each host P3. At the other contact the direct
hand leaves another width-1 gap, while the reflected hand leaves
an ordinary width-5 completion that fails only the charge filter.

The mechanism is independent of the metric comparisons. The new
P3 flank must face either the host P3 flank or the heptagon Q4
flank. Each pairing has width 11 at both far tips. Reversing the
length order moves the width-1 gap to the opposite end, and a tie
leaves width 2. Twelve verified metrics realize all three signs
of each tested comparison individually with the same nine-face
contact incidences. The hostile review also excludes the cases
where the parent Q4 overhang vanishes or reverses. Thus the
two-face aligned P0/Q5 incidence is dead for this native pair,
including all seed-4 parents and both ten-face completions. No
slide can fill a decisive gap. Slides in other outgoing fans
remain unexamined and cannot affect the obstruction.

The targeted period attack on the paired packings completed
6,206 basis tests and 226 straight-band tests involving newly
available native motions. None passes area equality. This is a
finite domain, and plane tilability of the pair remains open.
The [replay notes](research/searches/changed-angle-q6-transverse-tips.md),
[exact tip certificate](research/certificates/changed-angle-q6-transverse-tips.json),
[metric witnesses](research/certificates/changed-angle-q6-transverse-metric.json),
[algebraic-real replay](research/reviews/changed-angle-q6-transverse-tips-check.sage)
and [hostile review](research/reviews/slot-030-q6-transverse-contact-hostile.md)
record the decision and the two minimal directed contacts.

For a new allocation, the hostile review identifies growth seed 15,
child 0, which lacks this aligned P0/Q5 contact. The exact restart
candidate is tile 0 Q4 = tile 3 Q6 there, widths (11,9) with gap
(ray 1, width 4), in
[the growth certificate](research/certificates/changed-angle-q6-double-charge-growth.json).
Its P2 far endpoints remain to be tested. No second allocation
was started.

#### Tied endpoints of the seed-15 Q4/Q6 joint

**Slot 031 checkpoint.** Both P2 hands pack against all seven faces.
The reflected P2 leaves a width-1 sector at its P3 against the
interior of tile 3 side 5. For the direct hand, exact ties put P3 at
tile 0 Q3 and P1 at tile 3 Q5. Ordinary endpoint words are
((4,4),(8)) on ray 18 and ((6)) on ray 0, with no slide or
charge exclusions. Five of six first-endpoint placements expose a
width-1 sector at tile 0 Q2. Both reflected second-endpoint
placements expose a width-1 sector at tile 3 Q4. The two ten-face
survivors end in direct P4 at rotation 0 and either direct P0 or
direct Q0 at rotation 0. Tile 7 has complete support on sides 0–3.
Its whole side 4 is exposed between tile 8 P3 and tile 9 corner 1.
The [exact replay](research/searches/changed-angle-q6-seed15-collar.sage)
and [certificate](research/certificates/changed-angle-q6-seed15-collar.json)
retain both packings. The next test is to close that exposed side.

**Seed-15 incidence recheck.** The ten-face P0 finish recreates slot
030's forbidden alignment between tile 9 P0 and tile 3 Q5.
The Q0 finish avoids it. From that finish, adding direct Q3
at rotation 12 on tile 7 P4 closes all five sides of tile 7,
with full disks at each corner. The 11-face packing folds to an
eight-representative translational cell in the exact search.
Independent torus clipping and area verification are in progress.

**Slot 031 closure, collar and periodic escape.** The Q0 completion
encloses tile 7 with the direct Q3 cap at rotation 12 on tile 7 P4.
In native side order its opposing supports are ((9,0),(3,5),(0,3),
(8,3),(10,2)). Independent algebraic-real clipping verifies both
P2 hands, all 24 endpoint products, the five boundary disks of the
enclosed tile, and absence of the slot-030 incidence in the
eleven-face patch. The ordinary and charge-filtered classes at the
compulsory joints coincide.

The two ten-face motions supplied 181 basis and 26 band tests in
total with no cell in that bounded domain. The first basis tested
for the eleven-face patch gives an exact translational torus
with four pentagons and four heptagons. Its two basis vectors are
differences of offsets of native half-turns. The independent replay
verifies the eight source classes, area 1 in lattice coordinates
and 113 zero-area intersection clips. The saved metric is retired
as an aperiodicity candidate. Plane tilability at this metric follows
from the cell. The general target remains unresolved.

The exact restart is the eleven-face Q0 collar and its cell in the
[certificate](research/certificates/changed-angle-q6-seed15-collar.json).
The [replay notes](research/searches/changed-angle-q6-seed15-collar.md),
[periodic witness](research/counterexamples/changed-angle-q6-seed15-periodic-cell.md)
and [falsification review](research/reviews/slot-031-q6-seed15-collar-hostile.md)
record both the enclosure and the failure of forced aperiodicity.
For a future allocation, the question is whether varying the length
ties or changing the torus incidence preserves a positive collar
with a genuinely different periodicity outcome. The sampled result
does not classify neighboring metrics. No second branch was started.

#### Seed-37 Q3/Q2 joint outside the seed-15 period family

**Slot 032 checkpoint.** At seed 37, child 0, all six unrestricted
fills of tile 5 Q3 = tile 6 Q2 pack. Five leave a width-1 gap on
ray 1. The reflected P4 at rotation 19 survives with exact ties
p3 = q1 and p4 = q3. Three of the four width-6 endpoint poses
and both pentagon width-7 poses give six ten-face packings after
checking ordinary angles.

The exact search found a thirteen-face packing with all five
sides of tile 7 opposed and full disks at the cut points.
Its five supporting sides are ((9,0),(10,1),(8,0),(6,1),(5,3)).
The bounded motion search supplied 68 shifts, 2,278 lattice bases
and 68 straight bands. No verified cell was found. The
[certificate](research/certificates/changed-angle-q6-seed37-joint.json)
and [search](research/searches/changed-angle-q6-seed37-joint.sage)
retain the placement sequence, comparisons and trace. Independent
enclosure and period checks are in progress. The enclosure includes
positive charge, so its status in the doubly saturated subclass
must be tracked separately from the geometry.

**Slot 032 closure.** The independent algebraic-real replay confirmed
all six joint poses, all sixteen endpoint products and the enclosing
thirteen-face packing. At the saved order q1 = p3 < p4 = q3 < p2 < p1
each lost pose has a two-face width-1 conflict on ray 1. The split
poses on ray 21 have gaps 1, 10, 2 and 1 in the order (++),(+−),(−+),
(−−). The reflected P4 avoids the two flank obstructions whenever
p3 ≥ q1 and p4 ≤ q3, with equality giving the saved width-6 and width-7
endpoint fans.

Restart at the six ten-face endpoint survivors in the certificate.
The one that encloses tile 7 uses reflected P0 at rotation 18 and
reflected P1 at rotation 7. Its exposed interval is all of tile 7
side 1. The (4,7) fill at tile 7 P1 covers that side, and the direct
P0 cap at tile 7 P2 closes the last disk. Both corners finish with
widths (4,6,7,7), so this collar is excluded in a doubly saturated
or doubly periodic tiling. The rejection is conditional for arbitrary
tilings. The independently repeated period attack verified that all
30 inventory-compatible bases fail folded area and all 68 bands
fail band area. The metric remains unclassified. If a later allocation
requires a saturated enclosure, the retained ten-face survivor at
certificate index 3 has only the ordinary width-11 singleton under
double saturation at tile 7 P1. Its continuation is a separate open
question. The present search stopped at the first physical closure.

The [hostile review](research/reviews/slot-032-q6-seed37-joint-hostile.md)
and [independent verifier](research/reviews/changed-angle-q6-seed37-joint-check.sage)
record the exact comparison scope, placement sequence and period
domain. The Q5 repair and two-host redesign remain held. No second
allocation was started.

#### Strict pentagon side subdivision outside the seed-37 torus locus

**Slot 033 closure.** The [four-equality torus review](research/reviews/slot-032-q6-seed37-four-equality-torus-hostile.md)
retires seed 37's full four-equality locus, including the ten-face
restart retained in the previous checkpoint. Its periodic tiling
supersedes the provisional metric status recorded there.

At growth seed 34, child 1, all six ordinary fills of the strict cut
tile 5 P2 inside tile 2 side 3 pack against the seven-face parent.
Each split leaves a width-1 or width-2 gap at tile 5 P3, as does
direct P4. Reflected P4 at rotation 19 is the sole ordinary survivor.
It supports both parts of side 3 with tile 5 side 1 and tile 7 side 3
and gives a full disk at the cut. Its width-6 opening at tile 7 P0
fails double charge only. The ordinary continuation is settled by
the opposite endpoint.

The first exposed interval is all of tile 2 side 4 from tile 2 P4
to tile 2 P0, with endpoint openings (ray 13, width 4) and (ray 14,
width 11). The width-4 endpoint forces one of two P2 caps. Each
passes tile 2 P0 = tile 4 P1 along ray 13 because its flank length
is p2 or p1 and p4 < p2 < p1. At that corner the cap half-plane and
tile 4 share the open sector from ray 13 to ray 14. Both cap overlaps
were independently verified by exact clipping, so every continuation
of the parent fails under ordinary angles. The ties at the two cap
lengths give, respectively, a full disk and a width-4 gap at tile 4
P1. Neither compulsory joint at the saved metric leaves a slide.

The [certificate](research/certificates/changed-angle-q6-seed34-subdivision.json)
retains the exact eight-face survivor and both cap failures.
The [search](research/searches/changed-angle-q6-seed34-subdivision.sage)
and [independent verifier](research/reviews/changed-angle-q6-seed34-subdivision-check.sage)
completed. All 300 tested bases and 25 straight bands from that
survivor fail the required area comparisons. This finite domain
gives no metric-wide decision. The [hostile review](research/reviews/slot-033-q6-seed34-strict-subdivision-hostile.md)
gives the native comparison proof and the equality checks.

There is no live restart at this strict-cut occurrence. A later
allocation revisiting the mechanism needs a different opposite
tile-4 incidence or a changed length order outside the obstruction.
The Q5 repair and two-host redesign remain held. No second
allocation was started.

#### Row 10 whole-edge saturation and the seed-15 period

**Slot 034 checkpoint.** The row-10 length classes include (p_0=q_0).
The unique side P3 forces a swapped direct half-turn mate. The two
direct Q3 caps match (p_2=q_3) and (p_4=q_2). The four-face core
packs. The five lists of oriented whole-edge corner stars have sizes
(2,2,4,1,1). Exactly one of the 16 combinations agrees on the same
neighbors at both ends of all five edges. It gives a six-face packing
enclosing P with support (Q0,Q5,Q3,P3,Q2) in P side order. The
three motion bases and three straight bands from that collar fail area.

The endpoint fixed point reduces 46 rooted stars to 24 and leaves
one star per oriented native corner across both species. Developing
the forced neighbors over the reachable orientations gives an
eight-representative period candidate. The primary exact check passed
determinant area and packing. Independent algebraic-real reconstruction
of the collar and full lattice-image replay are in progress. The
[certificate](research/certificates/changed-angle-q6-row10-collar.json)
retains exact poses, transfers and basis.

**Slot 034 closure, exact row-10 torus.** The independent algebraic-real
replay reproduced the four-face core, the unique six-face collar and
all six finite area failures. From the 24-star fixed point the eight
orientation representatives give a four-P, four-Q cell. With r = √3,
its periods are (1,r) and ((−15+3r)/4,(−3+5r)/4), and the area is
5r−3. All 32 open-box lattice-image clips have zero area, and equality
of areas gives full coverage. The geometry recovers 24 whole-edge
pairs and 16 full vertex links. This settles the first pentagon and
retires the row-10 metric.

The allocation premise about the earlier period was false. Row 10
satisfies p0=q0, p1=q5, p2=q3, p4=q2 and q4=q6. It was explicitly
included in the seed-15 family review. The exact replay confirms the
five family rows 8, 10, 13, 15 and 16. With the verified seed-37
torus, all six rows surviving the slot-033 whole-edge endpoint screen
now have periodic cells. The independent [triple-cut review](research/reviews/slot-034-q6-row10-and-triple-cut-hostile.md)
also settles the ten cut-eligible rows 9, 12, 17–22, 29 and 30.
Each lacks the exact double-length host required by the remaining side cut.
This completes the 45-record classification summarized above.

Exact restart data are the [row-10 certificate](research/certificates/changed-angle-q6-row10-collar.json)
and [search](research/searches/changed-angle-q6-row10-collar.sage).
The [independent replay](research/reviews/changed-angle-q6-row10-collar-check.sage)
and [review](research/reviews/slot-034-q6-row10-collar-hostile.md)
record the finite domains, native pose table, period and corrected scope.
