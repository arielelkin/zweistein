# Eleven indexed angles of rank seven

18 December 2026. **Internal proof awaiting review.** Under the
[extremal theorem's hypotheses and notation](high-angular-rank-pairs.md),
if N=11 and d=7, every minimum-support combination there has r=1.
Three occurring triples and a supplementary pair partition the
eleven slots. The pair occurs as a straight fan or doubled at a full
vertex. This does not yet imply a periodic witness.

Here s=4. Suppose r<1. The total deficit from weight bounds one
on P-only rows and r on Q-bearing rows is
δ=1/2−(1−r)(h−b). For m=5 we have b=2 and h≥3, so δ<r/2.
Each Q-bearing row has weight above r/2, forcing weight r since
no Q label could be repeated or shared. With h=4 the equation
4r=3/2+2r gives r=3/4, impossible for a P label. With h=3
the pure P weight is 3/2−r>1/2, too large for sharing or
repetition. It equals one and r=1/2.

For m=6, b=3/2 and h≥2. With h≥3 the same strict deficit bound
holds and all Q-bearing rows have weight r. With h=4 this gives
r=4/5, impossible for P. With h=3 the pure P weight 2−3r/2
is above 1/2 and too large for sharing. Thus r=2/3, impossible
for any mixed row. With h=2 the deficit is r/2. Neither of the
two Q-bearing rows can share a Q label since their combined weight
is at least 3r/2. Their weights must therefore be r or r/2.
Each pure P row has weight at least 1−r/2>1/2. If below one,
such a row needs a Q-bearing row of weight r/2 for sharing,
but that would spend the entire deficit before counting the pure
row's own deficit. Hence both pure rows have weight one. Their
disjoint labels use all six P slots, impossible.

In the outstanding m=5, r=1/2 case the pure P row U is a triple
(otherwise at most one corner would have to supply mass one).
The remaining pair X is supplementary and nonadjacent by the
[half-turn construction](two-angle-pentagon-pair-cairo-reduction.md).
Across the other three rows each X label occurs twice and each Q
label once. Their sizes must be 3,3,4.

As in [the larger odd case](high-angular-rank-pairs.md), H is
spanned by U, the other three rows and X. Any nonnegative integral
mass-two row meeting U is U. Otherwise write it as the combination
of the three rows with nonnegative integral coefficients read off
from Q entries, plus tX with integral t. For t≥0 this gives just
the three rows and 2X. To classify
straight fans only, a negative t must be even. In a doubled fan
all Q entries are even, so all three coefficients are even. At
most one row can contain both X labels since such a row requires
at least four entries (two supplementary angles and one Q angle
cannot sum to two). Thus if there is such a row M, at least one
X label must be split between M and another row, as four P
entries leave no Q. If there is no such row, the two labels have
disjoint supports.

Write t=−2k with k positive. The coefficients sum to k+1 and
must supply ≥2k of each X label. If either label is split then
k+1≥2k, forcing k=1. Otherwise each label is concentrated twice
on its own row, again requiring k+1≥2k. Thus a doubled fan with
negative t must have coefficient two on M, and the fan is M−X.

At any occurring mixed support vertex consider a ray between P
and Q. Its P side ends at U by nonadjacency. The only possible
contact is for the Q side to end earlier at a Q label allowed
in a fan. Therefore M exists. If M has three P entries, its
only Q label is the only Q label allowed in a fan. At M this
would require that Q corner to be its own neighbor, impossible.
So M consists of X and two distinct Q labels Z. The other two
rows each have one P and two Q entries (putting the remaining
X pair in a triple is impossible). Each of the four Q labels
outside Z thus needs a neighbor in Z at its ray shared with P.
This uses all four neighbor positions of Z. But M itself has
a mixed ray, requiring a Z label with a neighbor in Z. This
contradiction proves r=1.

With r=1 the total deficit is 1/2, so every weight is at least
1/2. Sharing a label would require deficit at least one. Hence
every weight is one or 1/2, and exactly one is 1/2. The unit
rows each need at least three labels and the doubled row needs
at least two. This exhausts all eleven and proves the assertion.
