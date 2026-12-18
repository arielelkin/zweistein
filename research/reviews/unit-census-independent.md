# Independent review of the common side length census

18 December 2026. **Verdict valid** for the [periodic alternative](../lemmas/unit-census.md).
The claim concerns convex pentagons and heptagons with all twelve
sides equal and every angle strictly between 90° and 180°. It permits
reflections. It gives an alternative with two independent translations
and leaves the original tiling's symmetry open.

## Coverage checks

* I checked the hypotheses of the [regular](../lemmas/regular-multiple.md),
  [low-rank](../lemmas/unit-planes.md) and
  [high-rank](../lemmas/unit-projection-multiple.md) results at the
  points of use. This review takes their conclusions as inputs.
  The high-rank input must cover algebraic balance, because freely
  expanding merged rows can create stars absent from the tiling.
  Independent uniform choices even in a repeated label give total
  weight one per native slot. Changing a single choice yields every
  within-label difference. The resulting rank is exactly
  (12−k) + rank(B), at least the rank of the original inventory.
  This leaves precisely nullities three and four to check.
* Zero-density defects cannot justify deleting a required star.
  A positive star admits a positive refinement among finitely many
  signed local types. A specified neighbor then occurs with positive
  frequency by bounded multiplicity and vanishing boundary losses.
  This applies to every finite round of deletion. Global dihedral
  renumbering separately on each polygon preserves the inventory rank.
* The graph search permits disconnected graphs and singleton rows.
  A pair of shared occurrences determines the third. Two doubles on
  the same support with different repeated labels would force the
  labels equal. I clarified the restriction on repeated labels in the
  lemma. It permits a doubled label to occur singly elsewhere.
  For twelve distinct labels, extend an extreme feasible support to
  a basis in B. A private entry of a three-distinct-label row forces
  coefficient one. Every other row meeting it has coefficient zero,
  so this argument still applies after deleting the three labels.
  Added basis rows need no positive coefficient.
* I checked kernel back substitution including negative pivots, last
  multiplicity recovery, closure under all triples in the row span
  and color-based permutations. The support test uses necessary
  conditions. A row of one weak sign with zero right side removes
  only weights forced to vanish. A missed infeasibility merely
  retains extra systems. Skipping supersets in the endpoint code
  preserves coverage because the smaller passing set is already
  tested for containment.
* Enumerating the five sign comparisons over all contiguous rank
  assignments gave 21 orders and dihedral representatives 00000,
  01102, 02112 and 03214. The last three give the required orders
  and the strict gap comparisons agree with the
  [ordering lemma](../lemmas/obtuse-three-completion.md#ordering-an-equilateral-pentagon).
  The all-ones vector is strictly feasible before the pentagon cut.
  Any positive point on that cut permits a small extension away
  from all ones, so requiring vertices on both sides is safe.
  At a crossing of an old edge the common active inequalities
  include at least the dimension minus one independent restrictions.
  Extra crossings cause no loss. The masks use disjoint bits along
  each path, including the two comparisons at a single insertion.
* I compared all 364 native triples against explicit sector
  permutations with all eight choices of signs, using unordered
  multisets of three rays. All matched the sorted-sector options.
  For each of 4,320 cycle pairs I checked all 24 step masks against
  the individual cyclic predecessor or successor. Both tokens flip
  at the remote endpoint. Repeated slots and equal tokens are allowed.
  The crown check uses the two incident sides of each neighboring
  tile in reversed traversal. The reciprocal map is an involution.
  Native and merged rank tests both preserve the true support.
* The quotient trie inserts complete star sets under simultaneous
  dihedral permutations, so success requires a genuinely contained
  set. Canonicalization uses the inverse permutation to transport
  stars into the chosen degree order. Ties cannot identify unrelated
  systems. The link permutation and edge identifications give a
  connected oriented closed flat surface for every actual metric
  satisfying those stars. Compactness and free orientation-preserving
  deck motions then give the lattice. Formal records alone supply
  no metric.

## Independent terminal check

I checked the Taylor bound by cancellation of the weighted linear
term at the barycenter. The variance about any fixed center bounds
the variance about that barycenter. The coefficient π²/18 is below
11/20. Adding one scaled unit before squaring covers rounded headings,
and the final 1,001 covers the floor and the imported trigonometric
error. Uniform coordinate sign is essential and is checked.

The [separate checker](unit_census_audit.py) reads the terminal systems
and extra records directly. It uses PPL rational polyhedra for all
equalities and intersections, exact midpoint cuts, and 90-bit Sage
real intervals for trigonometric values and the quadratic bound.
It imports no search routines. It excluded all 1,423 systems outside
the extra records at depth at most 20. For the other seven it checked
the side involution, connectedness and the three-cycles of successor
after mate against the permitted triples. The three eight-face and
four sixteen-face records pass. This is an independent implementation
of the terminal test using the same interpolation argument.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/unit_census_audit.py

## Clean replay

All six [documented commands](../lemmas/unit-census.md#replay-and-status)
passed in a temporary copy of the searches, reviews and certificates
with assertions enabled and no generation flags. SHA-256 checks of the
copied unit evidence before and after agreed. The ledger matched per
bucket, totaling 3,567,760 graphs, 1,861 compressed systems, 256,948,275
orders, 235,159 signed survivors and 1,430 terminal systems. All 254
imported records verified. I also ran the largest graph count without
partitioning and obtained 3,113,186, matching the sum over 24 jobs.

    mise exec -- conda run --no-capture-output -n arisearch genbg -u -Z1 -z -d1:1 -D11:3 12 9

This check still relies on Nauty for isomorphism-free generation.
The early census was audited and replayed once, with the separate
implementation confined to the terminal check. No change to the
computation or retained evidence was needed.
