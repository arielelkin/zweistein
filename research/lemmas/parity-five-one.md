# One discrepant label on complementary pentagons

19 December 2026. [Independent review](../reviews/parity-five-one.md) passed. No new metric
or priority claim.

Take two genuine convex pentagons with cyclic side words P = 01234,
Q = 02413, five distinct lengths with the same labels on both.
Require every equality of two nonempty lists of lengths with at most

    N = 2^(10^7)

combined terms, allowing repetitions, to be a permutation.

**Claim.** If the discrepancy space G defined in [the two-label case](parity-five.md)
contains a singleton, tileability implies existence of a doubly periodic
tiling. Both the purified angular signature and the weaker positive
limiting frequency formulation there work. All contacts, hands and
omissions are allowed. Together the two results cover every nonzero
G at this larger cutoff, in particular with rationally independent
lengths. No upper bound on actual block lengths is asserted.

## One sign test

Use the singleton escape and preparation of the witness in the
two-label proof. We can assume no consecutive supplementary angles
and choose a tiling with even corner bits m at every vertex.
Rotate the label names to put the discrepant label at 3. With the
same encoding as before, the P and Q potentials are r and r XOR 8,
where r is even and below 32. Use the transported test with effective
signs 20 and 28, respectively, and ordinary label bits u = r XOR 20.
Each polygon changes four times. Compare signs across a corner by
effective signs, and within a block by u.

In squares of side R count per tile, passing to subsequential limits.
Write B for the frequency of complete nonpermutation blocks. Since
each has more than N sides combined, B ≤ 5/N. Write D for the
frequency of complete permutation blocks failing equality on the
sign test, and X for total walk excess per tile. The
[short sign count](short-sign-cutoff.md) and
[transport](pentagon-corner-parity.md) give

    X + 2D ≤ 2B.

Indeed every permutation block pays at least two changes and each
failing one pays at least four. The complete blocks omitted from
that payment have frequency B. Cut and unbounded blocks number O(R)
by packing in a collar. Their **ends** contribute zero in the limit,
with no restriction on the number of their internal joins.

A good star has zero excess. As in [mixed parities](bank-parities.md)
it has one event for a full triple or two-sector half-fan, and none
for a full quadruple or three-sector half-fan. Events are effective
corner agreements, u differences on rays between native corners and
u agreement on the outsides of a half-fan. Other stars are bad. The
total number of native sectors at bad stars per tile is at most
5X ≤ 10B, since k sectors have excess at least k−4 and bad stars
have excess at least one. A mismatch starts a block on two different
labels. The frequency of mismatch ends of complete blocks outside
the permutations paying exactly two is at most 2(B+D) ≤ 4B.

## A finite count system

For the given r and actual angles keep the good stars satisfying
their angle sums, before any endpoint pruning. Include all the
[mixed-parity](bank-parities.md) linear count constraints with
nonnegative species proportions summing to one, and the
[swap constraints](pentagon-bank-more.md). Do not require positive
mismatch frequency. Length comparisons and corner sums here use
only the given words and fixed stars. The unknowns are nonnegative
real counts per tile. There are no unknown angles in this particular
linear program.

Use the following additional variables. A tile chooses one star
and one sector position in it for each of its five corners, with
the correct corner index. Record at the two side ends there

* the opposite dart at a whole match,
* M at a mismatch,
* T at an outside dart of a half-fan.

The sector orientation determines which entry is on the side to
the preceding corner and which on the side to the next. Across a
side a whole mate dart must become its flip. M must meet T, with
the u difference of the outside labels at T no greater than the
difference at M. T can also meet T. Use one variable per such
five-corner choice satisfying these side conditions cyclically.
For every good star and every sector position in it require the
sum of choice variables using that position to equal its star
count. Canonicalizing a star up to reversal and full rotation
causes no problem, since each occurrence can be indexed in any
one of its canonical ways.

These extra conditions describe only individual tiles. On a
permutation block paying exactly two, M must lead to a first
interior join. When u agrees at the end it is constant throughout
the block, giving the required difference comparison. This proves
the local necessity used in the approximation below.

## Uniform bound for the error

Allow a common additive tolerance e ≥ 0 on every scalar equation
or inequality above except nonnegativity. Equalities have error
at most e in absolute value. Use the integer rows as displayed
in the cited count systems, with each occurrence counted once
including multiplicities. There is a feasible solution with
e ≤ 10^5/N. Here are details accounting for the unbounded blocks.

Take the true species frequencies and frequencies of the indicated
good stars, keeping swap variables only for actual two-by-two
swaps with good ends and joins. Take five-corner choice frequencies
only from tiles avoiding bad stars and the exceptional mismatches
counted above. Pass to further subsequences as needed. At most
10B + 2·4B = 18B tiles per tile are omitted in this last step,
losing at most 90B sector incidences. Thus all choice equations
hold within 90B. The following loose bound suffices for the other
rows.

* Corner and side balances before deleting bad stars hold exactly
  in the limit by bounded side length. In the label cut inequalities
  the two ends of a permutation block can contribute at most the
  interior changes on that cut. Allow 2B for the other ends.
  The same bound works for the number of mismatches versus joins.
  For the first-join inequalities allow 4B for exceptional mismatch
  ends. Outside terms that remain uncharged only help. Deleting bad
  stars costs at most four units per deleted sector in each row.
* The residual swap counts are nonnegative because only actual
  retained swaps are subtracted. Before deleting bad stars and
  using all swaps, each remaining permutation block has at least
  four joins for its two ends unless it is whole. The other
  complete blocks cost at most 4B in the bound requiring residual
  joins to be at least twice residual mismatch ends. At most 10B
  swaps per tile are discarded since each uses a bad ray or a bad
  outside pair, and a k-sector star has at most k such positions
  altogether. Restoring those swaps to the residual costs at most
  four per swap. Deleting bad star incidences costs at most four
  per sector.

Thus 200B suffices, below the stated tolerance. All boundary errors
vanish for each fixed metric before using N. The cut inequalities
count internal joins of cut blocks favorably and lose only their
ends, just as in [the four-shared calculation](pentagon-bank-one.md).

In fact the exact system with e = 0 is feasible. To see the size
bound explicitly put inequalities into equality form by nonnegative
slacks and split tolerant equations into two inequalities. There
are fewer than 100000 rows. The enumeration below gives at most
8868 good stars, each with at most four sector positions. This
uses at most 70944 rows for all choice constraints. The other
counts use fewer than 5000 rows even after doubling. They involve
the ten indices, two species, at most 210 unordered whole dart
pairs, 20 side balances, 63 cuts, at most two difference masks for
each of 20 darts, at most 210 residual end and 210 residual join
counts, normalization and the two aggregate join inequalities.
All entries and right sides are integers of absolute value at
most 100 by the at most four sectors per star, two ends and two
joins per swap and the displayed coefficients.

Minimize e. A feasible standard-form linear program bounded below
has an optimal basic feasible solution, after deleting dependent
rows. By Cramer's rule any positive optimum is at least

    1 / (100 · sqrt(100000))^100000 > 2^(−2000000),

using the determinant bound by column norms. This is larger than
10^5/N. The number of five-corner choices need not be small. Only
the row bound enters.

## Excluding all exact supports outside periodic systems

The replay uses [the 85 checked cells](parity-five.md) and ten
additional angle pairs. These last are two P triangles centered
at names 0 and 3, with their images under the 20 relabelings
preserving the unordered pair of unoriented cycles. Their centers
are nonconsecutive in the majority species. Each pair suffices by
the four-face torus in [complementary cycles](pentagon-complementary-whole.md).

Take the support of an exact solution, namely the positive stars.
The support survives endpoint pruning. Indeed the choice equations
supply an entire cyclic sequence of supported sector positions around
a tile for every supported position. They give the required flipped
whole mates, outside darts and first-join comparisons in both
directions. The count system after pruning still has a solution,
since a positive swap uses only positive ends and joins. A full
triple occurs, because angle and corner sums give full triple
frequency equal to one plus three-sector half-fan frequency.
There is no need to assume either species or a mismatch has positive
frequency.

The [replay](../searches/parity-five-one.py) uses the two-solver
method of [the seven cases](pentagon-bank-more.md). Its angular
solver omits both mismatch positivity and the ten index coverage
constraints. It requires the full triple, endpoint support
conditions and failure of all 95 sufficient systems. It also
requires each supported sector to complete around its tile through
supported sectors. For this last test it forgets the u comparison,
retaining just the states T, M and whole mate darts. Starting
with the state toward the next corner, propagate possible states
through four further corners and require closure against the
state toward the preceding corner. The first dart encoding a
sector goes toward the next corner precisely when its direction
is +1. The count solver imposes the mixed-parity counts and
swaps without the auxiliary five-corner variables or any required
positive species or mismatches. Thus together the tests retain
every possible exact support outside the 95 systems.

Use the four relabelings fixing 3 to reduce r. When exchanging
species first take r XOR 8 as the new initial potential, then
relabel and normalize its bit at 0. This preserves the singleton
discrepancy. The chosen test is always available in the new names.

    orbit             stars   after endpoint tests
    0 8                1454      1296
    2 12 24 30         1250      1113
    4 10 16 22         2617      1519
    6 14 18 26         1357       857
    20                 8868      1093
    28                 2006      1784

All six final angular results are UNSAT after excluding only
supports whose count assumptions give UNSAT cores. This proves
the conditional implication. The replay uses the repository lock,
Python 3.12.16 and Z3 4.16.0 with assertions enabled, no explicit
seed or timeout and no independent proof trace for UNSAT.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/parity-five-one.py

Earlier timed, split and interrupted queries and a preliminary
tile test with reversed side conventions are discarded reconnaissance.
This argument gives no criterion for G zero, no assertion that
any of the formal systems has a metric realization, and no
conclusion about short nonpermutation relations.
