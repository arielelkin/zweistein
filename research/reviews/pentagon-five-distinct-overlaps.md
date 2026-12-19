# Independent audit of the pentagon overlap synthesis

18 December 2026. **Verdict valid.** The [synthesis](../lemmas/pentagon-five-distinct-overlaps.md)
gives finite signature reductions for the indicated rows under the
permutation cutoffs, with the rigid XCABD row independent of the metric
cutoff. No repair required.

* I independently generated the normalized words by literal relabeling
  of both words with every permutation of the five or six letters, testing
  cyclic and reversed cyclic membership in each possible species order.
  The four-shared orbit sizes are 2,4,1,2,1,1,1 and the five-shared sizes
  are 5,5,1,1, with exactly the members printed in the lemma. The same
  [check](pentagon-five-distinct-overlaps.py) verifies the three claimed
  common flank substitutions, complementary adjacencies, and the two
  weight-two and one singleton sign patterns. No continuous realizability,
  seed or timeout is involved.

      mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagon-five-distinct-overlaps.py

* For zero, one or two shared labels, the short quotient at 20 identifies
  equal labels exactly and has no further relation by hypothesis. Thus
  the two images both have dimension five, their sum 10,9,8 respectively.
  The short rank corollary uses **formal** dimensions, so longer equalities
  cannot defeat it. Independently, for any pair of slots on one polygon
  remove those labels. Choose three remaining labels of that polygon and
  three private labels of the other. The six moment rows are generically
  independent modulo the removed pair by setting all other slot weights
  to zero and using the two circle triples. Generic positive weights
  therefore work simultaneously and each consecutive pair remains
  independent in a generic annihilating plane. This also directly gives
  the ≤10 projective evaluations used by the short sign test.
* The 160, 32, 2000, computable and 100000 imports have the stated words,
  combined cutoffs and restrictions in their component proofs. I used
  their prior component reviews for the depth searches. The extra mixed
  relation reference concerns exactly two shared lengths and requires its
  own hypotheses. The [separate parity audit](pentagon-corner-parity.md)
  covers the 2500 entry. These are existence transfers even where no bound
  on every block is available.
* To challenge the closing rank I considered tied projections and antipodal
  directions. A nonconstant linear functional takes a given value on at
  most two circle points. Two maximal points are adjacent by the empty
  open higher arc. For a unique maximum the open higher arc above the
  second value contains only the maximum, so either possible runner-up
  bounds an arc to the maximum empty of intervening samples. Strictly
  convex indexed cycles supply distinct directions in cyclic order even
  with reflections. A nonzero intersection vector therefore forces the
  same adjacent pair in two edge-disjoint cycles. This proves rank four,
  including when no positive solution exists. At angular rank ten the
  unique rational angle tuple fixes algebraic unit directions after one
  rotation per tile, and a feasible length ray has a unique positive
  perimeter normalization. Only one isometry class per indexed signature
  can result.

Remaining uncertainty concerns the undecided finite lists and flexible
zero or singleton discrepancy, not these reductions.
