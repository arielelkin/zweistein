# A fixed species choice on just one same-hand slot

18 December 2026. Internal analytic proof awaiting independent review. Depends on the triangular array of [two active species](heading-two-species.md) and the repeated-row cut of [row shifts](heading-species-row-shifts.md). No computation or particular plane tiling.

Use the same formal-frame hypotheses and two active species as in the former lemma, without any generic physical heading requirement. Consider a resulting triangular array with same-hand slots i,j and remaining slot k. Write α,β for the differences between B and A in the directed native headings of i,j relative to k, modulo 2π. In model coordinates with directed native k horizontal to the right and its midpoint at zero, let u,v be the differences between B and A in midpoint position of i,j respectively.

The following are necessary exceptions if there is no periodic alternative.

* If every i match preserves species, then **β=0 and u=v=0**.
* If every i match exchanges species, then **β=0 and 2α=0**. If in addition α=0 then **v=0**.

For instance if the two native lengths differ at i then species preservation is automatic. To invoke the result from a starting tiling it suffices to cover all possible remaining-slot choices k in its array reduction. No assertion here requires a fixed rule for either of the other slots.

## Row encoding

Compare the triples x,z,x' and y,w,y' of species bits along the two banks of a seam as in the row shifts proof. Traverse the seam in the direction making the upper order i then j (one may reverse traversal). The lower order is j then i for equal hands and i then j for opposite hands. Let f(t)=t for species preservation and f(t)=1−t for exchange. We have z=f(x), and w=f(y') for equal hands or f(y) for opposite hands. Consecutive comparisons along this seam use the next x' and y' as x and y.

The x sequence alone determines its whole row by this fixed rule. Reading the same row on its other seam uses the interleaved z sequence, a shift and possibly a bit complement in common left-to-right indexing. It suffices on every seam that the y sequence be an integer shift of the x sequence followed by addition modulo two of a 2-periodic mask. Traversing a comparison in reverse does not change this property in common left-to-right coordinates. Such operations compose to operations of the same kind. Thus there are finitely many row words up to shift by whole pairs, including the hand and slot phase. Two sufficiently separated identical rows yield a period by the cited cut.

Here are two sufficient local tests for this property.

1. For equal hands put A=x−y', B=x'−y, or instead put A=x+y'−1, B=x'+y−1. For opposite hands use the corresponding pair with y,y' interchanged. A homogeneous constraint aA+bB=0 in any abelian group with a,b not both zero suffices. Indeed if just one coefficient is nonzero its variable must vanish, giving a shifted copy or complement. Otherwise A=0 iff B=0 since their values lie in {−1,0,1}. Reducing modulo two gives x+y=x'+y' modulo two, a constant mask.
2. For opposite hands put P=x+y and P'=x'+y'. Any affine real relation aP+bP'=c with a,b not both zero suffices. With one nonzero coefficient P is constant. Otherwise an invertible real affine function advances P along the seam. A bi-infinite orbit on the finite set {0,1,2} is periodic with period dividing two by monotonicity of the second iterate. Thus P modulo two is an allowed mask.

## Angles

In the preservation case the i step contributes zero signed difference. The j step contributes x−x' upstairs and y−y' downstairs before multiplying by hand. Hence the heading constraint of the row proof gives

    β [(x−x') − σ(y−y')] = 0,

where σ is +1 for equal hands and −1 for opposite. If β is nonzero, vanishing of one difference is equivalent to vanishing of the other. This gives a constant mask even for β of order two.

In the exchange case the upper i,j differences are 2x−1 and 1−x−x'. For equal hands the lower differences on i,j are 1−2y' and y+y'−1. For opposite hands they are 2y−1 and 1−y−y', with opposite multiplier. The constraint is therefore

    (2α−β) A − β B = 0

using the sum version of test 1. This proves both angular restrictions.

The [real seam turn identity](heading-exact-seam-turn.md) sharpens the exchange exception to **β=α=0**. Indeed use precisely the same constraint with α,β the real lifted differences of i,j relative to k as defined there. Test 1 now applies in the additive group of the reals unless both lifted coefficients vanish. In particular 2α=0 in this group forces α=0. Thus the exchange case also requires v=0 by the argument below.

## Midpoints

It remains to consider β=0 for preservation and α=β=0 for exchange. In either case every step reverses the counterclockwise k tangent. Indeed the only potentially different i headings occur for preservation, where i matches the same species.

Normalize physical vectors by taking the upper first tile's isometry of model vectors as coordinate frame. Write c,d for the native i,j midpoints of species A in k coordinates. On a bank the displacement between consecutive k midpoints in its own first frame is the sum of the two incident native midpoint vectors at the first step minus the corresponding sum at the second step. This follows by adding the displacements through the common midpoint at each whole match. The lower first frame in upper coordinates is −Id for equal hands or R, reflection across the k direction, for opposite hands. Indeed the directed counterclockwise k tangents are opposite and conversion to native traversal introduces the hand factor.

For preservation the upper displacement is

    2(c+xu) − 2d − (x+x')v.

For equal hands the lower displacement in upper coordinates is the same expression with x replaced by y' and x' by y, since the step order reverses and so does the frame. Equality gives (2u−v)A−vB=0 with the difference version of test 1. For opposite hands the lower expression is R applied to the upper formula with x,x' replaced by y,y'. Project along k to get the same test using parallel components only. If those both vanish, projection normal to k gives

    (2u−v)_normal P − v_normal P' = −4(c−d)_normal.

Thus unless u=v=0, test 1 or 2 always applies.

For exchange with α=β=0 the upper displacement is

    2c + u − 2d − (1−x+x')v.

For equal hands the lower displacement in upper coordinates is 2c+u−2d−(1+y−y')v. Equality when v≠0 forces x−x'=y'−y, giving a constant mask. For opposite hands the lower displacement is R applied to the upper formula with x,x' replaced by y,y'. The parallel component if v_parallel≠0 gives x−x'=y−y'. Otherwise when v_normal≠0 the normal component gives test 2 with left side proportional to P−P'. This proves the claimed exceptions.

The coincidences left open by this result need not themselves admit tilings. In particular equal midpoint data alone do not control the remaining unselected boundaries.
