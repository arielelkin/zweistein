# Independent audit of the six-child two-pentagon substitution

18 December 2026. **Valid** subject to exact Z3 linear arithmetic.
[Claim reviewed](../lemmas/wheel-pair.md) covers geometric substitution
rules on both species with a common factor above two and at least one
six-piece image. A species must have adjacent supplementary angles.

I checked the reduction against the reviewed six-child topology and minimum
size lemmas. A reflection in the parent normalization changes no admissible
choice, as the hand of each occurrence is free. Parent cyclic origin and
the entire B labeling are free independently. At least one ring B exists
by the longest edge argument. The center sequence has the same circular
sense as the parent since the five disjoint seams preserve circular order.
The center-facing edge of a ring word runs backwards along the center.
I rebuilt the edge indexing from unordered pairs of vertices, traversed
ring pieces clockwise and imposed contacts on the preceding parent edge,
including the wrap at index zero.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/wheel_pair_check.py

This deterministic locked Python/Z3 check, no limit or seed, covers 20
centers times 20^4 ring completions under that normalization by pruning
infeasible prefixes under the stated linear constraints. It returned
20,242,815,346,460 and matched both the complete JSON list and its three
product sets. It shares the Z3 trust boundary with the producer.

I tried the reversed two-slot case. Reading each ring word backwards from
its apex and relabeling 6↔9 and 7↔8 fixes F and exchanges the two targets.
In the mixed F,76598 case the seams are 6 or 5 versus 8, the center receives
7 or 9 and the boundary receives one of 5,6 plus one of 7,9. Hence scaling
the diameter of the set of parent lengths by λ gives at most that diameter.
With equal legs the quadrilateral's rays at 8 and 9 reflect onto each other
by convexity. The triangle's equal sides then make the full B apex angles
equal. Obtuse 144° feet imply a strictly wider far base, contradicting
the chord computed in the proof.

In the one-slot case I checked the possible minimum ties and partial
contacts. An iterated image need only be a partition, with no cross-parent
compatibility assumptions. The two far endpoints of the child's sides
at the minimum lie strictly inside the large parent sides. A straight
incidence there cannot coexist with the child's positive corner.
Even in a tie a y or z minimum would leave its neighbor unable to take
part in a flat sum. The remaining minimum x forces the 72° sum, and x=72°
already gives adjacent supplements. The mixed-hand right-angle possibility
therefore fails. Uniform hands rotate the seam endpoints and the inner
vertices together, forcing coincident centers. For the directed horizontal
edge the seam from inner vertex to split points down-right at angle −x.
Multiplying the split inequality by positive sin x directly gives
cos(θ+x)>λ cos(36+x). The stated range of 216−y puts its cosine at most
cos(36+x), itself positive. No inverse-trigonometric branch is required.

No defect or repair. The area corollary uses the smallest parent twice,
first to obtain λ>2 and then the seven-child bound. Larger images remain
open. This does not exclude arbitrary pairs or even all small-patch
dissections without iterability.
