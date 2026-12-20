# Review of the aligned two-column obstruction

20 December 2026. **Verdict — valid** under the specified incidences.

## Claim and assumptions

I checked [the strip theorem](../lemmas/equimix-strip.md). In two adjacent
bi-infinite columns of finite nonempty cells of P and Q, with whole X
joins, whole Y bank matches, four-cell crossings and at most one Q per
cell, the pentagon P permits a periodic tiling alone. The X slots leave
chains of lengths one and two on P and two and two on Q. The argument
requires genuine convex corners and an actual embedded strip in a tiling.
The lengths need not distinguish any slots. I used the reviewed
[Type 1 and Type 2 sufficiency conditions](pentagons-six-lengths.md)
and [three-crossing result](row-order.md).

## Attempts to violate the restrictions

A P tip facing a mixed P join can be tested after naming the roof
corner C in the cyclic list D,C,T,G,E. The two edges at the tip have
multiset CT,TG and their matches supply CT,DE. Cancellation works even
when CT and TG are equal. The join with D gives supplementary G,E.
The join with E gives supplementary G,D with equal outgoing lengths at
T and E, exactly the reflected Type 2 test. The opposite hand exchanges
the names on the two sides.

Five consecutive P tips must alternate banks. At adjacent ends of
roofs one and three the two centered angles sum to h, as at adjacent
ends of roofs three and five. A mixed pair would force d+e=0. Two
different doubled slots would force that same equality. Using one
doubled slot twice would require the middle roof to use that slot
at both ends. At a join of P tiles with tips of P opposite on both
banks, the two X endpoint sums must total 2h. Different X slots
give h. Equal X slots imply that the other X slot has centered
sum zero. These obstructions cover both choices of hand and allow
coincidences between unrelated corner angles.

## Bound before truncation

For E common edges there are E−1 internal vertices, with E−n
and E−m tips respectively. No vertex carries two tips. Thus the
number of blocks is n+m−E=B, at least one, including an empty
run when E=1. In a run of length at least two the bank opposite the
first tip starts with a base. A roof starting there would have its
tip at that same vertex. Its next edge belongs to the second tip.
This excludes two initial P tips and by reversal two terminal ones.
With s total Q tips in k nonempty groups of blocks containing Q
(one group per such block), the P count is at most B−k+4s−2k.
Thus B for s=0 and B+4s−3 for s>0 are safe even with all Q
tips together. Subtracting from n+m−2B−s gives the stated bounds
0,2,7 on n+m−3B.

The sum of the two left sides for the neighbors of a cell is
5n−2m−2l+3q. Hence 5n−2m−2l is at most 4 for q=0 and 11 for
q=1. If n>11, one neighbor has excess over 11 at least 5/4
times the current excess. The next step cannot return to a smaller
cell. Unbounded winding of the column does not evade the contradiction.
Each tile j levels away can reach the original cell through j whole
bank contacts, bounding every point of that tile by the original disk
radius plus j diameters. Positive minimum area then bounds the count
quadratically. With all neighbors bounded by 11, each bank with t
bases must have 4n−3t at most 29. Both inequalities in the word
filter are necessary.

## Independent finite check

I replayed [the original computation](../searches/equimix-strip.py)
and audited the join indices. Its internal zero placeholders count
only joins, and no two opposite P tips occupy the same join, so the
sum of powers of two has no carries. Complementing the bank word
leaves the join order unchanged.

[Separate check](equimix-strip.py), in the pinned environment with
assertions, no solver, timeout, seed or symmetry reduction, from the
repository root

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/equimix-strip.py

I enumerated all ternary words of lengths 1 through 11, including
constant words, retaining at most one 2 and applying the necessary
bank bounds. I assigned an owner to each Y edge, read internal
vertices from consecutive owners and searched a prefix tree for
compatible opposite lists of equal size. The support test uses sets
of join indices and explicitly checks both neighbors. Every actual
seam survives each round because its actual neighboring seams supply
the two supports. I obtained 11,231 words, 17,861 local ordered pairs
and successive counts 1,288, 289, 70, 19, 16, 16. The original
equal-size groups had 21,923,961 ordered pairs before the local tests.
The eight unordered pairs agree individually with the lemma.
Each has one P base and one P roof at each end. At the middle cut
every crossing therefore satisfies the three-crossing hypothesis.
That lemma uses only the two intervening X edges and the three
crossings, so it requires no continuation beyond these columns.

## Defects, repairs and uncertainty

No defect found or repair needed. Nothing in this review supplies
such a strip in a general tiling, certifies that a surviving word
extends, or controls cells with two or more Q tiles.
