# Independent review of the complementary five-length parity test

19 December 2026.

**Claim reviewed.** For genuine unmarked convex pentagons of words
01234 and 02413 with five distinct common lengths and only permutation
sum equalities through 2500 combined terms, a tiling implies a doubly
periodic tiling when the [discrepancy space](../lemmas/parity-five.md)
contains a weight-two class. I checked both definitions of the space,
using the purified signature or the positive-frequency stars of a
single witness along one convergent subsequence.

## Assumptions and attempts to break the argument

* I used the cited periodic singleton classification, the whole-edge
  alternative, uniform density and mismatch density as prior results.
  No positivity restriction applies until both singleton and whole-edge
  possibilities are removed. Supplementary neighbors give a periodic
  singleton. Three consecutive corners summing to two half-turns leave
  exactly such a pair.
* I tested whether a sparse parity violation might persist in a limit
  when several vertices collide or a straight sector disappears.
  The minimum angle makes the set of indexed multisets finite. For any
  fixed radius the number of disjoint interior disks available grows
  quadratically, so a subquadratic number of odd vertices cannot hit
  them all. On expanding clean disks a local placement limit retains
  every tile meeting the limiting vertex after passing to subsequences
  in an enlarged compact neighborhood. Each native corner there belongs
  to a complete converging group of native corners, because both the
  corner index and tile survive. Straight sectors carry zero bit. The
  union stays even, even if the limiting frequencies change. This gives
  the only parity condition on stars used in the medial integration.
* The two cycles partition all ten unordered pairs of labels, so after
  choosing the species with the adjacent support, labeling that edge
  1,2 and reading its cycle fixes the other cycle up to reversal and
  shift. Both potentials have the same bit at 0, which can be set to
  zero simultaneously. On P the two exceptional agreements are at
  40 and 34 respectively. On Q they are at 41 and 24. Across different
  species in a block the integrated primitive has the same value along
  both banks by positive overlaps. Only the ordinary label function
  remains in that comparison. Thus reflections or a nonperiodic
  primitive do not alter any equality test.
* I checked the use of the [corner count](pentagon-corner-parity.md)
  at its numerical threshold. Its residual bound is 480b + O(R) for b
  complete nonpermutation blocks. The four-label cycle has total length
  greater than the fifth length by polygon closure, so h residual terms
  give a nonpermutation identity of at most 5h terms. This forces
  h ≥ 501 per such block and hence b = O(R). Neither the cycle
  cancellation nor the count uses angular purification beyond evenness.
* A potential loophole is a negligible number of exceptional blocks
  contributing many half-fans. Whole and nonwhole dart balances follow
  each individual side over bounded distance. At a mismatched end of
  a good permutation block, each starting side ends at a half-fan,
  and any coordinate agreeing across the starting ray stays constant
  along the block by equality in the variation bound. Exceptions cost
  at most two missing end charges per block. For each cut the adverse
  contribution is at most two, and after removing two-by-two swaps
  the residual inequality loses at most four per exceptional block.
  Interior joins of these blocks can only help those inequalities.
  Boundary crossings also cost O(R) blocks by side packing. This covers
  arbitrarily long banks, including lines.
* Merging 5 with 3 could invalidate a previously sound map. I retested
  the actual five-label lists, tracing each bank separately and checking
  its opposite by the two ray pairings. Each selected list uses each
  native side once, has no fold and has no equal opposite proper
  prefix multisets. All bank lengths are at most three slots, so the
  short-identity hypothesis excludes coincident internal breaks.
  The checked links therefore remain circles of total angle two
  half-turns whenever the indicated sums hold. Flat development of a
  compact component, taking the orientation cover if necessary, gives
  the required periods.

## Independent finite checks

The [audit script](parity-five.py) adapts the previous independent
four-shared-length review and uses the [separate map verifier](bank-parities.py).
It imports no search code. Starting from the 39 supplied lists it uses
all affine permutations of labels modulo five. Multipliers ±1 keep the
species, ±2 exchange them. These are all 20 possibilities, since the
starting label, species and direction of one cycle determine the rest.
The 85 distinct systems have 35 four-face and 50 six-face lists, with
740 whole, 120 two-by-two and 40 three-by-three blocks.

For each even integer from 0 to 30 the audit enumerates all ordered
strings on 20 oriented corners at half-fan sizes two and three and full
sizes three and four, without prefix rejection. It evaluates both scores
before quotienting by mirror reversal and full-star rotation. Both star
counts on every row agree with the lemma, including endpoint pruning.
The independent linear real model uses label pairs for corners, the
15 inequivalent cuts of five labels, first-join inequalities and swap
counts with multiplicity. Whole balances and native counts already
imply the nonwhole dart balances, so the audit omits the latter.
Positive star counts impose the angular equations. Each of the 85
systems is forbidden by a disjunction of failed sums.

Replay with Python 3.12.16 and Z3 4.16.0 in the repository lock,
assertions enabled, no explicit seed or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/parity-five.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/parity-five.py

Both encodings completed all 16 rows with UNSAT. In the first audit
run a loop variable overwrote the printed row identifier after the
potential had been used. I renamed that variable for readable output.
The row counts and solver constraints were unaffected.

**Defects and repairs.** No defect in the lemma or its computation
required repair.

**Remaining uncertainty.** Both checks trust Z3 for UNSAT without a
separate proof trace. The argument does not assert realization of
any system and leaves zero or singleton-generated discrepancy spaces
and additional short length identities open.

**Verdict.** Valid under the stated assumptions.
