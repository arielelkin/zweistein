# Minimum block sizes for a geometric row multiplier

19 December 2026. **Conditional lemma.** [Independently reviewed](../reviews/row-carry-size.md). No new tiling or priority claim.

## Model and conclusion

Take a genuine convex pentagon P and a genuine convex (5+m)-gon Q,
m ≥ 1. In each choose two nonadjacent sides X, leaving two nonempty
chains of Y sides. Consider the following proposed **witness** only.
Rows run in both directions. Each consists of tiles joined on whole
X sides, with the two Y chains facing opposite seams. Neighboring
rows meet along whole matching Y sides. Tiles can change species,
hand and orientation within rows. Seams are simple. This is the
strip geometry of the [two-rail note](pentagon-two-rail.md), assumed
directly here, without any requirement that rails are parallel.

For k = 2 or 1 set K = 6/k. Start at any x in [1,K), and update by
doubling below 3/k and multiplying by k/3 otherwise. On each seam use
the word of digits

    d(i,x) = floor((i+1)x) − floor(ix),     i in Z.

Each row site i is a block of C consecutive whole tiles, C fixed.
On its bottom it presents digit d(i,x), on its top d(i,f(x)).
Sites line up between rows, so digit boundaries are tile joins on
both banks. A digit d is encoded by a fixed vector v_d of counts
of the different actual Y lengths, independent of site and row.
Order, angles and positions in the encoding can vary. Write h_d
for the sum of its entries. Assume P has no periodic tiling.

* If the h_d are constant then all v_d coincide. In general all
  v_d lie on a particular affine line, and h_d are congruent mod m.
* If all v_d are distinct then C ≥ 3m+2 for K = 3 and C ≥ 6m+2
  for K = 6.
* If additionally the digits can be read by a fixed linear weighting
  of the length counts, even up to nonconstant affine rescaling,
  then C ≥ 4m+2 for K = 3 and C ≥ 8m+2 for K = 6.
  These last bounds also hold whenever the h_d are strictly monotone.

Thus a direct weighted encoding of the three digits by a pentagon
and heptagon would require at least ten tiles per site. This says
nothing about a code using order alone, context-dependent count
vectors, varying site populations or tiles crossing the blocks.

## Which transitions are required?

In logarithms base K the update is rotation by log_K 2 modulo one.
This is irrational by prime factorization. Hence every forward
orbit is dense by the elementary irrational rotation theorem.
The following input-output pairs must occur. The witness slope and
site in each entry also work just to the right of that slope, by
right continuity of the floors at nonnegative indices and of the
branch choice. Only these entries are needed.

| K | input,output | x | i |
|---|---|---|---|
|3|1,1|3/2|0|
|3|1,2|1|0|
|3|1,3|4/3|1|
|3|2,2|2|2|
|3|2,3|4/3|2|
|6|1,2|1|0|
|6|1,3|3/2|0|
|6|2,3|3/2|1|
|6|2,4|2|0|
|6|2,5|5/2|0|
|6|3,6|8/3|2|
|6|4,1|4|0|
|6|5,1|5|0|
|6|6,2|11/2|1|

The undirected graph in either case is connected, contains a
triangle and has at least two distinct other neighbors at each digit.

## Counting native sides

Let p,q be the count vectors of all Y sides on P,Q respectively,
with sums 3 and 3+m. At a transition a,b with N copies of Q,

    v_a + v_b = C p + N(q−p),
    h_a + h_b = 3C + mN.

Along a path of length two the endpoint h values therefore agree
modulo m. All pairs are joined by even walks, using the odd cycle.
Also the vectors

    z_d = v_d − C p/2 − (h_d − 3C/2)(q−p)/m

negate across each edge. They vanish by the same graph argument.
This proves the affine assertion and implies that any nonconstant
affine readout of d makes h_d strictly monotone.

Within a digit of h_d sides the two banks have C−1 internal tile
joins each. Every internal vertex must be a join on at least one
bank, since two strict convex corners alone cannot fill 2π. Thus
h_d ≤ 2C−1. Set e_d = 2C−1−h_d. These nonnegative integers satisfy

    e_a + e_b = C−2−mN ≤ C−2

on every listed transition. If the v_d are distinct, the e_d are
distinct and separated by at least m. The largest is at least
(K−1)m and one of its two other neighbors has value at least m.
This proves C ≥ Km+2.

## The strict inequality for a constant transition

For the transitions 1,2 in either system and K/2,K in the six-digit
system, there are arbitrarily long runs of that transition.
For 1,2 take x just above 1 and indices starting at zero. For 3,6
take x just below 3 and indices starting at one. In either case
make the deviation from the endpoint less than 1/(2L+4) for a run
of length L. For 3,2 in the three-digit system take x just below
3 with the same bound and indices starting at one.

On any such transition with unequal h values one must have N > 0.
Otherwise the runs are entirely pentagons and each block has
h_b−h_a more upper roofs than lower roofs, since each roof
contributes one extra edge compared with a base. The signed turn
of the upper seam over L blocks is

    L (h_b−h_a) δ + O(1),

up to overall sign, where δ is π minus the sum of the base
angles. Indeed subtract π from each tip and π/2 from each end
corner, as in [Signed turning](zigzag-transducer.md). This δ is
nonzero by the [supplementary base construction](pentagrid-pentagon-angular-reduction.md).
The same signed-turn estimate for a simple seam gives O(√L)
instead. Its proof uses only a uniform diameter and area bound
on incident tiles and simplicity of the seam, so also applies
with Q tiles elsewhere. This contradiction proves strictness.

For increasing h, the pair 1,2 has deficit sum at least (2K−3)m.
For decreasing h, the pair 3,2 has sum at least 3m for K = 3,
and 3,6 has sum at least 7m for K = 6. Since N ≥ 1 this gives
C ≥ 4m+2 for K = 3 and C ≥ 8m+2 for K = 6 under monotonicity.

## A length and angle constraint independent of C

Suppose v₁ and v₂ differ. Let r be the P roof count vector minus
the P base count vector. Choose a first and second Y chain on Q,
with count vectors A and B, and write s = A−B. Define ε as the
sum of all angles on Q's first chain including both ends, less
π times its number of edges. For the other chain this quantity
is −ε by the polygon angle sum.

There must be real numbers u,w satisfying

    q−p = u r + w s,     δu + εw = 0,     w ≠ 0.

Indeed take longer and longer runs of 1,2. Count the P tiles
positively for roof up and negatively for roof down, and the Q
tiles positively for first chain up and negatively otherwise.
Divide both counts by L and take a converging subsequence, possible
since each is bounded in absolute value by C. Their linear combination
with r,s is exactly v₂−v₁ = (h₂−h₁)(q−p)/m. The signed turn estimate
applied to the upper seam gives zero in the limit for their linear
combination with δ,ε. Rescale the limits by m/(h₂−h₁) to get u,w.
Vanishing w forces u = 0 and hence q = p, impossible by their sums.

In particular, for lengths absent from the Y sides of P,

    (1−w) A + (1+w) B = 0

on those coordinates. A length appearing exclusively on the first
chain forces w = 1, and one exclusive to the second forces w = −1.
The two cannot coexist. If r and s are linearly independent the
vector test fixes both u and w rationally, so ε/δ is prescribed
by the length multiplicities alone.

## Scope of comparison

The map and its floor words are the ones in the
[earlier junction experiment](../searches/multiplier-junctions.md).
[Kari, §§2–3](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf)
uses arithmetic carries on Wang tiles. The
[priority record](../literature/priority-constructions-2026-12-19.md)
details the rescalings. A web check on 19 December 2026 used
`"Kari" multiplier rows convex heptagon pentagon doubly periodic tilings Wang tiles parallel edge polygon proof`
and `"heptagons" "pentagons" tilings strips matching edges convex mixed tiling zigzag rows two polygons`.
The argument here concerns block geometry alone. The assumptions
are design choices for a proposed recoding, with no deduction
that arbitrary tilings of convex pairs carry rows or codes.
