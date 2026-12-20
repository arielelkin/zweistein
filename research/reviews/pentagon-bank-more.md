# Independent audit of seven pentagon overlaps

19 December 2026. **Verdict valid**, subject to the cited dependencies
and exact linear real arithmetic in Z3.

## Claim and hypotheses

I reviewed [the seven-row lemma](../lemmas/pentagon-bank-more.md).
For two genuine convex pentagons of length words 01234 and one word
below, every equality between nonempty length sums with at most the
listed number of sides combined must be a permutation, allowing
repetitions. If they tile the plane they admit a doubly periodic tiling.
The initial tiling can have partial contacts and reflected tiles, and
either species may be absent.

| Second word | Original name | Cutoff | Sign tests | All stars | Local | Projected | Cells | Uncovered |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 01243 | XABCD | 160 | 12 | 402 | 324 | 324 | 21 | UNSAT |
| 01245 | YABCD | 160 | 10 | 388 | 310 | 310 | 12 | UNSAT |
| 01325 | YADBC | 32 | 10 | 138 | 100 | 100 | 10 | UNSAT |
| 01342 | XABDC | 100000 | 8 | 1031 | 889 | 373 | 32 | UNSAT |
| 01345 | YCBAD | 32 | 10 | 242 | 158 | 158 | 6 | UNSAT |
| 01352 | YABDC | 2000 | 6 | 647 | 537 | 192 | 20 | UNSAT |
| 01452 | YACDB | 160 | 6 | 402 | 324 | 134 | 18 | UNSAT |

I minimized over both species orders and all independent readings
of AXBCD and the original second word, naming the first word 01234
and the private letter 5. The three 160 rows have flank forms
BCDAX/DCBAX, BCDAX/DCBAY and AXBCD/BYACD in table order. The
two 32 rows use the final four-row test in the same
[reviewed common-flank argument](pentagon-common-flanks-cutoff.md).
The [swap](pentagon-flank-swap.md) and [depth](pentagon-flank-depth.md)
bounds use six and five lengths respectively, with exactly the listed
hypotheses after removing adjacent supplementary angles. The reductions
need one bounded-block witness. They make no assertion about block
lengths in arbitrary tilings.

## Attempts to invalidate necessity

* I checked the order of exclusions. Adjacent supplementary angles or
  any singleton tiling give the cited periodic singleton, and the
  [whole-edge result](pentagons-distinct-whole.md) applies to any
  whole-edge witness since each word has five distinct letters. In the
  remaining case the [uniform occurrence argument](two-type-uniform-density-review.md)
  forces both species proportions positive in every limiting count.
  A sparse family of partial contacts cannot invalidate the mismatch
  condition. Each nonwhole block has two mismatched ends because equal
  starts already exhaust a block. Bounded diameter places all blocks
  meeting the square within reach of its enlarged square. The extra
  collar contains only O(R) incidences. If mismatches have zero limiting
  density, fixed-radius neighborhoods of these blocks have area o(R²).
  This gives clean disks with radii tending to infinity. Rooting at a
  central tile, finite choices across each whole side and packing give
  a diagonal subsequence of rooted patches covering each fixed disk.
  The resulting whole-edge tiling contradicts the exclusion.
* The [mixed-parity count](bank-parities.md) needs four sign changes
  per species on each simultaneous test. Repeated tests due to dummy
  coordinates do no harm. On a permutation block, a mixed sign on one
  bank forces at least one internal change on each bank. Equality in
  the two-end bound therefore forces opposite starting signs and one
  change per bank. Summing the nonnegative slacks and star excesses
  leaves only perimeter error. This gives the first-join inclusion
  even for distinct labels indistinguishable by these tests. Each
  dart charged at the first join is a distinct occurrence. Reversing
  this incidence from a T allows another T or the mismatch with the
  inclusion reversed. Bounded multiplicity permits passing these
  requirements to positive frequencies. Subtracting the corner count
  from twice the angle sum in units of π gives F₃−H₃=1 per tile for
  full triples and three-sector half-fans. Hence a full triple occurs.
* I tried to use a repeated end type, opposite hands, or coincident
  joins to defeat the swap constraints. A two-by-two nonwhole block
  must read xy against yx with x and y distinct. A repeated label
  would give a simultaneous internal breakpoint. A bank leaving at x
  reaches the y dart at the far end, so the join is precisely between
  the flips of those darts. The other bank is forced too. Reflection
  and changing the starting end preserve the unordered data. The two
  T's occur at distinct positions even if their types agree. A T may
  start another partial block on a spoke, contributing separately to
  the mismatches there. Repeated end or join types consume two units
  of that type. If S is total swap frequency, the residual inequality
  is T+2S ≥ 2M, since a remaining pair of k-side banks gives 2(k−1)
  joins for two ends with k≥3. Every positive swap frequency requires
  positive frequencies of its two end and two join types.

## Independent finite checks

The [verifier](pentagon-bank-more.py) extends the previous
[hostile verifier](bank-parities.py) and reads only the
[seven lists](../certificates/pentagon-bank-more.json). It encodes
oriented sectors by species and ordered adjacent labels. It directly
tests 20²+2·20³+20⁴ sequences per row before reducing by simultaneous
reversal and full-star rotation. It checks the adjacent supplementary
exclusions and repeatedly removes missing opposite incidences. For
the supplied projection IDs it converts each surviving orbit to the
least cyclic index encoding, checking injectivity. Before imposing
any star angle implication it verified UNSAT for positive mass outside
each of the three supplied projections.

The model uses one species fraction strictly between zero and one,
nonnegative real star and swap frequencies, ten real angles in (0,1)
with pentagon sums three and no adjacent supplementary pair, and all
63 cuts of seven letters up to complement. It includes the mixed-parity
incidences, first-join bounds and the swap tests above. Nonwhole dart
balance follows by subtracting whole incidences from native counts.
Six queries directly require positive stars to satisfy their angle
sums and every cell to fail at least one sum.

For 01342 the independent Boolean search uses the lemma's necessary
support implications and the same cell failures. At each candidate
support the count solver sets the absent stars to zero and allows
**any subset** of the remaining stars to have positive mass. Every
such query returned UNSAT. Negating the core of zero assumptions
therefore removes only impossible supports. The final angular query
returned UNSAT. This also checks the conclusion without relying on
any positive assumptions in the author's core extraction. A slower
preliminary direct 01342 run was stopped and discarded.

I traced all banks before pairing them, checking uniqueness of each
corner per face, use of each side once, four distinct side ends per
block, matching opposite ends, equal multisets and unequal multisets
for every pair of nonempty proper prefixes. I obtained 104 four-face
and 15 six-face cells with 880 whole, 158 double and 23 triple blocks.
Proper prefix pairs have at most four combined sides, inside every
cutoff. Thus each splice closes its half-fan against a unique opposite
side interior. All full links are cycles and each angular system gives
flat links. The compact flat surface argument on any component gives
a translation lattice on passing to the oriented cover if necessary.

Replay with assertions enabled in the repository lock, Python 3.12.16
and Z3 4.16.0, default settings, no timeout or seed override.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon-bank-more.py

## Defects, repairs and limits

No defects found and no repairs required. Both encodings trust Z3
without a separate checked UNSAT trace. I used the cited cutoff,
singleton and whole-edge results as dependencies. This review proves
no metric realization of a cell, no additional overlap cases and no
conclusion for unrestricted short length identities.
