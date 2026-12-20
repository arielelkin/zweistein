# Independent audit of the differing-parity pentagon criterion

19 December 2026. **Verdict valid.** The proof is computer-assisted.

## Claim and hypotheses

I reviewed [the differing-parity lemma](../lemmas/bank-parities.md).
Two genuine convex pentagons each have distinct side lengths internally,
share exactly three lengths and differ in parity on at least one path
between consecutive shared labels. Equal nonempty length sums with at
most 160 terms **in total**, repetitions allowed, have identical multisets.
Under these hypotheses any plane tiling implies the existence of a doubly
periodic one. With no adjacent supplementary pair, tileability is equivalent
to satisfaction of one of the listed angle systems for the matching words.
I allowed reflected tiles, partial contacts and zero frequency for either
species.

The [reviewed cutoff](pentagon-three-shared-cutoff.md) applies after
the adjacent supplementary singleton escape. Only the existence of one
bounded-block witness is used. Each of its two banks has the same
multiset, hence at most 80 sides. I checked the word reduction by
marking the three paths as edges of a triangle on the shared labels.
All permutations of those edges come from permutations of the labels.
Two triples of type (3,1,1) cannot differ in parity. Across types there
are two placements of the unique length-one path of (2,2,1) according
as it meets length one or three. Within type (2,2,1) the two short
paths must be distinct. The private labels impose no additional order
constraint since each occurs once.

## Attempts to invalidate necessity

* I tested whether a star on a through line could spoil the counts.
  At a breakpoint with native corners at most one incident tile has
  a straight angle. With one such tile, the two outside sides belong to
  the same bank. All rays separating native sectors begin blocks, even
  if another ray is collinear with one of them. At a full star the
  cyclic sign walk has an even number of transitions. Replacing the
  transition count on each native sector by an agreement count reverses
  parity k times. At a T there is one further reversal on closing the
  walk. This gives the claimed bounds, with strict excess for full
  degree above four or half-fan size above three.
* A mixed block has at least one change on each bank and at most two
  mismatched signs at the ends. For each simultaneous test the sum of
  nonnegative star excesses is A−C up to perimeter error, from
  2F+H = 3N and the single agreement per face. Thus the sum of these
  excesses and the nonnegative block slacks is O(R). All necessary
  conditions pass to a common frequency subsequence because the list
  of tests is finite, all blocks have bounded diameter, and area
  packing gives N of order R². A rare defective block cannot account
  for a positive density of incidences.
* I checked charges when the two mismatched labels have identical
  sign vectors and when a bank has exactly two sides. On any test
  with equal starting signs a mixed block incurs positive slack,
  so outside exceptional blocks the first internal change set is
  contained in the starting difference set, including when empty.
  Opposite ends of the same two-side bank use **different** outside
  occurrences at its single T, even for identical dart types.
  Unweighted mismatches number at most the T count since both banks
  have at least two sides and interior breaks never coincide. Whole
  pair balance follows by following both sides to their other ends.
  Native counts fix the total number of occurrences of each dart and
  its flip equally. Subtracting the whole contributions therefore
  gives nonwhole balance.
* The original endpoint deletions preserve every positive-frequency
  type by bounded multiplicity at the other end. As an additional
  test, I entirely omitted these deletions in the independent run.

## Independent finite check

I replayed both proof scripts and wrote a [separate verifier](bank-parities.py)
that reads only the [31 maps](../certificates/bank-parities.json).
It uses the species and two incident length labels to encode each
oriented corner. For each pair it tests all 20² + 2·20³ + 20⁴ ordered
fans, counting directly on all simultaneous tests. It removes adjacent
pairs at a two-sector T and triples of consecutive corners at a full
triple, since the complementary pair would be supplementary in the
latter case. Only then does it quotient by reversing both sector order
and each sector, and by rotation for full stars.

The verifier uses one tile fraction in [0,1], all ten real angles in
units of π, and one nonnegative real frequency per surviving star.
It imposes polygon sums, adjacent exclusions, angle sums for positive
stars, native and whole balances, the mismatch bound, all 63 cuts
represented by sets of one to three labels, and the dart charges on
the specified test subsets. It omits redundant nonwhole balance and
excludes each gluing by requiring an angle equation to fail. The
question is whether any point of this enlarged necessary region
escapes the list. All runs completed.

| Words | Tests | Stars before endpoint deletion | Maps | Uncovered |
|---|---:|---:|---:|---|
| 01234 01526 | 8 | 126 | 5 | UNSAT |
| 01234 02516 | 4 | 390 | 15 | UNSAT |
| 03142 05126 | 5 | 388 | 11 | UNSAT |

Replay in the repository lock with Python 3.12.16 and Z3 4.16.0,
assertions enabled, QF_LRA defaults, no seed override or timeout.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/bank-parities.py
```

## Attempts to invalidate sufficiency

I checked for duplicated corners, missing or closed banks, folded
self-pairings, wrong opposite endpoints and coincident interior breaks.
The independent verifier traces each bank before pairing banks. It
requires all sides consumed once, four distinct side ends per paired
block, equal bank multisets and unequal multisets at **all** pairs
of nonempty proper prefixes. This covers 26 four-face and five six-face
maps with 221 whole, 48 double and six triple blocks. The hypothesis on
lengths rules out equal physical lengths of the tested distinct prefixes.

At each T the splice specifies consecutive sides on one bank. Its
opposite point lies strictly inside a single side, supplying exactly
one half-circle to the link. Spokes matched only in part still join
the indicated sector ends locally. Full stars have cyclic links
already. No link merges with a different star because each ray
pairing is internal to its prescribed star and each opposite side
interior at a T is used once. Conditional on the angle sums this gives
compact flat surfaces. Taking an oriented connected cover of degree
at most two and developing its universal cover yields the plane with
a cocompact translation lattice. This argument permits reflections.

## Defects, repairs and limits

No defects found and no repairs required. Both coverage checks rely
on Z3 for exact linear real arithmetic. The independent encoding gives
no separately checked UNSAT trace. I used the earlier cutoff and
singleton results as dependencies. This audit leaves metric realization
of individual systems, other path parities and extra short identities
open. It establishes no new specific tiling.
