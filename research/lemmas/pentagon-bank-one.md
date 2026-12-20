# The fourth shared side with a single sign test

19 December 2026. [Independent review](../reviews/pentagon-bank-one.md) passed.

Use genuine convex pentagons with length words P = 01234 and
Q = 02415, where all six digits denote distinct lengths. Take
the computable, unevaluated integer N of the
[one-sign transfer argument](pentagon-complement-cycle.md).
Suppose every equality of nonempty lists of lengths with at most
N combined entries is a permutation, with repetitions allowed.
This includes the case of rationally independent length labels.

**Claim.** If the unmarked pair tiles, it admits a doubly periodic
tiling. The witness may have arbitrary contacts and hands and
may omit a species. The proof does not give a bound for N in
decimal form or for all actual bank lengths.

## From long banks to signed stars

In the notation of the [overlap table](pentagon-five-distinct-overlaps.md)
this is AXBCD and YCABD, as one checks by the normalization in the
[seven cases](pentagon-bank-more.md). Use their singleton and
whole-edge escapes first. For the remaining argument choose an
[angularly purified](finite-angular-signatures.md) witness for the
same shapes. Write Nₜ for the tile count in squares of side R.
Work up to O(R) errors.

Use the counting conclusion of the [transfer proof](pentagon-complement-cycle.md)
through its inequality b = O(R). In these squares only O(R) complete
blocks are nonpermutations, and only O(R) of the permutation blocks
have positive signed slack. For the sign test (one class is 0,1,3)
the sum of physical star excesses is O(R). These statements also
follow by summing the mixed-parity inequalities after allowing
at most two units of failure for each nonpermutation block. The
number of cut blocks crossing the boundary of the square is O(R)
by packing in a bounded collar, as each crossing uses a side there.
This includes line and ray blocks. No bound on their *incidences*
is needed. The sign assignments on unused label 6 in the script
just repeat the test.

Take subsequential limits of all counts per tile. The number of
mismatched rays has positive lower density by
[unequal starts](mismatch-density.md). The necessary conditions of
[mixed parities](bank-parities.md) and [the swap test](pentagon-bank-more.md)
remain true, as can be checked directly.

* Only positive star types are used. The star excess argument
  bounds them by four sectors at a full star, three at a half-fan.
  The angle and corner counts apply without change.
* The opposite endpoint of each single side is at bounded distance.
  Thus all dart balances for whole and nonwhole sides survive. A
  mismatched ray beginning a nonpermutation, cut or exceptional
  block is charged only at that end. There are O(R) such charges.
  All other mismatches give the two first interior joins and the
  tests of sign inclusion. For an outside dart the other endpoint
  is either another outside dart or in a mismatched ray.
* For every binary partition of labels the end count of differing
  signs is at most the number of interior changes, up to two units
  per exceptional or cut block. The residual inequality after
  counting two-by-two swaps also loses at most four units per
  exceptional or cut block since all the residual join terms are
  nonnegative. Swaps have bounded diameter.

Thus these tests apply even if an unbounded family of long exceptional
banks accounts for a positive density of interior joins.

## A geometric exclusion

Use angular indices 0 through 9 and units of π as before. The
following five equations cannot all hold on closed pentagons.

    a₀ + a₄ + a₅ = 1
    a₀ + a₁ + a₈ = a₁ + a₂ + a₆ = 2
    a₂ + a₃ + a₉ = a₃ + a₄ + a₇ = 2

Orient both words counterclockwise, beginning along label 0 at
heading zero. Write uᵢ for the increasing heading of P side i in
units of π. Thus uᵢ−uᵢ₋₁ = 1−aᵢ, using u₅ = 2 and a₀ at the
wrap. The turns of Q at indices 6,7,8,9 are one minus the sum of
the two successive P turns at (1,2), (3,4), (0,1), (2,3) respectively.
Its headings in order are therefore

    0, 1−u₂, 2−u₄, 1−u₁, 2−u₃.

Put Eᵢ = exp(iπuᵢ), using the imaginary unit in the exponential.
Reflect the Q closure equation in the initial line and subtract
it from P closure. Writing L for the lengths by label gives

    2L₁E₁ + 2L₂E₂ + (L₃−L₅)E₃ = 0.

But 0 < u₃−u₂ < u₃−u₁ < 1 since a₂+a₃ = 2−a₉ > 1. Thus
E₁,E₂ lie strictly on the same side of the line through E₃ and
the origin. Projecting normally to that line contradicts positivity.
Use also all images under label permutations preserving the two
unoriented cycles as an unordered pair. There are four systems in
this orbit. All ten unordered corner-label pairs are different,
so tracking the induced action on corners is unambiguous.

## Coverage

Use the [data](../certificates/pentagon-bank-one.json) with exactly
the zero-based star projection and conditional cell conventions of
[the seven cases](pentagon-bank-more.md). The [replay](../searches/pentagon_bank_one.py)
uses 2324 stars, 2110 after endpoint tests. It checks that positive
weight outside the indicated 787 is impossible even without the
star-angle implications. It checks the 39 cells, with 19 four-face
and 20 six-face lists, 322 whole, 60 two-by-two and 16 three-by-three
blocks. Each suffices under its angle equations by the mixed-parity
flat development proof. The length hypothesis more than covers
the proper prefix tests.

Run the same two-solver support elimination as for 01342 in the
seven cases. Exclude all 39 cell systems and all four geometrically
impossible systems in the angular solver. Every support it returns
is infeasible for the count solver and eventually the angular
solver returns UNSAT. The original run made 269 core exclusions.
The precise core choices and count are immaterial. This completes
the conditional implication.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_bank_one.py

The replay used the repository lock with Python 3.12.16 and Z3
4.16.0, assertions enabled, no explicit seed or timeout. No independent
UNSAT proof trace. The cells were discovered by alternating support
queries, the copy search and relabeling as in the seven cases. Early
failed or timed out combined-solver runs are discarded. No new
realizable metric or novelty claim.
