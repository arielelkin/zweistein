# Extending the rank-four pentagon accounts to an arbitrary partner

18 December 2026. **[Independently reviewed](../reviews/bank-basis-independent.md).**

## Statement and dependencies

Let A be a convex pentagon of rational side-length rank four, and
B a convex n-gon with n ≥ 6. Assume all sides are genuine, the joint
rank is at least nine and neither polygon tiles the plane alone.
If the pair tiles the plane, A must, up to cyclic order and reversal,
have angles 120,120,90,120,90 degrees and outgoing lengths x,y,w,z,x.
There is no restriction on the hands or partial contacts.

Use the [basis endpoint argument](bank-basis-endpoints.md), and the
[reviewed pentagon budget](pentagon-fault-budget.md) including its
[independent weight check](../reviews/pentagon-fault-budget-independent.md).
The latter supplies local tests on A alone, which we specify below.
This extension needs no new finite search.

## Credits separated by type of comparison

Write m for the number of mismatches at a vertex and t for the
number of interior T's of a finite block, as in the basis argument.
The full, T and finite mismatched block costs are m+3k−10,
m+3(k−2), t−2 respectively. Mark b ≥ 5 independent B slots modulo
the A span, forming a basis of the quotient. On each B occurrence
assign one credit per endpoint of each unmarked side. This increases
the total cost by 2(n−b) per B. Hence the new total in a square of
side R is still at most O(R). Use these credits as follows.

* An unmarked B side matched whole at a ray has both endpoints
  available at their own stars. Every A-to-B match is of this kind.
* An unmarked B side in a mismatched block supplies **two** credits
  to that block. Neither endpoint of this indexed side gives a
  matched ray there. An interior T on a bank is free to draw from
  a different matched side on its spoke.

These allocations are disjoint because each native side belongs
to just one block. The credits used within a block will be needed
only for t ≤ 3.

Deduct zero-sum weights on the five A slots, each at most 1/3.
B corners have weight zero. The actual choice is specified in the
two cases below. A pure B zero-mismatch trivalent star requires an
unmarked incidence, since the marked graph is a union of paths
or an n-cycle. Its matched credit covers the unit. Such a star
using both species has at least two A-to-B matches, hence two
credits, covering one plus the weights of at most two A corners.
A mixed trivalent star with m=1 has at least one A-to-B match
and can cover its A weights. A mixed T with k=2 and equal spoke
has one such match. A T with k ≥ 3 has cost after weights at least
3(k−2)−k/3 ≥ 2. Larger full stars cover their weights, as do
trivalent stars with m ≥ 2. Extra outgoing payments for one of
the cases below are checked separately.

The only stars that will need to draw from a mismatched block
are pure A trivalent stars with m=1, on that unique mismatch.
The request never exceeds one. A block with t ≥ 4, or unbounded,
reserves the nearest two T increments per finite end, covering
its deduction and request. If t ≤ 3 and the block contains an
unmarked B side, its two credits suffice, including t=1. In that
case the block starts with X against Y and ends with X against Z.
At least one end contains B since all three sides participate
at ends. There can therefore be at most one pure A request in
addition to the unit deficit. For t=2,3 both ends together ask at
most two units and the block cost is nonnegative.

It remains to check the local A weights, star payments and blocks
with t ≤ 3 using **only A and marked B sides**. In such a block,
marked B multiplicities agree on both banks by independence
modulo A. In particular with t=1 all three sides must be A. A
nontrivial equality of three positive lengths cannot cancel an
entire label from its two sides.

## Case 1. One adjacent equal pair

The four distinct A labels are independent. If the single repeated
pair were nonadjacent, the only triangle of the A graph would be
three consecutive corners. These cannot sum to 360 since the
remaining two adjacent angles would be supplementary, giving an
[A-only periodic tiling](pentagrid-pentagon-angular-reduction.md#the-adjacent-supplementary-escape).
There would be no one-T equality either, so the basis argument
already excludes that case.

For an adjacent pair label the outgoing sides x,y,w,z,x. Unless
one of the two opposite readings of the exceptional word in the
statement holds, the [reviewed tests](pentagon-fault-budget.md#one-adjacent-equal-pair)
supply A weights with zero sum and maximum 1/3 satisfying all of
the following requirements.

* For a two-corner A T with equal spoke the two weights sum to
  at most zero.
* For an A trivalent star with m=0 the three weights sum to at
  most −1.
* For an A trivalent star with m=1 beginning a swap with four
  A sides and two two-corner T's, twice the sum at the star plus
  the sum of all four T corner weights is at most two.

These are precisely the cited integer tests divided by three.
They cover all required A star costs except possible requests of
at most one at m=1 as specified above. A two-corner T with unequal
spoke is self-funding. Among the remaining blocks with t ≤ 3
the only mismatched possibility is t=2 with distinct labels
interchanged. Indeed all A and marked B labels here are independent.
A pure A request forces both labels, hence all four sides, to be A.
A T of valence at least three pays both ends if present. Otherwise
an equal spoke at one of the two T's would require bank labels
y,z with the angles at x,y and z,x supplementary. A three-step
walk in A between y,z then has to pass through the loop at x,
and the sum of the three angles is less than 360. Neither end
can request anything. With both spokes unequal the two T star costs
sum to two before weights, and each end may draw half the residual
by the third test. This settles the adjacent pair.

## Case 2. Five distinct lengths

The A graph is a simple five-cycle. An A-only one-T block with two
native corners and an equal spoke must repeat a right corner,
because distinct endpoints of the spoke would be consecutive
supplementary angles. Thus the only case missed by the basis tests
has a unique rational dependence generated by X=2Y. Only an A-only
one-T block on X against Y,Y still needs attention.

Call such a block short. Its two-corner middle T must repeat a
right endpoint of Y, since opposite endpoints would again be
supplementary. If there are three or more middle corners the T
pays the unit itself. Otherwise charge the deficit to the end
stars as in the [short-block calculation](pentagon-fault-budget.md#locating-the-only-possible-deficit).
Here are the exact rules and why additional B slots do not affect them.

* Start with zero A weights. For nonadjacent X,Y charge 1/2 at
  each end. A pure A trivalent star with m=1 cannot be charged,
  since its three-step walk on the five-cycle must backtrack
  and connects adjacent labels. A path of three consecutive
  corners summing to 360 is excluded by no singleton tiling.
* For adjacent X,Y name the corners b,a,h,g,j in order with
  X between b,a and Y between a,h. If the middle right corner
  is a, charge one at the b end. Its two sectors b,h preclude
  the pure A backtrack. If the right corner is h, charge one
  at the b end when a+2b differs from 360. Otherwise charge one
  at the a end when 3a differs from 360. The only possible pure A
  simple walks at those ends require precisely those equalities.
  At b two charges would require four sectors, since each uses
  the b sector on X and a sector on Y and no participating b
  can also supply Y. At a two charges in a trivalent star would
  require 3a=360. Hence a trivalent star with m ≥ 2 pays any
  such unit charge.
* The remaining case has a=b=120, h=90, g+j=210. Charge half
  at each end. Choose weights −1/6 on a,b and 1/3 on p=g unless
  g=135, in which case take p=j. All others are zero. Pure A
  trivalent stars with m=1 charged by a short block are aaa or
  bab and supply exactly half. With m ≥ 2, no p sector can
  serve a charged ray. With one p present there is at most
  one half charge, and with two there are none. Otherwise the
  charge is at most m/2 ≤ m−1.

Every charged ray requires two A sectors, so a mixed trivalent
star receiving a charge has no p and only one charge. When m=1
its remaining two rays are A-to-B matches providing two credits.
When m ≥ 2 the ordinary cost suffices. A two-corner T receiving
a charge is pure A with unequal spoke, and neither sector carries
p. A pure A two-corner T with equal spoke has a duplicated right
corner, never p. At k ≥ 3 a T can pay all its charges out of m
and still leaves at least two units, since 3(k−2)−k/3 ≥ 2.
At k ≥ 4 a full star can likewise pay one per mismatch and
cover the weights.

Only in the last weighted case can a pure A star with m=1 itself
require a block payment, and then only if it includes p. By the
[reviewed calculation](pentagon-fault-budget.md#paying-the-last-short-blocks)
the mismatch uses two labels outside X,Y. Its cases are g,g,g
with g=120, or g,j,j with g=60,j=150. The formal j,g,g case
g=150,j=60 is excluded by j+b=180. In each remaining case the
request is at most one.

With no unmarked B sides a t=3 equality uses X,C against Y,Y,C
in some order, since cancelling marked lengths leaves only the
relation X=2Y and there are five terms total. Every mismatched
end therefore uses X or Y. With t=2 the four-term equality can
only be an exchange of two labels by the same count. A pure A
request forces four A sides. Both two-corner T's of such a swap
have unequal spokes, since equal spokes repeat the same right
corner and hence the same bank label. For the g,g,g request the
bank sides join h,g and g,j. The only supplementary endpoints
are h,j, both right. They have no p weight and their spokes
cannot be X against Y since neither side of j is X or Y. For
the g,j,j request there are no supplementary endpoints on the
two labels h–g and g–j. Hence each two-corner T supplies one,
and a T with k ≥ 3 supplies two even after charges as above.

## Conclusion

The allocations have uniformly bounded range. All T increments
beyond the first two from either end of a block remain unspent,
so their count is O(R). The [bounded-block conclusion](bank-basis-endpoints.md#passing-to-bounded-blocks)
applies with four instead of two T's per block in the limit.
It contradicts q ≥ 9. This excludes every rank-four A except the
stated exceptional shape. The proof does not cover that word
with arbitrary partner dependencies, nor pentagons of rank below
four.
