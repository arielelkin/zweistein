# A compulsory body equation for unequal case 6

18 December 2026. **Internal proof awaiting independent review.**
Use the [case 6 words, notation and assumptions](three-angle-case-six.md).
The cutoff 45 there suffices off a finite union of subspaces of
dimension at most **two**. Take the union for four independent
equations of sums of at most six terms per side on U. This leaves
the smaller union unresolved. No novelty or metric existence claim.

## A bounded equation

Every middle 2 of P, between C and D, is at a full vertex. Its two
neighbors cannot both be 2, since 3·5>14. Across one of C,D the
opposite list therefore starts at a 0 or 1. Each end of that body
side is a 2 and hence forces simultaneous termination. The opposite
list W has no C,D, as these cannot start at 0 or 1 and every internal
join is 01. Its total is less than 2A, since t(C+D)<A with t>1/2.
At most one internal A fits and internal sides alternate. Thus W has
at most five terms.

Put β=2sin(π/14), T=2cos(π/7)=2−β². The triple-angle cosine
identity or the cyclotomic polynomial for order 14 gives
β³−β²−2β+1=0, irreducible by the rational root test. Thus
βT=T−1 and 1/β=T+β. Writing H=L,G=l for C and H=l,G=L
for D, the body equation reads

    A − βH − T(H−G+W) = 0.

Indeed C−D=−(L−l)/β and T(C+D)=2A−β(L+l).
After division by T, its P coefficients are rationally independent
on the free slots A,H,G before subtracting W, since
1/T=1−β and β/T=β−β². More precisely, even after subtracting
W this P row cannot lie in a rational plane unless that plane's
normal is supported on G. In that case the coefficient of G would
have to vanish, i.e. W contains G once.

## Rank test

Assume two slots of different lengths are used, so the case 6 proof
supplies three transverse equations independent on U. Reflect Q to
use either x,z or x,y. In particular u is a leg. Reflect P to set
L=u. Suppose all the used transverse equations and this body equation
have combined rank three on U.

The transverse P projections must have rank three. Indeed otherwise
the body equation would have to belong to their rational plane
(extended to the real numbers). By the coefficient check above this
would require every transverse P projection to vanish on G. For x,z,
u and v equal different legs, impossible. For x,y, if no transverse
row involves G then both flanks of every used occurrence present H.
This case needs no rank conclusion if there are no consecutive used
occurrences anywhere. In that event banks have at most nine sides
as in [case 5](three-angle-case-five.md), and a periodic line without
simultaneous endpoints is impossible. Otherwise both legs are
presented by the intervening A, again impossible. Here and below
consecutiveness refers to the Q subsequence of an internal list.

Take a transverse basis starting with L=u. In x,z include v=l and
any y-starting row with nonzero A coefficient. In x,y choose any
extension by two rows. All transverse rows are raw linear combinations
of these three since a rational row on Q vanishing on Q closure is
zero by the case 6 recurrence, and coordinates in the P basis are
rational. Hence in x,y the two extra rows between them must cover
all of x,y,z in their Q terms.

Solve the three equations for A,L,l as rational rows on Q in order
u,x,y,z,v. Denote the resulting row H−G+W by r. The row
A−βH−Tr must annihilate Q closure. Its entries are evaluations of
a fixed vector on successive directions turning by 3π/7. Each
neighbor sum equals β times the central entry. Equating coefficients
of 1,β,T gives for interior indices i

    r_i = A_(i−1)+A_(i+1)+2H_i,
    A_i = −H_(i−1)−H_(i+1),
    r_i = r_(i−1)+r_(i+1)+H_i.

The [integer check](../searches/three_angle_six_rank.py) tests the first
two identities at all three indices and the last at the middle only.
For the two extra rows it enumerates all unordered pairs from 130
possibilities. Each leg starts against a Q side and may be followed
by up to two A's interleaved with Q sides, so for a copies of A
there are max(1,a) to a+1 Q terms, with repetitions and order
forgotten. A terminal leg can only be the other leg and requires
a=0 since |L−l|<A by case 6. With no x,y,z term only v alone is
needed. The code checks the stated support conditions, discards
singular systems, solves by the two-by-two determinant after L=u,
and scales all rows by that determinant. Both choices of H are tested.

Explicitly, if −a A+f l=w and −b A+g l=t after replacing L by u,
then d=ag−bf gives dA=ft−gw and dl=at−bw. With this corrected
sign there are **zero survivors**, also checked by
[independent matrix inversion](../reviews/three_angle_body.py).
This proves the required rank increase. The remaining cancellation
and transfer are those in case 6.

Replay in the locked environment with assertions enabled, standard
library only, deterministic without time limit or solver.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three_angle_six_rank.py
