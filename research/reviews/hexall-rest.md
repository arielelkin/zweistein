# Independent review of the remaining three-length hexagon pairs

20 December 2026.

## Claim, assumptions and quantifiers

The [lemma](../lemmas/hexall-rest.md) asserts that two genuine convex
hexagons with three lengths in their union, at least one with fewer
than three, admit a doubly periodic tiling if they admit any tiling.
The [other three-length](hexall-three.md) and [four-length](hexall.md)
reviews concern the complementary cases with at least three lengths.

I used the [defect-free limit and honeycomb](../lemmas/hexagon-limit-and-periodicity.md),
the imported unrestricted monohedral classification and periodic
constructions there, and [indexed flat development](../lemmas/two-hexagon-global-sft-encoding.md).
The limit can replace the original contacts. A singleton tiling,
even if it first arises in a limit, gives a periodic escape. Otherwise
both types have bounded gaps in the indexed field by compactness of
the finite alphabet and development. Paths of bounded length between
them also give bounded gaps to mixed vertices. This justifies taking
one common subsequential limit of counts normalized by the first
species, with both species and mixed vertices of positive weight.
There is no frequency or recurrence assumption on the initial tiling.

## Geometric counterexample attempts

* **Turn branches and repeated lengths.** Set θ₀ = 0. Then θ₃ = π+g,
  θ₄ = π+g+β₄ and θ₅ = 2π−β₀. Subtract θ₄+θ₅ from θ₀+θ₃ and from
  θ₁+θ₂ to obtain d−2π and f−2π. This checks both mean directions
  and the sign of the sine coefficient after dividing the closure
  by twice the last mean unit vector. Each turn is in (0,π) and
  each three-turn sum is in (0,2π). Thus the left coefficient is
  positive and f/2 lies in (−π,π), so d = 0 forces f = 0. Positive
  g gives a strict interior direction between 0 and d/2 for d ≠ 0.
  Negative g gives opposite signs of f and d. Then |f|+|d| < π
  since their difference is β₁−β₃. When X = Y the absolute sine
  ratio is sin(−g/2)/cos(β₂/2) < 1 by β₁+β₃ > 0. Both half-angles
  are in the strictly increasing range after taking absolute values.
  The checker's extra lower bound on sign(d) f for X = Y also holds
  for positive g. The missing g = 0 case is the opposite-side
  periodic escape because the two X sides agree.
* **Equilateral ties.** The [order proof and its review](hexall-equilateral.md)
  give a parity choice with larger even turns unless the shape is
  central. The three pairs can then be permuted arbitrarily by reversal
  and even shifts, leaving the constant word unchanged. In block two
  the opposite lists are (6,8,10) and (9,11,7). Both strict spread
  and simultaneous ties are allowed. The strict triangle inequalities
  there give T < Eᵢ−Oᵢ < 2T. Three distinct indices of this species
  with vanishing deviation sum would already give a periodic escape,
  so deleting these links is valid. The mask indices use the earlier
  list, before this deletion.
* **Exceptional 000001/000002.** The corner reversal i ↦ 5−i sends
  side i to 4−i modulo six, fixing side 5 and exchanging its ends.
  These choices are independent, after which species exchange and
  length renaming can order the two nonnegative differences, including
  equality. To test the four-face escape I kept the four lengths of
  sides 0,1,2,4 distinct in the word (0,1,2,1,3,2). All paired
  edges agree. Merging their endpoints gives the complementary
  triples (0,1,3) and (2,4,5), so any further length identifications
  preserve the escape.
* **Quotient singularities.** The two equal opposite sides and zero
  intermediate sum permit the two-copy construction in the shared
  proof. For all finite gluings, reversing boundary direction at
  each matched pair makes the surface oriented. Corner identifications
  form circular three-sector links even with a seam within one face.
  If every triple has zero deviation sum, the actual polygon metrics
  yield a compact flat surface on each component. Its Euclidean
  universal cover develops the faces without overlap. Free direct
  deck transformations are translations and cocompactness gives two
  independent periods. Consequently a putative counterexample must
  violate some angle sum in every gluing.

## Disks, presence and signed frequencies

I read the [verifier](../searches/hexall_rest.py) and the [shared
checker](../searches/hexall.py). A positive signed corner enters at
side i−1 and exits at i. Reversal exchanges these roles, flips signs
and reverses cyclic order. The ray is an unordered pair of incident
native ends and both flip at the far endpoint. Inductive pruning
therefore preserves all realized links. The signed balances count
each occurrence, including multiplicities. Boundary discrepancies
are of perimeter order. Even a zero-frequency link could occur.
In mode F its occurrences contaminate only a subquadratic number
of potential centers at fixed radius along the common subsequence.
Thus a positive-weight link or species can be centered away from
all zero-frequency links. Each failed F disk implies some positive
weight outside its mask or zero weight for its specified link root.

For the other modes, summing signed weights gives the unsigned
corner totals with repetitions and positive mixed total. Actual
occurrence of a ray implies occurrence at both ends. At each end
the actual link gives a zero angle sum and presence of both other
rays. Every positive unsigned weight has some such signing. These
are just necessary implications, so omitting exact signed balances
is safe. Here a failed disk forces at least one omitted unsigned
triple to have zero sum. If they all failed their sums, even sparse
links in the field would avoid the omitted set.

A species can be centered in either hand and at its initial corner
by a lattice symmetry. With a fixed link, slot 0 exits toward D1,
then passes to D0, giving neighbor slots 4 and 2. A whole field
satisfies every triangle projection used near a disk boundary. Two
labels having identical lists of completing ordered pairs in each
direction can be substituted one cell at a time, since each
triangle uses three distinct cells. The center can stay fixed.
The independent check below additionally avoids that substitution.

## Finite evidence

The [second check](hexall-rest.py) reuses the [earlier review's](hexall.py)
closed walks on length names, reversed near-to-far endpoint pairs and
direct endpoint merging. It starts with all 3¹² words and retains one
first-occurrence naming of each surjective partition using at most
two names on at least one block. There are 37,926 such partitions,
also (3¹²−3·2¹²+3−540²)/6. Explicit orbit removal by independent
dihedral actions and exchange yields 425 orbits. Exactly 298 survive
pruning. The stored representatives remove each survivor once.
On each representative the independent ordered link list and every
ray agree with the original checker, as do all gluing triple sets.

For each disk I formed tables for both orientations of elementary
triangles, retained all 24 labels, propagated domain restrictions by
table projection, then branched exhaustively on any remaining ambiguous
cells. The 6r² interior triangles apply throughout. For unsigned
modes I also projected the 6r triangles with just two cells inside
the disk, allowing each exterior cell independently. These projections
are necessary for a whole-plane field even if the original backtracker
tests only some of them. Every disk failed.

| Mode | Words | Gluings | Disks |
|---|---:|---:|---:|
| F | 238 | 2354 | 1197 |
| px | 7 | 350 | 177 |
| pb | 2 | 69 | 416 |
| pg | 11 | 461 | 2356 |
| pe | 39 | 1069 | 2246 |
| ps | 1 | 394 | 443 |
| Total | 298 | 4697 | 6835 |

Replay with assertions enabled in pinned Python 3.12.16 and Z3 4.16.0.
There is no sampling or verifier timeout.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/hexall-rest.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/hexall_rest.py

The arithmetic replay returned UNSAT for all 298 systems. The first
run was interrupted at the requested pause after 262 successful lines.
Its word, mode, gluing and disk totals agree with the first 262 rows
in certificate order (4,070 gluings and 6,683 disks). The checker
prints a line only after its UNSAT assertion succeeds. I reran the
remaining 36 keys, from 001221111110 through 012012001011 inclusive
in that same order, as arguments to the second command. All 36
printed UNSAT and the command returned exit status zero directly.
The full command above checks coverage before the first row and
replays both portions together.

## Defects, repairs and limits

The independent check verifies the finite combinatorial evidence.
Z3 remains trusted for Boolean combinations of linear real constraints.
I did not regenerate heuristic witnesses or rely on any failed bounded
search for a torus. This result gives no realization, priority claim
or conclusion for arbitrary pairs with two lengths.

**Verdict — valid.** No proof defect found and no repairs required.
