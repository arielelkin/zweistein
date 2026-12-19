# Review of the fixed-role fan reduction

18 December 2026. **Verdict valid within the computational scope** of
[the claim and both scripts](../searches/fan-wang.md). No repair needed.

I checked whether a reflected sector can change hand without violating
the coarse path correspondence. Every positive turn internal to an arm
needs the opposite spoke endpoint uniquely. Simplicity and the cyclic
disk order exclude two distinct turns at that one point. Saturation of
the side count then forces one positive turn and one negative turn on
each path. Reversing the traversal and exchanging signs preserves their
order. A fixed ordered hub and corner determines which arm has two
edges once that order is fixed. Full spoke matching and convex wedges
make every word allowed by the local and weight tests realizable. In
particular no extra global endpoint-vector equation is required.
The torus argument is valid even with parallel edges of the quotient
map. Its vertex links are cycles of total angle 2π and its oriented
complete flat cover develops isometrically. An order-preserving
Euclidean motion with no fixed point is a translation.

I ran the two final commands in the report. An obsolete in-progress
vertex run was terminated after the script changed and restarted.
All displayed counts and exceptions reproduced. In checking the board
indices I tracked a triangle corner U0 at x through D1 at x,
U2 at x−e1, D0 and U1 at x−e1+e2, and D2 at x+e2. For the hexagon,
corner d+1 crosses to corners d+3 and d+5 mod 6 in the two neighbors,
with d=0,1 supplying both translation orbits. The square northeast
corner has indices 1,2,3,0 in order. Repeated neighbors on the size
two torus do not overwrite constraints. Deletions require lack of
support or a saturated count, and every changed domain is reconsidered
until the queue empties. Branching visits every remaining possibility.
The masks encode disjoint orbits and the upward and downward skips
have the required implication directions. The real density equations
count both ends of a loop and use the correct ratio n/q of vertices
to faces.

I tested whether the exceptions could exploit isolated tokens or a
different spoke turn. Mask 518 makes both 01 and 10 mate with 00,
so all three are usable. The first turn and two initial lengths of
01 agree with 10, and their last lengths agree too. Profile 00
therefore shares all this data. Its mating with 01 fixes both second
turns to the negative common first turn and equates outer lengths.
Thus 00 must mate with itself, absent in 518. Complementation gives
321. None of the three exceptional rows can occur.

Remaining trust is in the reviewed finite Python enumerations and Z3
linear-real UNSAT answers, without separate proof traces. This does
not settle variable roles, nonregular maps or arbitrary pair tilings.
