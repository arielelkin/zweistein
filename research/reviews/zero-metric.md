# Independent audit of complementary pentagons with a finite length cutoff

19 December 2026.

**Claim reviewed.** For genuine convex pentagons with cyclic side words
01234 and 02413 on the same lengths, suppose every equality of two
nonempty length lists with at most 8192 terms in total, allowing repeats,
has equal multisets. The [first-join theorem](../lemmas/zero-metric.md)
asserts that any tiling implies the existence of a doubly periodic one.
The witness may use either hand, partial edges and either or both species.

## Assumptions and attempted counterexamples

I used the [periodic singleton construction](../lemmas/pentagrid-pentagon-angular-reduction.md),
the [four-face torus](../lemmas/pentagon-complementary-whole.md),
the [checked flat gluings](parity-five.md) and the [matched triple
audit](zero-g.md). The length hypothesis implies distinct labels have
different lengths by the two-term test. The 85 gluing systems use
permutation banks of at most three sides each. The independent map
checks reject equal opposite proper prefix multisets, and the length
hypothesis then forbids coincident internal breaks. The ten additional
systems use whole edges. The center exclusions and upper bound in the
matched triple audit depend only on these periodic alternatives and
local whole-edge incidences. In particular two same-species
nonconsecutive centers are excluded, as are opposite species at the
same label. The arguments apply to positive limiting frequencies and
need no density assumption on either species.

I tested blocks with only one side on a bank, indefinitely long blocks,
and vertices contributing to both a spoke count and a bank count.
The two banks are split at every simultaneous endpoint. With n combined
sides, a finite nonwhole block has n−2 internal T's and two mismatched
ends. Every T belongs to one straight bank for the internal count,
regardless of its other rays. Each block crossing a window boundary
uses a native side in a fixed-width collar. Every side belongs to one
block and a block loses at most two ends. Packing thus bounds all lost
ends by the perimeter times a metric-dependent constant. Its internal
T's inside the square must still be counted. Taking common subsequential
limits per tile is legitimate by bounded local multiplicities.

* A nonpermutation block gives n−4 ≥ 8189 units of D. Permutations give
  at least zero. The identities follow by eliminating the total full
  count F from 2F+H=3 and 3F+Q₄+K+2H+J=5 and substituting the mismatch
  count. In particular 8189e ≤ D ≤ Z ≤ 2/3, and 22000 < 3·8189.
  Thus 11000e < 1 is strict.
* For any cut, one crossing mismatch on a permutation requires a
  crossing on each bank, enough for both ends. Without a cut each
  nonwhole permutation has at least one change on each bank. Allow
  two missing charges per nonpermutation. This gives V ≤ D+2e.
* For nonswaps, even the nonpermutations supply at least two units of
  D each at this cutoff. The weaker end bound D+4e suffices. The
  mirror argument counts each nonswap simple end at most three times.
  The swap classifications, distinct charges at the other ends of
  mirrors and exclusions of simultaneous special triples in the
  earlier audit use only swaps and the periodic alternatives.
  Substitution gives at most 4D+14e+5U+6J+5B+3R+4Q₄ for 1−Z.
  This is ≤ 5Z+14e by the identity for Z and B ≤ W. The weaker
  6Z ≥ 1−16e still forces a positive center.

## Endpoint tests

A matched ray continues to the other endpoints of both sides, since
equal starts have the same length and the two tiles exhaust a
neighborhood at every interior point of their shared side. A repeated
dart therefore counts twice in the native balance. A mismatch has
different labels and cannot repeat a dart. A mismatched start leads
to an outside dart at the opposite end of the same side unless its
bank is a singleton. Only a nonpermutation block can have such a
bank, losing at most two starts per fixed dart, apart from collar
losses. This proves the claimed y and u comparison.

I checked the possibility of overlapping lower bounds for the same
nonwhole side. For one indexed side, the two sets of copies with an L
use at a specified end are both subsets of the u(d)+y(d) nonwhole
copies. Their intersection gives the double-use lower bound.
Each double use joins consecutive changes on one bank. On complete
permutation blocks charge at most the number of changes less one
per bank. Elsewhere charge the earlier change, choosing a traversal
direction, with only bounded side-length boundary loss. Thus
b ≤ C−M+2e. Substitution of M and C ≤ L+U+H₃ leaves the additional
nonpositive term H₃−K−J in the displayed bound.

For an incompatible use, the side at issue starts at an end of its
block. There are at most four such sides counted with incidence.
With two labels the two banks of a permutation start differently
and finish differently, so the change counts have the same parity.
With three or more labels each bank changes at least twice.
Consequently a total of three changes cannot occur, and with two
the mismatch and change pairs coincide. At four or more changes
2(k−2) covers all four incidences. For nonpermutations 2(k−2)+8
covers four even at zero changes. For the individual lower bounds
intersect the L uses with the outside darts reached from the specified
S or U mismatches. The latter lose at most 2e by the singleton-bank
test. The resulting intersections are disjoint as counted incidences
because the indexed L star and outside dart are fixed by the occurrence,
and the two outside labels differ. These estimates do not require
transporting a positive mass across an unbounded block.

## Independent finite verification

The [checker](zero-metric.py) imports the [earlier review's](parity-five-one.py)
map and triangle tests and no search code. It enumerates all strings
of two and three directed label pairs on the 20 darts, with the
adjacent-pair and consecutive-triple exclusions and at most one
mismatch on full triples. It identifies reversed strings with reversed
darts and rotates only full stars. The counts are 130 U, 20 V, 20 L,
120 S and 10 Z, with 175 angle multisets. It tests all 1023 nonempty
center subsets. The 75 passing the two compatibility rules are exactly
the images of the seven cases under the 20 affine label permutations,
exchanging species for multipliers 2 and 3.

The checker builds the 450 columns by name, generating the 50
matched ray pairs independently with repetitions. Each of the 15
cuts uses one representative excluding label 4. Ignoring unlisted
mismatches and allowing all larger T's on the favorable side weakens
the cuts. High vertices are otherwise allowed through the aggregate
counts. The rows use N ≥ 1, which holds at the actual normalization
N = 1. The bound 11000e < 1 is used directly for the witness.
No normalization or e bound on arbitrary solutions of the relaxed
rows is required.

I checked every [multiplier list](../certificates/zero-metric.json)
using signed integer arithmetic, requiring nonnegative weights on
inequalities, positive combined right side h and no positive coefficient
outside stars and e. The table gives the largest ratio of the e
coefficient to h per case. Since every ratio is below 11000, setting
all positively weighted stars to zero violates the combined inequality
for the actual frequencies. Each list therefore forces at least one
of its positive stars' angle equations. The independent angular check
uses exterior angles in units of π, each strictly between zero and one,
with each pentagon summing to two. Every low star then sums to one.
It imposes the center equations, the list disjunctions, failure of
adjacent supplements and failure of the 95 periodic systems.

| Centers | Lists | Largest ratio | Angular result |
|---|---:|---:|---|
| P0 | 38 | 1044890/123 | UNSAT |
| P0Q1 | 52 | 8656 | UNSAT |
| P0Q2 | 56 | 4310 | UNSAT |
| P0P1 | 90 | 6452 | UNSAT |
| P0P1Q2 | 46 | 138668/13 | UNSAT |
| P0P1Q3 | 65 | 1855 | UNSAT |
| P0P1Q2Q4 | 23 | 5659 | UNSAT |

Both commands completed in the locked environment with assertions
enabled, Python 3.12.16 and Z3 4.16.0, no explicit seed or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/zero-metric.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/zero-metric.py

**Defects and repairs.** None in the theorem or its verifier.
An early draft of the independent checker reused a tuple key for a
two-corner star and a matched ray. The column-count assertion caught
this before any certificate was checked. The retained checker tags
ray keys separately.

**Remaining uncertainty.** The angular checks both trust Z3 without
independent UNSAT traces. This does not decide the unrestricted pair
problem or establish that any particular metric tiles.

**Verdict.** Valid under the stated assumptions.
