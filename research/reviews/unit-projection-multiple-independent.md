# Hostile review of simultaneous lifts

18 December 2026. **Verdict valid** for the [balanced rank-ten
classification](../lemmas/unit-projection-multiple.md), including the
few-angle corollary. I audited the new arguments, read the imported
projection, support, canonicalization and metric routines and replayed
the two new commands. I relied on the
[earlier review](unit-projection-independent.md) for the imported
projection theorem and the geometric terminal arguments. There is no
second enumeration of all large systems here.

## Attempts to break the proof

* A collision of the projected labels might leave rank too low to
  admit a collapsed basis. But any column vanishing on all collapsed
  rows lifts by repetition to the genuine two-dimensional kernel,
  and a colliding pair with distinct deviations forces its coefficient
  of the second column to vanish. This uses equality of the rational
  kernel dimension to two, obtained from the balanced rank bound and
  the rational-angle exclusion. It does not extend directly to lower
  ranks. Similarly the single-zero guard in the imported projection
  code cannot delete a true triple. That zero originates from the
  chosen nonzero deviation, and three copies cannot sum to zero.
* A choice of increasing second coordinates within one group might
  impose the wrong orientation in a different group. All ordered
  compositions are tried, and there is only one reversal, acting
  simultaneously on every group. Translation by a multiple of the
  first coordinate preserves every within-group difference, even
  when the selected maximal group itself splits.
* In the collapsed basis search, the first pivot of the multiplicity
  vector is nonzero even after deleting the distinguished column.
  Every row annihilates the first-coordinate column, which is nonzero
  at that deletion. Independence is preserved. I checked the omission
  logic when several true rows are dependent. Skipping a dependent
  row retains it for expansion. Omitting an independent false row and
  repeating the support test preserves the positive rows and their
  rank. Unselected rows including previous dependent ones can still
  provide gap conditions. Repetitions in a projected triple are
  expanded as sorted triples, permitting both repeated and different
  labels. In the offset formula the prior groups contribute exactly
  the number of earlier labels minus the number of earlier groups.
  The final lcm is positive even with negative elimination pivots.
* For a chosen true expansion the gap forms are injective by
  differences, and the normalization is nontrivial on the original
  kernel. Thus all true gap rows have codimension one and annihilate
  the actual positive gap vector. Their dependence with positive
  coefficients follows from the enforced multiplicity equation.
  Positive gcd division preserves it with rescaled coefficients.
  Distinct opposite rays remain separate. Until one free gap remains,
  a column with only one weak sign would vanish on the true rows,
  placing a coordinate axis in the kernel, impossible. Choosing either
  sign is therefore valid. The loop mutates its local set by deleting
  earlier candidates, so follow the first true candidate. Its negation
  for a positive pivot is harmless because restriction sends this row
  to zero. Earlier pivot columns remain zero on the residual equations.
  Consequently multiplication by the new positive pivot preserves
  positivity of every earlier pivot, and discarding an earlier equation
  with no negative coefficient is safe. Back substitution in one free
  variable recovers the required rational ray.
* The greater signed count comparison uses the determinant and
  counts the zero magnitude, so the bound in code is nine. A
  projection killing only a pre-existing zero class need not be
  compared. It can introduce duplicates but cannot invalidate
  completeness along a maximizing eligible direction. For the parameter
  loops I checked the upper bound min(9,11−m) and the set of 43 jobs.
  The imported metric test processes every retained system. The four
  terminal records match the earlier certificate in full.
* In the few-angle corollary, a basis covers every label because
  the multiplicity vector belongs to its span. Positive uniform
  splitting gives native differences even at repeated labels by
  changing just one occurrence. For five labels two covering triples
  can share one distinct label or be disjoint with one repetition.
  In both patterns each has a private coefficient one, forcing
  integral coefficients for every other triple in the span. The
  pentagon cannot use all five because the three distinct labels of
  a triple would already exhaust its excess. The equilateral order
  argument then forces the stated 2,2,1 multiplicities.

No defect or repair found. This proof applies only under the
rank hypothesis and does not infer a positive occurrence of the
postulated algebraic set.

## Replays

Locked Conda environment with assertions enabled, no random seed
or timeout. Both completed and matched retained data, including
1,604 systems with SHA-256
`12e26166d3bf1bc07dfad6da40b1d4f2865257602d1e1e336d0b77e1972b1c72`,
two β₄ and two β₈ records, and 1,920 required incidences in the
small regression test. The regression alone would not establish
the higher-dimensional claim.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_multiple_run.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_multiple_verify.py
