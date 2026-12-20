# Seven pentagon overlaps with essential subdivisions

19 December 2026. [Independently reviewed](../reviews/pentagon-bank-more.md). No new metric
or priority claim.

Take two genuine convex pentagons. Give each distinct numerical
length its own label. Suppose the side words, up to renaming labels,
independent cyclic shifts and reversals and exchanging species, are
01234 and one word in the table. Impose the indicated cutoff. Every
equality of two nonempty lists of lengths with at most this many
entries **combined**, repetitions allowed, must be a permutation.

    word     old name   cutoff   all   local   projected   cells
    01243    XABCD        160    402     324       324       21
    01245    YABCD        160    388     310       310       12
    01325    YADBC         32    138     100       100       10
    01342    XABDC     100000   1031     889       373       32
    01345    YCBAD         32    242     158       158        6
    01352    YABDC       2000    647     537       192       20
    01452    YACDB        160    402     324       134       18

**Claim.** If the two unmarked shapes tile the plane then they admit
a doubly periodic tiling. This allows partial contacts, reflections
and omission of either species.

The old name uses AXBCD as the first word as in the
[overlap table](pentagon-five-distinct-overlaps.md). Convert by
taking either species first, reversing and rotating both words
independently, renaming the first to 01234, using 5 for any private
letter in the second and minimizing the latter lexicographically.
In particular 02415 and 02413 are outside this result.

## Necessary conditions

If consecutive angles sum to π or either singleton tiles, use the
[periodic singleton result](pentagrid-pentagon-monohedral-filter.md).
If there is a whole-edge witness use the
[distinct-length argument](pentagons-distinct-whole.md). Exclude
these alternatives henceforth. By [common flanks](pentagon-common-flanks-cutoff.md),
[flank swap](pentagon-flank-swap.md) and
[depth four](pentagon-flank-depth.md), respectively for the 32 or
160, 2000 and 100000 cutoffs, take a witness with every straight
block bounded by the stated cutoff, counting sides on both banks.
Its blocks are permutations.

Use all the necessary conditions of [mixed parities](bank-parities.md)
through the numbered list, with the corresponding two words. One may
keep unused letters through label 6 as dummy coordinates. Each row
has sign tests making four changes in each species. Only that property
and permutation blocks enter the incidence argument. The columns
'all' and 'local' count signed stars before and after the endpoint
deletions of that proof. Normalize frequencies by the number of tiles
in growing squares. Both species have positive frequency by
[uniform density](two-type-uniform-density.md). Also impose that
the total weight of mismatched rays is positive.

Indeed, if mismatched ends had frequency zero, the number of nonwhole
blocks intersecting a square would be sublinear in its area along
the chosen subsequence, by the fixed bound on block size. For each
fixed radius the union of neighborhoods of these blocks would then
leave centers of disks of this radius untouched inside large squares.
There are thus arbitrarily large disks with all contacts whole.
Taking a pointed limit gives a whole-edge witness. Equivalently root
at a central tile and use finite branching of connected patches
grown through whole sides, since the incident side and hand fix the
neighbor. Copies meeting any fixed disk have bounded cardinality
by packing and are connected to the root through a slightly enlarged
disk by a path avoiding vertices. This contradicts our exclusions.

## Counting swaps

Let M count mismatched rays by unordered pairs of incident darts,
and T count half-fans by unordered pairs of outside darts. Count
separately the permutation blocks with two sides on each bank.
Introduce one nonnegative variable per possible unordered pair of
their end types, allowing repetitions. Each end must be in M and
both must use the same two different labels. A bank starting at the
dart x must finish at the unique dart z of the other end with label
different from that of x. The internal join on this bank uses the
outside pair flip(x), flip(z). Require both joins to be available.

Subtract the resulting end and join contributions from M and T
with multiplicity. Every residual count is nonnegative. Every
remaining nonwhole block has at least three sides on each bank,
hence at least four joins for its two ends. Require the total
residual T to be at least twice the total residual M. These
conditions pass to the same limit after taking a further
subsequence, as swap sizes are bounded.

## Coverage computation

[The data](../certificates/pentagon-bank-more.json) give for each
word an optional list of zero-based star indices in the sorted
local list, then a list of conditional cells in the mixed-parity
format. For a nonempty index list check that the necessary system
without star angle implications is inconsistent with positive
total weight outside those indices. Only then keep the listed
indices and repeat endpoint pruning. This gives the projected
column. No assumption is made that any retained star can be
realized geometrically.

For each cell use the [checker](../searches/bank-parities-check.py)
to verify the interval pairings, face incidences, links and angle
sums as in the [mixed-parity proof](bank-parities.md). There are
104 four-face and 15 six-face cells, with 880 whole, 158 two-by-two
and 23 three-by-three blocks in all. Their angular systems suffice
by the same flat development argument. The short-length assumption
excludes unintended equalities of proper bank prefixes.

Add to the necessary system the failure of every listed cell,
expressed by at least one of its angle sums being false. In six
rows query this system directly. For 01342 use two exact linear
real solvers with Boolean support variables. A Boolean is true
exactly for a positive star weight. The first solver imposes
the corresponding angle equations, the failure of all cells,
and these support conditions.

* Every index occurs, some ray is mismatched and some full triple
  occurs. Indeed the full triples count per tile equals one plus
  the frequency of three-sector half-fans, by the angle and corner
  counts in the mixed-parity proof.
* For every whole ray the opposite ray is available. For every
  mismatched ray the flip of either dart is available outside
  a half-fan whose set of sign differences is contained in the
  set at that ray. For an outside dart its flip is available at
  another outside dart or at a mismatch with the reverse inclusion.
  These follow from the same first-join condition on good blocks.

The second solver imposes the count constraints without the
star-angle implications. For each support returned by the first
solver the second is queried with its positive and negative
Boolean assignments as assumptions. An UNSAT core rules out a
conjunction of these assignments. Add its negation to the first
solver. This continues to its UNSAT result. Every step rules out
only impossible supports, independently of the order or minimality
of cores. All seven rows gave UNSAT with no uncovered supports.
This proves the claim under the exact SMT checks.

## Replay

Run the [coverage script](../searches/pentagon_bank_more.py) with
assertions enabled from the repository root in the pinned environment
(Python 3.12.16 and Z3 4.16.0). Defaults, no explicit seed or timeout.
No independent UNSAT proof trace is supplied.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_bank_more.py

Discovery used rational supports of the linear system, duplicated
small integer rows and the [copy assignment search](../searches/bank-parities-glue.py),
including relabelings. Each selected cell was rechecked after
excluding whole-side self-folds. Early assignments, timeouts and
alternative solver strategies are discarded reconnaissance. The
discovery process is unnecessary for the proof. Neither the cell
lists nor the projection lists require a minimality assertion.
No metric tiling is inferred from formal angle systems alone.
