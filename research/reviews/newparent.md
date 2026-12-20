# Independent review of separate-hand Hat parents

19 December 2026. **Verdict valid** for the [intact-arc implication](../lemmas/newparent.md) with the clarified support-line case and the separate finite necessity calculation.

## Scope and input check

For simple H(±d), b positive and 0 < d < 90, both finite dissections use the same two available convex classes. Each A and B lies on one piece for that arc. The conclusion is a periodic monohedral escape. I allowed split outer arms, arbitrary seams, different pieces at different arcs, and both hands. The first-supertiling incidence calculation is independent of this implication.

I replayed the source and [independent check](newparent.py) with assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/newparent.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/newparent.py

The second reads only the 25 undeformed placements from the shared recurrence. It measures the signed turns by dot and determinant products and checks opposite directed matches after correcting reflected indices. At a reflected step the counterclockwise traversal starts at its native terminal index. It checks fullness by matching the incident rays and independently sums the angles. The 35 distinct side pairs have two connected components on 28 positions. The 34 corner multisets have rank at least 27 by elimination modulo 101. Their nonzero integral kernel vector of opposite drifts gives the matching upper bound over the reals. The affine origin is the undeformed angle list. Both signs of 90 plus the drift must stay positive, yielding the specified interval. Neither consistency of arbitrary metric data with this patch nor extension to the plane is needed.

## Boundary cases and overlap attempts

At d = 30 the supporting line can contain both h₁ and h₄ despite the intermediate turns. The original justification needed clarification. The chord then closes the chain into a quadrilateral, excluded before using the strict inequality. This is now explicit. For d > 30 the support projection is negative.

Any three internal corners of either arc form an interval of three genuine corners, since no genuine corner can lie within a straight side. With at least five positions a two-corner intersection is consecutive. A₋ with B₋ cannot save enough turn at a single endpoint. In the two-position overlap the central B₋ angle has to be the first A₋ angle, with a reversed match possible only at b = 1. The preceding 120° corner lies at h₀ in either case. The direction interval [60,150−d] on the unused chain forces nondecreasing height, contradicting y(Y) < y(X).

For opposite signs and a B, two common 120° corners would require traversing the intervening wrong α or using at least three edges. Exactly one common endpoint exhausts the turn budget, giving a pentagon. For supplementary slots 0 and 3, the [Type 2 convention](pentagons-six-lengths.md) excludes equality at 0,3 or 2,4 in outgoing lengths. In the B,B case these exclusions force equal first and third lengths and equal final lengths, preventing vertical closure. In the A,B case they force l₂ = 1, l₃ = b, so the closure solution and l₄ ≥ b allow only A₋,B₊. Hence B₋ is alone in its class.

## Last assignment

I tested reuse of the same piece at distant parent corners. At h₀ the first P occupies a flat sector. Every non-triple corner of Q has turn at most 150−d. Thus a 60° gap needs exactly one Q with that angle, leaving less than 30° of turn outside the specified four corners. At h₁₂ the unsplit α₊ needs a different P since the first P uses neither ray along h₀h₁₂. Even an arm ending exactly at h₀ would add positive angle there. Its arm must have length 1 < b and the other arm continues through h₁₁. The two Q at the remaining gaps cannot coincide because there is a unique small corner, and both lie in upward sectors based at nonnegative height. Neither contains the negative-height h₄ of B₋.

The independent checker sums determinants of successive vertices, reducing polynomial numerators by u² + v² = 1. It confirms the opposite-sign pentagon, the B₋ chord bound and the parent area. Their excess for two P and three Q is positive already from v < 1/4. This uses only area additivity and convexity. No bound on piece count is assumed. The d = 0 and split-arc cases remain outside the claim.
