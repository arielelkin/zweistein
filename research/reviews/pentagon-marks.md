# Independent audit of the two marked pentagon corners

19 December 2026. **Verdict valid** for [the marked-corner theorem](../lemmas/pentagon-marks.md).

## Claim and assumptions

Take two genuine convex pentagons with at least five distinct numerical
lengths in total. The multigraph joins the two flanking lengths at each
indexed corner. Deleting one indexed corner of each species must remove
all loops and triangles. Given a whole-edge plane tiling, there is a
doubly periodic tiling under the unmarked rules. Both hands and omission
of species are allowed.

I used the [six-length theorem](../lemmas/pentagons-six-lengths.md) for
larger palettes, the [reviewed census](pentagon-rail-palette.md) and
the [distinct case](pentagons-distinct-whole.md) for earlier exclusions.
The imported pentagon classification gives a periodic option if either
species tiles by itself, even with partial contacts. Otherwise both have
positive lower density by compactness, as required for normalizing by
the P count. I used the Type 1 and Type 2 escapes and equal-flank
symmetry implication checked in the [six-length audit](pentagons-six-lengths.md).
The verifier takes both cyclic directions with the outgoing length
determined anew for each direction. No Types 4 or 5 test is needed.

## Attempted counterexamples to the count

A repeated corner can traverse a loop three times, so suppressing loops
or forbidding repetition in the length graph could give a false mark.
The independent check tests the residual graph directly. A closed
three-step walk with a repeated vertex among the three positions needs
a loop, and with distinct vertices needs a triangle. Conversely a loop
or triangle provides a walk because each corner permits both directions.
Thus this test agrees with the producer's hitting condition.

For any admissible deletion, triples use at least one mark each.
Total valence and angle imply that triple count minus tile count is the
sum of valence minus four at vertices of valence at least five, up to
perimeter error. The available marks give the opposite bound up to
the same order. High incidences are also of perimeter order since
k ≤ 5(k−4) there. Excess marks at triples and all marks at quadruples
have the same bound. The at most 25 choices hold simultaneously.
A fixed boundary band covers errors both in incident tiles and at
opposite edge ends. One common convergent subsequence for the bounded
normalized counts suffices. Thus sparse exceptional links cannot affect
any of the imposed equalities.

## Independent orientation check

I tried reflected central tiles, opposite hands on successive neighbors,
identical endpoint labels, repeated occurrences in one vertex, and
different readings of the same cyclic link. Assign flags 2i and 2i+1
to the start and end of native side i. A sector is an ordering of its
two corner flags. Each gap determines an unordered pair of flags, with
opposite ray obtained by flipping the last bit of both. For each
occurrence of corner i, record the flag across its incoming side with
the last bit flipped and the flag across its outgoing side unchanged.
These are the neighboring flags at the starts of the two central sides.
This prescription works in either traversal. When the central sign is
positive, a previous positive neighbor j leaves along side j from its
start, so its flipped flag belongs to corner j+1. A previous negative
neighbor j leaves along side j−1 from its end, so the flipped flag
belongs to corner j−1. For the next neighbor the flag is already at
its listed corner. At the start of the central side a positive neighbor
uses a terminal flag and a negative neighbor an initial flag. This is
exactly the draft's signed state, including reversal and sign negation
for a negative center.

Every indexed tile has a cyclic list of five such neighboring flags
because the entire central side has one neighbor. Each occurrence
counts once even when transitions repeat. A zero-frequency link can
support no positive-frequency cycle occurrence in the limit unless
the same transition also occurs in other links of positive frequency.
The checker counts all tuples of five flags consistent with the
retained transitions. It equates their nonnegative weighted transition
counts with the link totals. There is no assumption that these tuples
themselves extend to tilings.

## Finite domain and cell verification

The [independent checker](pentagon-marks.py) reuses the reviewed
six-length verifier's census exclusions and endpoint graph for cells.
It imports no search producer. Starting with all 42,525 partitions
of ten slots into five classes, it removes independent dihedral
reorderings, species exchange and length renaming. After prior
reductions 313 remain. Direct graph deletion gives exactly the 154
keys of the [certificate](../certificates/pentagon-marks.json).
The checker enumerates all ordered closed three- and four-sector
walks with matching lengths, merging only identical multisets of
transitions and rays. A doubled pair of consecutive angles forces
Type 1. Removing rays without opposite support preserves every
positive link. After this deletion 24 inputs fail corner coverage.

For the other 130 inputs the exact real linear system with disjunctions
requires positive weights to obey their link angles, balances all
indexed corners and opposite rays and excludes every certified cell.
For the four indicated words the independent neighbor counts are

| Word | Cyclic lists |
|---|---:|
| 0010200134 | 536 |
| 0012100134 | 210 |
| 0012102304 | 150 |
| 0012301414 | 53 |

I checked all 164 matchings for fixed-point-free involution, equal
lengths, and vertex links by connecting each initial endpoint to the
terminal endpoint of its mate. Each connected degree-two link is a
circle, including repeated face visits. If every circle has angle
2π, reversing boundary direction on glued sides gives a compact
oriented flat surface. A component's complete simply connected
cover develops onto the plane isometrically, so lifted polygon
interiors are disjoint and cover with their boundaries. Deck
isometries act freely and preserve orientation. They are translations
and form a rank-two lattice by compactness. Thus requiring some failed
angle sum per cell is necessary for a counterexample.

Replay with assertions enabled in the pinned environment.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon-marks.py

Python 3.12.16 and Z3 4.16.0, QF_LRA defaults, no explicit seed,
time or resource cap. All 130 systems returned UNSAT, 71 without
cells and 59 with cells. The sizes 4, 6, 8, 10 and 12 occur 90, 47,
24, 2 and 1 times. No completeness of the producer's matching
heuristic enters this check.

## Defects, repairs and uncertainty

No defect found or repair needed. This review relies on the imported
classification, prior reductions and exact Z3 decisions without
proof-trace validation. No metric example is established. The other
159 residual words, smaller palettes and essential partial contacts
remain outside this test.
