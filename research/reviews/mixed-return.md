# Hostile review of the mixed return bound

18 December 2026. **Verdict valid**, subject to the stated trust in exact Z3 decisions.

I checked [the mixed lemma](../lemmas/mixed-return.md) and its three linked
scripts. The claim needs a common λ > 1, whole child copies of a genuine
pentagon P and genuine n-gon Q with n ≥ 6, both present in each of the
two images. It allows arbitrary hands and partial contacts. Unless one
species tiles periodically alone, each image needs at least eight children
and λ² ≥ 8. Positive irrational quadratic area inflation with positive
conjugate forces the positivity of all four counts by the determinant
and off-diagonal argument. No converse or claim on general tilings follows.

* I checked the [forest gate and seam identities](../lemmas/six-child-topology-substitution-consequences.md)
  and [ear walk](../lemmas/ear-pair.md) in this setting. Both images contain
  a child with the parent's side count. Substituting 5F+(n−5)d for the
  summed side count gives exactly the stated defect. I tried repeated
  appearances of boundary tiles, chords and point-only contacts.
  Intermediate sectors at a boundary node count in the walk even for
  point contacts. If the walk repeats a vertex, h ≥ s+1 so a spanning
  tree suffices. For two boundary tiles their separating line fills
  both parent halves by convexity, leaving no center. Counting the edges
  incident with interior vertices once, plus interior-interior edges once
  more, gives the stated contradictions for m ≥ 2. At equality the
  center uses distinct full neighbors. The unique missing spoke in the
  pentagonal seven-child center forces the ear, since all internal faces
  of the adjacency graph are triangles. No metric matching restriction
  has been imposed before full contacts are forced.
* I checked the cycle words by following each seam in both directions.
  The four ear orbits have sizes 1,2,2,1. Removing the extra digit run
  of Q preserves every lowercase incidence even for a four-neighbor
  Q. Cancelling by occurrence gives precisely the permutation tested,
  also with repeated values. Native P can be freely indexed at the
  center. Each other P independently ranges over all ten words.
* For central Q, ring word slots 1,2 face the next child and 3,4
  the preceding one. Center slot i+1 touches slots 2 of i and 3 of
  i+1. The inverse lookup by **edge** in the script handles reflected
  centers. The strict multiplier bound follows after both six-child
  failures, using the smaller native area. I replayed all three commands
  in the lemma with certificate output to a temporary directory.
  All prefix counts matched and the hexagon JSON matched byte for byte.
  Grouping the rows by the set of ring words gave 12 pure F and
  372,30,30 mixed with 04321,21043,32104 respectively. There is no
  independent UNSAT proof trace. The scripts reject UNKNOWN with
  assertions, which must be enabled.
* I tested the final reduction against arbitrary ring order.
  Reversing the cycle and negating native P indices sends 32104 to
  21043 while fixing F. Both incoming seams have length 3 in slot
  notation and the outgoing ones have slots 1 and 0, proving equality
  independently of alternation. In this normalization the two exposed
  side lengths per parent edge comprise one unit and one of u,v.
  Hence the spread contracts as claimed. The diagonal leaves a convex
  quadrilateral whose sides from 2 and 0 to the opposite base have equal
  length and equal base angles, so reflection exchanges 2 and 0 in
  the entire pentagon. With equal exposed angles the parent sum gives
  120 degrees and the pentagon sum gives 60 at slot 1. This invokes
  the [adjacent supplementary escape](../lemmas/two-angle-pentagon-pair-cairo-reduction.md).
  In the remaining uniform-exposure cases the center lengths all use
  slot 2 so the hexagon really is regular.

No defect or repair. The arithmetic bound alone offers no construction
or recognizability statement at or above eight.
