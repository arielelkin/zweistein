# A fixed mixed pair on one same-hand slot

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species array](heading-two-species.md), [fixed-slot test](heading-one-fixed-slot.md), [six-tile realization](heading-array-realization.md), [arc cancellation](heading-variable-cap.md) and [row cut](heading-species-row-shifts.md). No computation or particular plane tiling.

Suppose **every j match exchanges species** on a same-hand slot j. Then there is a periodic alternative, regardless of the partners at i,k.

The fixed-slot test already applies unless all physical selected headings agree after rotation and the i and k midpoints coincide between species when the two k midpoints are aligned at zero. Use these coordinates. Denote the common i midpoint by M and the two j midpoints by N_0,N_1. Use the seam traversal giving upper steps i then j. Encode species by signs −1,1. The upper and lower triples are

    (p_{t−1}, −p_t, p_t),       (−q_t, q_t, −q_{t+1})     for equal hands,
    (p_{t−1}, −p_t, p_t),       (q_{t−1}, −q_t, q_t)      for opposite hands,

where p,q record the second species sign of every j pair in the traversal direction. The column indices align at corresponding j steps. Reversing traversal only reverses the word and negates its signs. In the first upper tile frame the displacement from one k midpoint to the next is always 2M−N_0−N_1, independent of all signs. The frames across i,j negate. Thus the positions of all six frames with origin at k are fixed in the two triples. For example the intervening upper k origin is 2M from the first one.

## Nonidentical i,k caps

Consider the cap on the side of the i,k midpoint chord away from j. Assume its two possible shapes differ. The coefficient A of the first upper sign in the oriented boundary arc from k to i at fixed placement is nonzero as a polygonal chain, since the endpoints are fixed and different simple cap boundaries cannot have equal oriented chain. Throughout, take each polygon's *physical* counterclockwise arcs with the appropriate endpoints, so a reflection reverses all boundary orientations together.

By six-arc cancellation the sum of the three upper chains and the three lower chains is zero. Each upper chain depends on only one binary sign, hence the upper sum is a fixed constant plus A p_{t−1}+B p_t for fixed chain coefficients A,B. Translate each comparison back to its initial k midpoint and use the same frame throughout the seam (the two-step orientation repeats). For equal hands, a half-turn about the halfway point of the two k origins exchanges the banks in reversed order, giving the corresponding lower expression with the transformed coefficients and inputs −q_{t+1},−q_t. For opposite hands the k displacement is fixed under reflection in the k tangent, by equality of the two bank displacements in the common frame. The reflection through the initial k midpoint along this tangent exchanges the banks in the same order, giving transformed coefficients with inputs q_{t−1},q_t. The transformations of chains, including the orientation convention, square to the identity.

Project the equation to one eigenspace of the transformation where A has nonzero projection and then apply a linear functional nonzero there. Rescaling gives, for fixed real c,K and sign s,

    p_{t−1}+s q_{t+1} + c(p_t+s q_t) = K    for equal hands,
    p_{t−1}+s q_{t−1} + c(p_t+s q_t) = K    for opposite hands.

The only finite-dimensional linear algebra needed is on the span of the finitely many coefficients and their images. For opposite hands the word p+s q on the alphabet {−2,0,2} is constant or alternating, since the recurrence is affine and a monotone affine map squared has no nontrivial finite cycles. In the alternating case, if either extremal value occurs, it pins both signs on that parity. On the other parity either both signs are pinned or q=−s p. Thus across such a seam q is obtained from p by multiplication by a sign word of period dividing two.

For equal hands write r_t=p_{t−1}+s q_{t+1} and b_t=p_t+s q_t. If c=0 or either sequence is constant, a constant r_t or b_t gives the desired relation directly, up to shift or constant words. Otherwise two distinct pairs of values give |c| in {1/2,1,2}. If |c|=2 then r_t spans the two extreme values and only these, so q_{t+1}=s p_{t−1}. If |c|=1/2 the same argument gives q_t=s p_t. For c=1 or −1 factor the equation as

    D_t + c D_{t+1} = K,      D_t=p_{t−1}+c s q_t.

Again D is constant or alternating, and q is obtained by a shift and a 2-periodic sign multiplier. These relations are invertible up to the harmless choices on constant words. Under composition in either traversal direction only finitely many row words occur up to shift, since 2-periodic sign masks stay 2-periodic under shifts and reversal. Include the row hand and slot phase. A repeated row yields the period.

## Identical caps

Choose a common interior point of the two models near the open i,k chord and use that point for the three spokes instead of the centroid. Each such face is constructed exactly as before, and the sector between the i,k spokes away from j is now identical in the two models. If an i or k match must preserve species due to unequal lengths, the conclusion is immediate. For i preservation the row alternates fixed pair choices periodically (successive j steps change the bit and i steps preserve it). For k preservation x=y and x'=y' in the seam notation determine the entire lower row from the upper one by shift and possible complement. In either case rows repeat. Thus assume all three selected lengths agree between species.

Retain the hand sequence of rows and align j columns through the array. Copy the ordered species pair at one fixed column of each row horizontally to all its columns. At any seam every face now has the original species on the upper and lower j pairs of that fixed comparison, and matches the original positions in the chosen coordinates. Only the two other sectors may have changed species. They are exactly the identical cap sectors between i,k, so the same physical disk realizes the new list with the new interior spokes. Gluing these disks as in six-tile realization gives a horizontal period. No assertion that arbitrary rearrangements of species preserve a tiling is needed.
