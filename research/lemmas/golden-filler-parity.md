# Odd boundary changes for pentagonal gaps with acute fillers

18 December 2026. Internal proof, independent review requested.

Let P be any equiangular convex pentagon. Angles below use units of 36°.
Try to realize a fivefold pattern by packing P's with a second polygon Q
whose acute tips fill the gaps. Allow arbitrary positive lengths, either
hand, any partial contacts and omission. The following two multisets for
Q are impossible in *any* plane tiling.

* Heptagon with 1 and six 4's.
* Octagon with 2 and seven 4's.

For the third multiset, a heptagon with 2,3 and five 4's, the same test
forces a saturation condition stated below. Together these exhaust acute
partners of at least seven sides in the integer grid, since the total
deficit from 4 per corner is 10 minus the number of sides.

## Boundary parity

On each P label the open contact intervals around it by the species
across the boundary. A native corner with both neighboring labels equal
costs one, as does a change of label in the interior of a side. The total
cost is odd and positive, since the number of changes around a cycle is
even. This counts every subdivision. Indeed at any tile vertex the sectors
are native corners summing to 10 or native corners summing to 5 with a
single flat host. The latter is denoted by F. A side switch contributes
only when that host is P.

Count tiles by centroid and stars by position in a square of side R.
All counting equalities and inequalities below allow additive O(R).
This follows by bounded diameter and positive area, which also give
uniformly bounded local multiplicities and total tile count Θ(R²).
Write p,q for tile counts. Let D at a star be twice the number of 4's
minus the number of 3's. Let C be its total cost over P's. In particular
the star 334 has D=0 and C=0 when both 3's are P.

## The 1-tip

Only P can contribute 3. At a star containing k tips we have D ≤ 2k
and C ≤ k. For clarity the exhaustive list gives upper bounds, allowing
any cyclic order.

| star | k | D | C at most |
|---|---:|---:|---:|
| 334 | 0 | 0 | 0 |
| 3331 | 1 | -3 | 1 |
| 4411 | 2 | 4 | 0 |
| 43111 | 3 | 1 | 1 |
| 331111 | 4 | -2 | 2 |
| 4 and six 1's | 6 | 2 | 0 |
| 3 and seven 1's | 7 | -1 | 1 |
| ten 1's | 10 | 0 | 0 |
| F41 | 1 | 2 | 0 |
| F311 | 2 | -1 | 2 |
| F and five 1's | 5 | 0 | 0 |

In 3331 only the middle P pays. F41 cannot switch species on the flat
side. Summation gives 12q−5p ≤ 2q and p ≤ q, a contradiction.

## The 2-tip

Let k count 2's and h count Q corners of size 3 at a star. The following
table bounds the star cost for both remaining multisets.

| star | k | D | C at most | D + 5(C−h) at most |
|---|---:|---:|---:|---:|
| 334 | 0 | 0 | h | 0 |
| 244 | 1 | 4 | 0 | 4 |
| 2233 | 2 | -2 | 2 | 8 |
| 2224 | 3 | 2 | 0 | 2 |
| 22222 | 5 | 0 | 0 | 0 |
| F23 | 1 | -1 | 1 | 4 |

In F23 the 3 must be P to cost anything. A P host then pays for a
switch and the native P pays nothing, or a Q host leaves the native P
paying one. Thus D+5(C−h) ≤ 4k. For the octagon this gives
14q−5p+5p ≤ 4q. Then q=O(R), and summing D (bounded in absolute value
by 4k) gives p=O(R), again impossible.

## Equality test for the 2,3 heptagon

Here the sum of D is 9q−5p, and total h equals q. Summing the inequality
leaves exactly zero slack up to boundary error. Thus only O(R) stars can
fail equality, and only O(R) pentagons can have cost greater than one.
In particular, arbitrarily large disks exist in the given tiling where

* every P pays exactly once,
* stars are 334, 244, 2233 or F23,
* in 334 at most one 3 is Q,
* in 2233 both 3's are P and the order alternates species,
* in F23 the 3 is P.

Indeed for each fixed disk radius, the area excluded by bad points and
bad tiles is O(R), including a margin at the window boundary.
For 2233, adjacent P sectors would both see opposite labels. For 334
with two Q sectors of size 3 the cost would be zero below h=2.
Each Q thus has a 3 meeting P and Q, and each P has two or three
positive-length P contacts in the interior of such disks. For the latter
claim the four changes when a native corner pays and six changes when a
flat host pays give respectively two or three P runs. In the six-change
case the count of P contacts is three.

This last case distinction concerns intervals of boundary contact, since
a single neighbor's intersection is convex. In either case two successive
P labels cannot straddle a native corner, by the list. The argument
claims no defect-free limit through collapsing intervals and gives no
tiling or periodicity conclusion for the equality case.
