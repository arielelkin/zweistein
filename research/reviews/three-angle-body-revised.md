# Independent review of the revised case 5 and 6 arguments

18 December 2026. **Valid** for the [case 5 bound](../lemmas/three-angle-case-five.md),
the [case 5 propagation refinement](../lemmas/three-angle-case-five-propagation.md)
and the [case 6 body refinement](../lemmas/three-angle-case-six-body.md),
under their inherited angle, inventory and bank-transfer hypotheses.

In case 5, starting at heading zero gives successive headings
0,108,144,216,252 degrees. The vertical projection gives
(L−l)sin(72°) = (D−C)sin(36°), and the ratio of sines is
2s. If a body side would end an opposing bank, its other body
side equals the transverse leg k at the preceding A. For k=h the
coefficient s+t of h in the A projection exceeds one. Otherwise
C+D=k+W and the vertical bound gives
h≤(1+2s)k+2sW. Using t=s+1/2 and 4s²+2s=1 verifies
(1−s)(1+2s)=s+t and (1−s)2s<t. Hence h<A, precluding
a bank containing A. The four allowed row forms include repeated
Q indices. Positive Q lengths exclude simultaneously realizing the
two opposite P row projections h−g and g−h. Collected rows
with two independent P components and raw rank three would stay
independent upon Q closure, as a rational Q annihilator obeys the
irrational neighbor recurrence. Normalized nonnegative Q projections
have at most two extreme points, and any interior point has at least
three indices in its support. Repetitions cannot generate additional
raw rows on the same support ray: q vs 2q would require doubling
every nonzero P coefficient.

I checked the propagation step at the actual fan containing a Q
side and a P base. If the opposite list presents q then A, the
other edge of that same Q at q's far (straight-fan) corner meets
the new P's leg. The next transverse equation therefore starts
with the cyclic neighbor of q in that traversal direction, even
if the length system has additional numerical coincidences.
Reversal preserves the argument. This gives five distinct indices
when both equations involve A, and the exact x,u,v,z progression
when the pair is u,v. If y is in the pair, a contiguous run of
used slots has at most two excess h incidences since every
intervening A contributes one h and one g. The used slot with
both h flanks then occurs at most once in an open bank and zero
times in the periodic line case. Cancellation removes at most
seven unpaired terms, and each bank's unpaired total is below
28(A+B). Closure bounds each of the two remaining Q lengths
by B+4A because their direction dot product is positive. Thus
the arithmetic cutoff remains 61.

In case 6 the headings are 0,4π/7,6π/7,8π/7,10π/7,
so C−D=−(L−l)/β and T(C+D)=2A−β(L+l).
As T/(2β)=T+β/2, substitution gives the body equation with
H=L when its length is C and H=l when its length is D.
A body endpoint is 2 and cannot face a straight sector. The
first opposing endpoint in the chosen contact is 0 or 1. Hence
no body side enters W and at most one A can occur internally.
There can be at most three internal sides and two ends.
For the rank test, rearranging gives
A/T−(β/T)H−H+G−W. The irrational parts of the A and H
coefficients are independent modulo rational coordinates, in the
basis 1,β,β². Only a rational plane normal on G could annihilate
this P projection. Consecutive used sides rule out that plane
since the A between them presents both indexed legs, and a
same-leg subtraction would force zero total P contribution.
For x,z of different lengths, u and v give different legs.
For adjacent x,y, a basis after L=u must cover x,y,z in the
two extra Q projections; otherwise rational expansion could
never reproduce a row containing the missing slot.

Let the body row after substitution be A−βH−Tr. Multiplication
by β produces (r−2H)+βA+T(H−r). Therefore comparing 1,β,T
in the neighbor recurrence gives exactly the three listed tests.
Solving −aA+fl=w and −bA+gl=t directly gives
(ag−bf)l=at−bw, confirming the repaired sign. The row enumeration
is an overestimate: an alternating list starting with Q uses
one to three Q terms, zero to two A terms, and a terminal leg
only when there is no A, by |L−l|<A. Q supports disjoint from
x,y,z can start only at u or v, at which point they must end.
The u equation is already in the basis, or its Q support
cannot help cover x,y,z with one other row. In the nonadjacent
case a basis may use v alone plus an A row starting at y.
Zero survivors therefore suffices for the projected rank gain.

These bounds give finite signature reductions on the stated
complements. The remaining exceptional sets and the actual
tilability of the sampled signatures remain open.
