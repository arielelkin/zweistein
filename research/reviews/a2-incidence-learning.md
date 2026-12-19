# Sharpness review of the projected six-face obstruction

**Valid**, 18 December 2026. Scope is only the 60° threshold in
[the pilot](../searches/a2-incidence-learning.md). I take the earlier
strict exclusion as input and checked the new lower-side witness.
I replayed
`mise exec -- conda run --no-capture-output -n arisearch python research/reviews/a2_coincident_layout_check.py`
and checked the symbolic layout choices against the projected equations
to rule out a change of hand or path at the degenerate endpoint.

Write p and q for zero-indexed angle arrays. For faces 1,2,4,13,14,18
take layout indices 1,1,0,2,2,1. The nonempty internal marks after
reversal impose just
```
p3 + 2p4 = 2         (1 and 2, twice)
p2 + 2p0 = 2         (2 and 4)
q0 + q5 + p3 = 2     (13 and 14)
q1 + p4 + q0 = 2     (13 and 14)
```
Star 3 imposes 2p2 + q4 + 2p4 = 2. In units of 1/1800 the first
endpoint has p = (1500,600,600,1800,900) and q =
(900,1800,1500,1500,600,900). The change to the second endpoint
is (1,4,-2,-6,3) and (-2,-1,-2,-1,-2,8). Both changes sum to zero
and annihilate all five left sides. The initial sums are 5400 and
7200 and the five initial left sides all equal 3600.
At parameter t in (0,1] the minimum is exactly (600-2t)/1800,
and both initially flat angles decrease with no other flat angles.
Thus every strict lower bound below 60° works. No defect or repair.
This does not settle feasibility at a non-strict 60° bound, the omitted
arcs including the coincidence mate, metric realization or the learning runs.
