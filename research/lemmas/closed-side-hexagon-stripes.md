# Closed triples on the honeycomb

18 December 2026. **Internal proof awaiting review.** Analytic. Depends on the [closed group theorem](closed-side-groups.md) and [honeycomb limit](hexagon-limit-and-periodicity.md). These are necessary tests. They do not address hexagons without the specified group decompositions.

In the two-hexagon application of the group theorem, assume neither species tiles alone. Work in a whole-edge trivalent limit with the specified scalar gains on the supported stars. Index cells by (i,j), in neighbor directions

    D0,…,D5 = (1,0),(0,1),(−1,1),(−1,0),(0,−1),(1,−1).

Side k meets the neighbor in Dk. Corner k is between sides k−1 and k.

## Equal spreads with the same cyclic order

Normalize the two attained values to 0 and 1. In the equal-spread case we can take a limit with exactly one monochromatic corner per vertex, as in the group theorem. Retain the color labels in taking limits. Suppose both species have the **same cyclic word** of low and high sides in their native counterclockwise order (up to cyclic shift). By reversing all color names if needed both are 001011. Reflected placements reverse and complement the word, which leaves this circular order invariant.

**Result.** Up to choosing coordinate directions every row j consists of alternating placed words

    010110, 110010.

Only the first phase per row is free. The bi-infinite sequence h_j of these phases has both equal and different adjacent terms. The gaps between equalities, and the gaps between differences, are bounded.

### Proof

Exactly one corner of each vertex is a 10 transition, and on each face those corners are opposite. Let a,b,c be the zero-one indicator fields that corners 1,3,5 respectively are 10. Let X,Y shift a field by D0,D1. The two orientations of elementary triangular cells in the dual give

    a+b+c=1,   a+Xb+Yc=1,   c+Ya+(Y/X)b=1.

Here for instance the first dual triangle uses corners 1,3,5 in cells at 0,D0,D1. The second uses 2,4,0 at 0,D1,D2, equivalent for this indicator to 5,1,3.

Then d=(X−1)b=−(Y−1)c satisfies d=(Y/X)d, so it depends only on i+j. Take an integer antiderivative f on the line with forward difference d. We get

    b=f(i+j)+g(j),   c=−f(i+j)+k(i),   a=1−g(j)−k(i).

At most one of the integer functions f,g,k is nonconstant because each pair of arguments varies independently and the corresponding sum or difference is binary. If any varies, the indicators there alternate between two choices in parallel lines (the third indicator is zero). Rotate coordinates to make the lines horizontal. Then c is constant by the first dual-triangle relation and is zero by nonconstancy. Each row is a pure a or a pure b row.

In an a row the possible words are 101100 and 100101. In a b row they are 001011 and 011001. At an a row with b above it, matching D1 forces all upper words to be 011001 and matching D2 forces all lower words to be 101100. Thus the a row has sides 4 and 5 both zero throughout, giving a bi-infinite monochromatic zigzag on the bottom interface. This separates the dual graph of contacts of color 1, contradicting connectivity since every face carries 1. If instead b lies below a, rotate by a half turn, preserving the indicators. No transition is possible.

The indicators are therefore constant. Rotate to make c=1. The two possible words are the displayed ones, which must alternate along D0 by matching. In these coordinates the D1 seams are all 1 and D2 seams all 0. If h is constant some cut between consecutive i columns has no horizontal 1 bridge, and no other 1 seams cross this cut. If h alternates, some cut between consecutive i+j levels has no 0 bridge. Each contradicts connectivity. Arbitrarily long runs of either behavior give a forbidden limit by shifting the row origin and taking a diagonal subsequence of the finite placed alphabet. The limiting labeled honeycomb develops to a tiling by the [flat development theorem](two-hexagon-global-sft-encoding.md), and both colors still occur everywhere.

### An extra exterior angle test

Write the exterior turning angles of a placed tile in the word 001011 as

    u,p,r,s,t,q

at corners 0 through 5. The angles u,s are invariant under reversal with complementation, whereas (p,r) and (q,t) are exchanged. Closure of the triples gives u+p+r<π and t+q+u<π by the direction gaps of 1 and 0, respectively. Hence

    u < π−p−r < s,     u < π−q−t < s

since the middle expressions sum to u+s.

If three consecutive phases are constant or alternate, each horizontal edge of the middle row has opposite tips of like kind u,u or s,s on its two dual triangles. Both kinds occur on alternate edges. Indeed with left tile 010110 and right tile 110010, the tip above has corner 5 of cell (i,j+1), the tip below corner 2 of (i+1,j−1). Both are u when the phases agree and both s when they alternate. Reversing the left and right words exchanges the two kinds. At this horizontal edge for left word 010110, summing exterior angles at both endpoints gives the sum of the tip angles as

    (π−p−r)_left + (π−p−r)_right.

For the other left word replace p,r by q,t. Thus a u,u seam requires a strictly greater sum of u on the tips than on the two row tiles. An s,s seam requires a strictly smaller sum of s. In particular if u agrees on the two prototypes, or s agrees, then every phase satisfies h_(j+2)=1−h_j. This gives a periodic color pattern only. The species and hands have yet to be lifted.

## Factor two with alternating smaller spread

Name colors 0,1,2. Suppose the smaller-spread A alternates its two triples. It carries 01 or 12, whereas B carries 02. Then **every vertex is AAB**, and B occupies one residue class of i−j modulo three.

Indeed take a B corner and the third edge at its vertex. If that edge has color 1, both neighbors are A. If it has an extreme color, each neighbor uses only extreme colors at this corner, hence is B because A has no monochrome corner. Thus all neighbors of each B have the same species. A BB adjacency would propagate to an all-B plane, impossible. Each vertex contains some B since three A corners would require three distinct edge colors with every adjacent pair containing 1. Thus exactly one B occurs per vertex. The opposite tips of dual triangles sharing an edge have the same B indicator. Such tip differences generate the index-three lattice generated by (1,1),(−1,2), proving the claim. The B edges then meet alternate sides of each A, whose remaining sides have color 1.

## Blocker

In the equal-order branch, star angles and matched lengths constrain a four-symbol alphabet per cell (species and hand) over the row phases. A periodic lift or an exclusion is missing. In the factor-two branch with alternating A the analogous alphabet still includes rotations by 120 degrees. Neither the opposite-order equal-spread case nor the factor-two case with nonalternating A is covered by these reductions. An independent binary color field or a periodic species field alone cannot be used as a periodicity proof.
