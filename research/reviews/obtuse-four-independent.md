# Independent review of the four-length obtuse theorem

18 December 2026. **Verdict valid** for the [stated theorem](../lemmas/obtuse-four.md).
For a strictly obtuse convex pentagon and strictly obtuse convex heptagon
with exactly four distinct side lengths together, any tilability implies
a translation lattice tiling with 4, 6, 8, 12 or 16 tile orbits, equally
split between the species. The two examples have minima 12 and 16 over
all lattice tilings of their respective shapes. I found no mathematical
defect requiring repair.

## Independence and finite domain

The original [cross-check](verify_obtuse_four.py) checks the finite
inputs and quotient links. It leaves the crucial angular coverage to
the producer. I reran that cross-check and both drawing producers, then
wrote a separate [coverage check](obtuse_four_oriented.py) and
[metric and minima check](obtuse_four_minima.py). These two checks use
only the three JSON certificates as research inputs. Neither imports
a search, a palette generator or a geometry routine from the project.
The second uses oriented incidence routines from the first.

* Local finiteness follows from positive area and bounded diameter.
  On the open side of a tile the remaining 180 degrees can accommodate
  neither one strictly obtuse corner nor two. At a genuine vertex
  precisely three corners fit. Comparing the corner and angle counts
  leaves 60 times the species imbalance supported in a bounded boundary
  strip. Area gives order R² for the total. Thus neither species can
  be absent, and a generic path between the species crosses a mixed
  edge. Counting on a lattice quotient gives exact equality of counts.
* I generated restricted growth strings on twelve positions with exactly
  four classes and a shared class. Choosing the first five slots minimal
  under reindexing A is safe because they precede all other positions.
  For each first unseen word, remove its entire orbit under both
  independent dihedral actions and first-occurrence renaming. These
  operations allow handedness changes even when neither shape has a
  reflection symmetry. Of 6,355 palettes, 3,275 have a mixed crown on
  both hosts. Computing the trace of the cyclic transfer product on
  four remote lengths, then subtracting the unmixed count, reproduces
  4,423,026,625 raw pairs. This preliminary test needs no angle data.
* I used 24 corner tokens, twelve native corners in each hand. A token
  names the outgoing edge in the positive boundary traversal. On a
  reflected tile this edge has the preceding native side index.
  Write N and P for the next and previous token on that face.
  For a triple (p,q,r), the side pairs are (p,Pq), (q,Pr) and
  (r,Pp). I enumerated all triples matching these lengths. Each orbit
  under cyclic rotation and simultaneous reversal with hand flip
  retains all its oriented sectors. The angle equation counts repeated
  indices with multiplicity. For an oriented pair (p,k) at the first
  endpoint, the other endpoint must exhibit (k,p). Requiring this
  for both reflected descriptions is safe because reflecting the
  whole tiling supplies the other description.
* Using an equilateral A, I rotate native indexing so corner 0 occurs
  at a mixed vertex. In 00000/0010203 the code verifies that every
  supported triple at B corner 8 is mixed and uses an A corner.
  Choose that vertex to satisfy both requirements at once. No A
  angles were identified by this choice.

## Angular recursion and attempts to break support

I parameterized the twelve variables by u = (angle − 135°)/45° in
(−1,1). Polygon sums are −3 and −1, and each triple sums to −1.
After substitution each variable is an affine form in the remaining
free coordinates divided by a common nonzero integer D. A nonzero
residual has no zero on the open cube if its absolute constant term
is at least the sum of absolute linear coefficients. For a variable
numerator the corresponding rejection threshold adds |D| to that
sum. For two numerators with coefficients a,b of a common free
coordinate, their combination with multipliers b,−a has threshold
increased by (|a|+|b|)|D|. These necessary inequalities use only
integers. No generic distinction of angles or full dimensionality is
assumed.

The reflection test checks equality of the entire affine forms at
every paired corner. Reflection in the bisector at the fixed vertex
interchanges paired directed sides with a sign change. Subtracting
the resulting second closure when just one length pair differs gives
a nonzero length difference times the difference of distinct unit
directions, impossible by strict convexity. For 00112/0222203 the
six-side chain from 5 to b can also run backwards by reflection
when 6=a and 7=9. The chain is determined up to isometry by its
lengths and successive turns. The isometry reverses its closing
chord, so 5=b even for accidental equalities. I imposed this
equality directly when its two hypotheses held.

I challenged sibling deletion by considering solutions with multiple
accidentally coincident residuals. Every star in the same primitive
residual group imposes the same equality on the current space.
The child receives all still-available stars. Once that child has
been covered, later siblings may lose the whole group because
any actual use of any of its stars was already covered. Support
deletion preserves every such remaining tiling by induction.
The quotient used to finish a branch can employ excluded stars
when its angle equations hold identically. Rank increases at each
remaining branch.

If every requirement has an implied option, the checker builds
crowns using all surviving implied sectors. A side p with preceding,
central and following mates (j,k,l) must find the reciprocal record
(k,Nl,p,Pj). This involution follows by tracing the two endpoints
and uses no relative-sign arithmetic. I deleted unsupported crowns
to stability. To challenge a residual mixed support, I kept opposite
hands as separate unknowns in the frequency equations. Every
actual tiling has a subsequential limit of its normalized counts,
nonnegative, summing to one per species. The oriented records have
equal frequency to their reciprocals because only boundary contacts
can fail to cancel. A sign contradiction in an exact rational row
therefore excludes that collection of crowns. This forces a new
nonimplied equation unless the entire angle space was already excluded.

The independent recursion finished **859,671 nodes**, including
22,587 reflection exclusions, 11 two-form contradictions and three
frequency contradictions. The node count differs from the producer
because of reindexing, branch order and earlier use of the retained
quotients. No branch depended on failure of a bounded quotient search.

## Positive certificates and smaller-cell attacks

I checked all 3,542 [quotient records](../certificates/obtuse-four.json),
including side-label equality, connectedness and involution without
fixed sides. Crossing the incoming edge at a starting corner cycles
through exactly three corners. These cycles give the actual angle
equations tested during coverage. Identifying reversed boundary
segments gives a closed oriented surface. A three-sector circular link
summing to 360° gives a flat chart, even when some sectors project to
the same face. Compactness gives completeness. The universal cover is
the Euclidean plane and its free orientation-preserving deck motions
are translations. Cocompactness gives rank two. This establishes
existence for every realizable metric covered by a record without
needing decimal drawing coordinates.

For both drawings I evaluated the exact length coefficients in
Sage's algebraic closure of the rationals using the specified
embeddings. I checked positivity, reality, distinctness, closure,
every strict supporting-side inequality, the angle quadrants, and
the links of the actual drawing quotient. The cubic is irreducible
with exactly one root in the specified interval. Its closure matrix
has rank three and the first length equals one. In either example
the product of three unit angles can equal one only at 360° because
the sum is strictly between 270° and 540°.

* [12 faces](../certificates/obtuse-four-motif.json).
  Counting both hands gives 16 A and 1,296 B candidate crowns.
  Every occurrence of A corner 3 has two further A corners 3 at its
  vertex. Thus three divides the number of A orbits. The sole
  occurrence of length 3 on B must pair with another such side.
  A translation preserving native indexing cannot reverse this
  directed edge. Thus B orbits are even, forcing at least six orbits
  of each species.
* [16 faces](../certificates/obtuse-four-cubic.json).
  With both hands, successive counts are (12,42), (8,4) and (4,4).
  Every remaining oriented side has exactly one reciprocal crown
  and all eight states communicate. Assign an indexing to one tile
  per translation orbit and transport it by that lattice. Every
  specified side crossing has a unique inverse crossing, so all
  eight states occur equally often. A positive A state pairs side 2
  with the same side of itself as a state. The paired tiles have
  opposite directed vectors there. Consequently this involution on
  its orbits has no fixed point, forcing even common multiplicity.
  This indexing argument also covers possible prototype symmetries.

## Replay and limits

Both independent runs completed in the locked Linux x86-64 environment
with assertions enabled, without a solver, seed or timeout. The
coverage check uses four workers. Early timing probes and interrupted
development runs are discarded reconnaissance.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_four_oriented.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_four_minima.py
```

No uncertainty remains in this review of the stated four-length
implication or its two minima. It gives no universal periodicity
claim for all tilings, no exclusion for fewer lengths and no novelty
assessment.
