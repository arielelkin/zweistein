# Independent hostile review of the right-profile heading moments

18 December 2026. **Valid as a conditional necessary test and finite
solver-status experiment.** I reviewed the [statement and replay](../searches/right-heading-moments.md)
and [implementation](../searches/right-heading-moments.py).

The hypotheses are the indexed `01022` and `01202` native words,
the stated angle ordering, irrational b/π and use of the persistent stars.
The [bounded bank argument](../lemmas/three-angle-pentagon-bounded-banks.md)
gives the one- or two-side longitudinal banks. In the persistent full star
the sole angle multiset is αββ, and in the half fan it is two right
corners. The transverse ray at a half fan is an entire equal-length
contact between the two right sides, with nonright corners at its
other endpoint. It belongs to the join contribution and should not be
added as a separate longitudinal block variable.

I checked the following potential failures.

- Frame indexing and heading uniqueness. A path between tile interiors
  can avoid vertices and cross finitely many positive-length contacts,
  by local finiteness. Along such a crossing, equality of unoriented
  edge directions gives the frame transition in the stated heading
  group. Irrationality makes its integer coefficient unique. An indexing
  chosen on each translation orbit can be lifted since no compact tile
  is invariant under a nonzero translation. For the chart point,
  rationality of b/π would make 2 cos b a rational algebraic integer,
  whereas it equals 6/5.
- Indexed rays and hands. Modulo π/2 the exterior turns at α, β and a
  right corner have coefficients −2, +1 and 0, giving the two edge-word
  arrays in the script. Reversal of an individual ray changes its angle
  by π and retains its heading. In a counterclockwise fan an outgoing
  native side is the lower ray in the direct hand, and the incoming
  side is lower in the reflected hand. The base flow uses the opposite
  clockwise order. Reversing the recorded list gives the native
  counterclockwise fan. Reversing again and replacing each selected
  ray by its mate gives its reflected fan. This covers the reverse beta
  ordering omitted by combinations with replacement, including repeated
  indices. The accumulated sector increments sum to zero.
- Banks. Orient the bank from left to right with the first interior on
  side ε and the other interior on −ε. The native edge points along
  this tangent precisely when the left endpoint is its native initial
  vertex. Thus the start hand is ε if the initial endpoint is first
  and −ε otherwise. The right-end computation reverses that sign
  convention. These are the bank factors in the script. Length guards
  enforce matched totals, and equal initial lengths are correctly excluded
  for two double banks because they split at a simultaneous vertex.
- Each fan ray is consumed once, at a longitudinal endpoint or a
  transverse join. Equivariant indexing justifies summation by unordered
  ray pair and by indexed corner and hand. A transverse mixed contact
  also makes its double bank mixed, since the two joining tiles
  supply its outer endpoints. Plane averages require bounded headings
  and uniform tile and block diameter bounds to discard boundary errors.
- The [one-to-two periods theorem](../lemmas/unrestricted-one-to-two-periods.md)
  can change the species support. Its output can then be purified on
  the torus by [the star inventory argument](../lemmas/three-angle-pentagon-star-inventory.md).
  The stated separate singleton exclusion is necessary.

I ran the three documented commands in the pinned environment. The
crossed-annulus control returned SAT and the angle extrema command
retained all four states for every case. The sweep returned 21 SAT,
11 UNSAT and 12 unknown on the same 44 keys as the historical run.
Rows decisive in both runs agreed. The saved fixed-angle
symbolic-packing baselines and retries contain an UNSAT status for
each of the 13 original weighted UNSAT rows. These files are
solver-status records. I did not extract certificates of infeasibility
or independently prove the prior crown gate.

No code repairs were needed. The review relies on the stated persistent
star scope. A satisfiable evaluation remains a relaxation.
