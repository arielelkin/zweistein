# Independent audit of transported corner parity

18 December 2026. **Verdict valid.** I checked the [transport and
2500-slot reduction](../lemmas/pentagon-corner-parity.md) for complementary
pentagon cycles with distinct lengths, no consecutive supplementary angles,
permutation equalities through the stated combined cutoff and a weight-two
discrepancy on the purified signature. No repair required.

* Subdividing at every vertex makes finitely many intervals in each
  compact region by area packing. The medial arcs on each tile can be
  taken simple and disjoint except at endpoints even with many collinear
  subdivisions. The enclosed face calculation therefore works for every
  closed walk, including repeated edges. Zero flat differences propagate
  the primitive along a native side, and the shared midpoint propagates
  it to any positive overlap. Connectivity along a block follows precisely
  because it stops at simultaneous breaks. There is no need to descend
  the primitive to a torus. Hand reversal preserves sums in characteristic
  two. The square sign argument uses cyclic changes only, and its bank
  multipliers and walk parity are independent of the source of the signs.
* Each discrepancy pair is an edge of just one of the cycles. Choosing
  that word first and orienting the pair as X,B fixes the complement up
  to reversal and rotation. The first test differs at exactly X,B in
  common label order and the second flips only D on both. Both can thus
  use the same primitive. In particular the actual signs in a tile may
  globally flip relative to the table. At a free join the bank sides
  agree, hence the transverse signs agree as both tile corners change.
  An ordinary permutation with agreeing start uses constant signs on
  both banks on that test. Otherwise both banks contain both signs,
  costing at least two interior changes plus the start change.
* Unequal starts in a permutation both end internally. A good T there
  cannot have both a tile agreement and the resulting bank agreement.
  Thus outer starts match whole. Two outer starts force the same slot
  and identical agreeing far corners, violating goodness at their shared
  end. On a closed state walk each state uses one outer flank exactly
  once, hence every join uses one. The four outer labels A,X,C,B in
  order force PX, QC, PB, QA then PX, since the inner flanks have one
  copy of each corresponding label. Reversing travel only reverses this
  permutation. Even nonsimple closed walks have counts divisible by w.
* For a nonfree interior join, either the bank changes or the distinct
  half-fan walk has excess on some test (a tile agreement plus bank
  agreement at size two, or the bank agreement itself at larger size).
  A failed far star has at most 2k side ends, each determining at most
  one transverse start, with k≤5 times positive excess. Thus the path
  count is bounded up to boundary terms by
  4b+d+11x+2p ≤ 48b. Eight oriented states plus two end slots give
  480b residual slots. The physical length of w exceeds D by the strict
  polygon inequality. Hence |j|≤h and the shortened lists have at most
  5h slots. A nonzero difference persists, so positivity requires both
  lists nonempty. The resulting strict bound h>500 gives b=O(R).
* This bounds the number of failed complete blocks only. The cited
  rooted transfer at fixed depth discards failures of bounded size and
  requires only the label identities for all surviving finite equalities.
  In the doubly periodic case replication excludes each fixed failed
  finite block regardless of signing. Strip transfer handles unbounded
  lines. Neither step requires periodic bits or a uniform physical bound.

I replayed the optional binary plane check with the command in the lemma.
The 35 planes split as 5,5,5,5,5,10 in the printed tuple order. Its
indexing tests the gaps before and after each slot and the far gaps of
its two flanks. This optional check is unnecessary for the theorem.
The argument leaves zero and singleton discrepancy unresolved.
