# Independent review of the four-length hexagon theorem

20 December 2026. **Verdict — valid** under the named reduction and
monohedral dependencies and the stated trust in exact Z3 decisions.

## Claim and assumptions checked

The [lemma](../lemmas/hexall.md) asserts that two genuine convex hexagons
with at least four distinct lengths in their union admit a doubly periodic
tiling whenever they admit any tiling. This allows unmarked tiles, either
hand, arbitrary contacts in the initial tiling and omission of a species.

I checked the use of the [defect-free limit and honeycomb](../lemmas/hexagon-limit-and-periodicity.md)
and [flat development](../lemmas/two-hexagon-global-sft-encoding.md).
The limit may change both the contacts and the species present. The
imported monohedral classification with its periodic constructions
handles every singleton case. In the remaining case even a singleton
field in a shift limit would yield a singleton tiling. Thus disks missing
one species have bounded radius. From any cell there is then a path of
bounded length to the other species. A change of species on this path
supplies a mixed vertex. These bounds imply positive lower densities by
counting the bounded number of lattice sites per such neighborhood.

## Attempts to break the argument

* **Sparse vertices and false local exclusions.** Normalization by the
  count of the first species is safe because this count is of area order.
  Assigning a vertex to any of its cells loses only perimeter-order terms
  both for the corner counts and for the two ends of each edge. Every ray
  incidence, even a repeated one, has its opposite at the other endpoint.
  A zero-frequency link need not disappear. Along the chosen common
  subsequence all zero-frequency links together can contaminate only
  subquadratically many centers at any fixed radius, even with bounded
  enlargement. Each positive-frequency root has quadratically many
  occurrences. This justifies the support clauses separately for each root
  without an ergodicity assumption or simultaneous recurrence of all
  positive links at one center.
* **Reflection and link indexing.** At slot 0 the positive traversal
  exits toward D1, enters that neighbor at slot 4, passes to D0 at
  slot 2 and closes. Thus the cyclic order is origin, D1, D0. Mirroring
  reverses this order and negates all hands. Translation and lattice
  rotation put any chosen first cell and sector in this position, with
  reflection when required. An individual species root can likewise
  choose the desired sector and hand. A reflection preserves the
  unordered near endpoint pair of a ray. Far endpoints exchange the two
  corners on each incident native side.
* **Exceptional word and strip seam.** For 001223 against 000000 the
  unique lengths on sides 2 and 5 permit only the identical index.
  Exchanging the endpoints creates exposed lengths 0 and 2 at the same
  vertex. Neither cyclic word contains this adjacency. Hence the
  matching fixes both endpoints and reverses the hand. The forward
  index and hand both alternate along an entire dual line, and jointly
  fix the cell label once the direction is chosen. Nonparallel primitive
  directions among D0,D1,D2 have determinant ±1, so their lines through
  lattice points cannot pass each other without meeting at a cell.
  All first-species lines therefore have the same direction. Bounded
  gaps to that species force infinitely many lines. Choose an adjacent
  direction as the second basis vector. Two identical phased rows exist
  since only finitely many period-two rows are possible. A triangle spans
  at most one step in each coordinate, so both strip repetition and
  subsequent repetition between equal finite columns preserve all
  constraints, even for width one. The two independent shifts act on
  the developed plane by a free cocompact translation lattice. Equivalently
  the finite quotient by the shifts has circular flat links as below.
* **Angle escape and quotient singularities.** With equal opposite sides
  numbered 0,3, the proposed two-face matching gives vertex triples
  (0,4,5) and (1,2,3) twice apiece, as seen by following successor of
  mate. Either vanishing centered sum gives both. For arbitrary signed
  gluings, the reversed boundary identification takes the initial
  corner of an edge to the terminal corner of its mate. Each corner has
  two neighboring sectors and the cycles of successor of mate are exactly
  the vertex links. This remains true for a seam within one face.
  Equal lengths and angle sums of 2π make each component a compact
  oriented flat surface without boundary. The Euclidean universal cover
  develops each lifted polygon isometrically, with interiors disjoint.
  Every nonidentity deck map is a fixed-point-free direct isometry, hence
  a translation. Cocompactness gives rank two. Disconnected gluings and
  omission of one species therefore cause no problem.

## Finite coverage and checker audit

I read the [verifier](../searches/hexall.py) and the
[producer](../searches/hexall_produce.py) separately. The producer uses
bounded search as a source of witnesses only. I replayed the verifier
and wrote a [second check](hexall.py) for the combinatorial inferences.
Both commands completed with assertions enabled in Python 3.12.16 and
Z3 4.16.0, with no time limit or random sampling.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/hexall.py

1. The second check takes proposed words from the verifier but establishes
   completeness by cardinality. A length class is a bit mask on the
   twelve positions. Sorting its class masks represents an unlabeled
   partition exactly. Expand both dihedral actions and exchange, then
   sum the sizes of distinct orbits. For each k from 4 through 12 the
   sum equals S(12,k) minus the sum of S(6,j) S(6,k−j) over j, with S
   the Stirling numbers of the second kind. The subtracted partitions
   have no shared length and cannot be mixed. This checks 19,861 orbits
   covering 4,083,877 partitions without relying on the restricted-growth
   symmetry reductions for completeness.
2. On each orbit representative the second check enumerates closed
   three-step walks on the length multigraph, allowing repetition.
   It records each ray by two near-to-far native corner pairs, prunes
   by pair reversal and checks the mixed and corner conditions.
   The surviving set equals the exceptional orbit plus precisely the
   [certificate](../certificates/hexall.json). On every certified word
   it compares the ordered link list and the ray and far-ray encodings.
3. Independently merging seam endpoints gives the same vertex triples
   for all 4,091 gluings. For each patch the second check builds explicit
   tables on all 6r² elementary triangles of the two orientations.
   It deletes unsupported domain values, then branches over every
   remaining value of an ambiguous cell until contradiction or a full
   assignment. All 194 radius-two and 45 radius-three exclusions pass.
   The original recursive checker starts a species root with all 24
   choices at D0. Thereafter an incomplete disk with a filled triangle
   always has an adjacent triangle with exactly two assigned cells,
   by edge connectivity of the triangles. Its fallback choice cannot
   overwrite a filled cell.
4. The verifier uses one nonnegative real per link. Grouping by the
   sorted corner triple preserves the positive-weight angle implications
   because weights are nonnegative. It keeps multiplicities in both the
   corner and endpoint balances. Self-opposite rays require only identities.
   The clause for a failed patch permits weight outside its mask or a
   zero-weight link root. Each gluing clause requires at least one of
   its triple sums to fail. All of these are necessary under the
   hypothesized absence of a doubly periodic tiling. Every one of the
   2,496 exact real-linear systems with Boolean combinations returned
   UNSAT. The per-length totals in the lemma agree with both checks.

## Defects, repairs and limits

No defect found and no repair required. I used the cited monohedral
result as imported and trusted Z3 for the final arithmetic decisions.
The second check does not independently certify the solver internals.
I did not regenerate heuristic witnesses or audit historical timeout
reports. Neither affects verification. The result leaves the one- to
three-length regimes and pairs involving a pentagon outside its scope.
It asserts no new realized metric or novelty claim.
