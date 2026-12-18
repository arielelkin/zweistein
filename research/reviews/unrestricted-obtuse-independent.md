# Hostile review of the eight-face theorem

18 December 2026. **Verdict valid** for the [stated domain](../lemmas/unrestricted-obtuse.md).
For a strictly obtuse convex pentagon and strictly obtuse convex
heptagon with at least five distinct side lengths together, plane
tilability implies a translation lattice tiling with 4, 6 or 8 face
orbits and at most eight distinct lengths. Both upper bounds are
attained. I found no defect needing a mathematical repair.

## Necessity and exhaustiveness

* A side interior leaves exactly 180 degrees to fill. One genuine
  corner falls short and two exceed the target. Whole-edge contacts
  and trivalence follow without assuming matching rules. Subtracting
  120 times the corner count from the angle count gives 60 times
  the species imbalance up to sign and boundary error. Thus neither
  a single-species tiling nor elimination of all mixed edges is possible.
  On any rank-two translation quotient corner multiplicities still
  count even if several corners of a single face project together.
* A reflection of either entire prototype is available, so both
  dihedral actions are legitimate independently. Renumbering lengths
  affects no equality. The check of minimal representatives and total
  orbit sizes against the partition count at each k excludes both
  duplicate and missing orbits, including words with nontrivial
  stabilizers. Twelve distinct lengths would give no mixed edge.
* At a host vertex, for a neighbor traversing its seam in the
  opposite native direction the start endpoint has index j+1,
  and the remote edge there is j+1. For the same native direction
  these indices are j and j−1. This gives both remote matches
  and the correct angle equations. For the next host edge the
  common remote seam uses indices j+s and l−d, for the preceding
  edge j−s and l+d. Its sign is −sd because multiplying the two
  signs cancels the host hand. This works even when equal angles
  or a reflected symmetry allow multiple indexings. Fix an indexing
  once on each actual tile to witness all reciprocal supports.
* Actual crowns thus survive every deletion, including in special
  angle strata. Given any mixed A occurrence, picking its first
  B neighbor yields a tested adjacent pair. The augmented rows
  represent affine equations over the rationals. A last-column
  pivot or a uniquely fixed angle outside the open interval is a
  valid rejection. Missing more complicated infeasibilities can
  only enlarge the spaces still to cover. Row inclusion runs in
  the reverse direction to solution inclusion. The independent
  checker avoids the maximal-space optimization and checks every
  initial supported pair.
* For an angle reflection the normalizing fixed corner exists by
  odd parity. Reflecting across its bisector reverses the traversal
  and interchanges all paired unit directions up to sign. The
  difference of the two vector closures has a single nonzero
  length difference times a nonzero direction difference. This
  test does not require the metric polygon itself to be symmetric.
* I checked the recursion against accidental equalities. If all
  actual crowns were implied, mixed support would remain in the
  implied family. Where the latter fails, some actual compatible
  crown adds an independent equation. Every such extension is
  included and dimension drops. Caching by affine space is safe
  because any prior filtration was necessary throughout that space.
  No negative torus search is used as a general exclusion.

## Direct certificate checks

The [new checker](obtuse_links_and_minima.py) imports no enumeration
or geometry routines from the project. Its input consists only of
the two retained JSON certificates. For all 1,994 records and the
three drawings, I followed the incoming edge at a corner and then
crossed to its mate. This permutation consists of triples. Every
actual triple equation kills the entire right kernel of the signed
augmented matrix, including the affine coordinate. Face connectivity,
hand indexing, involution, equality of lengths and claimed affine
dimension also passed.

The quotient surface needs no global injectivity assumption on its
individual face boundaries. Reversed edge gluings and cyclic links
give an oriented closed surface with flat charts for every realizable
metric in the space. The complete simply connected flat cover is the
Euclidean plane. Its orientation-preserving deck isometries are free,
so only translations occur. Compactness gives a rank-two lattice.
Distinct interiors in the cover project onto exactly the specified
face orbits. This also handles potential self-adjacencies in the
quotient.

For the drawings I recovered lengths directly from the power basis
in the standard embedding, checked reality, positivity, distinctness,
both closures, strict side inequalities and the star angles. I read
decimal angles as exact fractions. The original drawing replay also
passed 44, 48 and 92 translated-pair tests using exact projections
to bound the needed shifts and positive total covolume equal to area.

## Attempts at smaller translation cells

The new checker counts each host's length-only crowns by a full
Cartesian product of every incident indexed side in both senses,
testing cyclic agreement only at the end. Each of the six host cases
has exactly one crown. The length words have full dihedral orbit
when labels are held fixed, so a translation preserves both native
indexing and hand.

* At sizes four and eight, A1 pairs to A1 with opposite native
  traversal. This gives a fixed-point-free involution on A orbits
  of each hand since a translation cannot reverse an indexed vector.
* At size six, A0 pairs to A1 and A1 to A0 with opposite traversals.
  Every occurrence of corner 1 therefore lies in a triple of that
  corner. The quotient counts it three times per such vertex even
  with repeated face orbits, so three divides the number of A faces.
* At size eight, A0 to B0 preserves traversal and A3 to B5 reverses
  it. Each matching injects on translation orbits because the B side
  is uniquely specified and has exactly one mate. Equal species
  counts give bijections. One flips hands, the other preserves them,
  forcing equal numbers in the two A hands. Together with parity
  this gives at least four A faces.

These lower bounds apply to every rank-two translation cell across
all tilings of each example. The four-face example uses eight actual
lengths.

## Replays and limits

I ran all four commands in the [lemma](../lemmas/unrestricted-obtuse.md)
in the locked environment. The producer reproduced the saved data,
the coverage checker counted 31,516 palettes and 16,164 adjacent
pairs, and the drawing and small-k cost counts matched. The extra
audit is deterministic with no solver, seed or timeout.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_links_and_minima.py
```

The cost estimates count independent mixed crowns before reciprocal
support. They give no theorem for k≤4. No uncertainty remains in
this audit within the stated scope. Neither universal periodicity of
all tilings nor a result for general pairs follows. I did not assess
literature priority.
