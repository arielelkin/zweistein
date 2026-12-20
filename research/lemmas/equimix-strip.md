# Two adjacent columns with at most one hexagon per cell

20 December 2026. [Independent review](../reviews/equimix-strip.md) passed. No new plane example
or priority claim.

Take a convex pentagon P and a convex hexagon Q, with strictly convex
corners. On P choose two nonadjacent sides X, leaving the one-edge
base and the two-edge roof. On Q choose opposite sides X, leaving two
two-edge roofs. All edges on bases and roofs are called Y edges. No
length or angle equalities are assumed.

Consider just two adjacent columns of cells indexed vertically by the
integers, as in the [aligned model](row-order.md). Precisely, each cell
is a finite nonempty row of tiles joined on whole X edges. The outer
X edges are the left and right sides of the cell. The two other
boundaries, called banks, follow one Y chain of each tile in row order.
At each level, the two cells share a whole X edge. Vertically successive
cells in each column share a complete bank with all Y edges matched
whole. These incidences are those of a grid of two columns in an actual
tiling. In particular four cell corners meet at each crossing on the
middle cut. Both hands and all orientations are allowed, and the strips
can curve.

**Theorem.** If each such cell contains at most one Q then P admits a
periodic tiling alone. The numbers of pentagons are unrestricted and
can vary between any two cells. The conclusion does not need any
structure outside the two columns.

This includes four P and one Q per cell, the next test in
[order codes](row-order.md), even with varying numbers of edges on
their banks. The proof uses the three-crossing lemma there and the
Type 1 and Type 2 sufficiency conditions in the
[six-length restrictions](pentagons-six-lengths.md). No exhaustive
monohedral classification is required.

## Local restrictions

Suppose P has no periodic tiling. Write its angles in cyclic order
as D,C,T,G,E with DE the base and T the tip. Subtract π/2 from
D,C,G,E to get d,c,g,e respectively. Put

    h = π − T = d + c + g + e > 0.

None of d+e, d+c, g+e can be zero by Type 1. Along a common bank
an internal vertex on either side is a roof tip or an X join between
successive tiles. A tip must face a join, since two strict corners
alone cannot fill 2π. Facing a P tip, any two P corners at a join
have centered angles summing to h.

1. A P tip cannot face a join of a P roof and P base. Name the roof
   corner offered at the join C. Then T+C+D = 2π or T+C+E = 2π.
   The first gives G+E = π. The second gives G+D = π. The side
   CT matches one side at the facing tip and the other side at
   that tip matches DE. Hence TG and DE have equal lengths by
   multiset subtraction. Thus the second case gives Type 2 and
   the first Type 1.
2. There cannot be five consecutive P tips on a seam, counting
   both banks. Tips necessarily alternate banks in such a run
   since a roof occupies two edges. Among the first, third and
   fifth roofs, each consecutive pair in this list would offer
   two angles summing to h in centered units. Offering c and g
   together is impossible since d+e is nonzero. Thus each pair
   offers an identical slot twice, and both pairs must use the
   same slot since at most one of c,g equals h/2. The middle roof
   would use one slot at both of its ends.
3. An X join of two P tiles cannot face P tips on both banks.
   Adding the two required equations would give 2h as a sum of
   two terms chosen from d+c and g+e. Choosing both distinct
   slots gives h. Choosing the same slot twice would make
   the other term zero.

## A uniform bound from the two neighbors

Fix a column and compare two vertically adjacent cells with n,m tiles,
q,r hexagons and t,u bases respectively on their common bank. Here
q,r are 0 or 1. There are 2n−t = 2m−u edges along that bank. The
number of internal vertices where both sides have a join is

    2n−t−1 − (n−t) − (m−u) = B−1,    B = (t+u)/2 = t+m−n.

Subdivide at these vertices into B blocks. A block has a run of tips
at all internal vertices, possibly empty. In any run of at least two
tips, neither the first two nor the last two can both be P tips.
Indeed the first tip faces a join where the first edge is on a base
on the other bank and the second edge belongs to the second tip.
Apply restriction 1, and work backwards for the other end.

Consequently a block with no Q tips has at most one P tip.
With a ≥ 1 Q tips there are at most 4a−2 P tips, since at most
one precedes the first Q tip, at most one follows the last, and
at most four lie between consecutive Q tips by restriction 2.
The seam has q+r Q tips and n+m−2B−q−r P tips. If q+r > 0,
the latter number is at most B−1 + 4(q+r)−2, allowing all Q tips
in one block. For q+r = 0 it is at most B. Rearrangement gives

    4n − 2m − 3t = n + m − 3B ≤ C(q+r),

where C(0)=0, C(1)=2 and C(2)=7.

For the other neighbor of n, with l tiles, the same inequality
uses n−q−t bases. Add the inequalities. For q=0 the right side is
at most 4 and for q=1 at most 14. Hence

    5n − 2m − 2l ≤ 11.

If n>11, one neighboring count exceeds 11 by at least 5/4 times
the excess of n. Iteration gives exponential growth along one
direction of the column, since the preceding cell has fewer tiles.
That is impossible. Every tile of a cell j levels away can reach
a tile of the starting cell in j contacts by following a Y edge
towards that cell at every level. Accordingly it is contained
in the disk covering the starting cell enlarged by j maximum
tile diameters. Disjoint interiors and the positive minimum tile
area bound the count by O((1+j)²). This proves n≤11 throughout.

## Finite check

Encode a bank by the word over 0,1,2 recording P base, P roof and
Q roof, read from left to right. The opposite bank in the same
cell exchanges 0 and 1 while preserving 2. One word has length
1 to 11 and at most one 2. Discard a word with t zeros if

    4n − 3 min(t,n−q−t) > 29,

by the inequalities for both its neighbors with at most 11 tiles.
Allow t=0 and t=n−q as well as all intermediate cases.

Take every ordered pair of remaining words giving the same number
of Y edges. In each word each letter contributes its tip if present,
and insert a join between consecutive letters. Align these lists of
internal vertices in order. Discard opposite tips and violations
of restrictions 1 or 2. Repeat this test of support on the resulting
list of pairs until unchanged.

* For each bank in a pair require some pair containing the opposite
  bank of that cell, permitting all partners still on the list.
  Across the two banks of the cell each internal X join occurs between
  the same two letter positions. Require restriction 3 at each such
  join. Both banks in the original pair must have support.

Every actual pair survives by induction, using the next cell on
either side. Swapping the two words preserves the entire check,
so the script always puts the specified bank first in a support pair.
The [checker](../searches/equimix-strip.py) uses standard Python in
the pinned environment, with assertions enabled, no solver, seed,
timeout or symmetry reduction. Run at the repository root.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/equimix-strip.py

The completed check starts with 11,231 words and 21,923,961 ordered
pairs. Local checks leave 17,861. Requiring support successively gives
1,288, 289, 70, 19, 16 and then the same list. Up to exchange of banks,
the last pairs are

    00000211111  11111200000
    000021       120000
    00021        12000
    0002111      111120
    0002111      1112000
    021          120
    02111        11120
    021111       1112000

In each pair at both ends a P base faces a P roof. Hence on the
middle cut each crossing has four P corners and the required
base-to-roof matches on both sides. Three successive crossings give
a periodic P tiling by the [three-crossing lemma](row-order.md#three-crossings-on-a-cut),
contrary to the assumption.

No claim is made that any of these pairs extend to a tiling, that
a tiling of general polygons has such columns, or that the conclusion
persists for two or more Q tiles per cell. Earlier angle and fixed-size
probes were discarded as reconnaissance.
