# The alternating private sides of binary row 55

18 December 2026. **Internal proof awaiting review.** No computation. Use the [binary index](obtuse-binary-axis.md). Let P have five unit sides and let Q have length word 0010101, where 0 means unit and 1 is any fixed other positive length. Index each polygon locally with side i starting at corner i, angles pᵢ,qᵢ. Assume strict obtuseness throughout.

**Reduction.** A tileable pair in this family with no periodic alternative has a tiling in which

* every unit side of Q meets P, and the P tiles form isolated edge-sharing pairs,
* every PP edge has a PPQ vertex at each end with third angle q₁,
* on either P in the pair, starting after its PP edge, the next four neighbors use Q sides from the double run (0 or 1), then the two isolated positions (3 or 5, with repetitions allowed), then the double run,
* a nonunit seam pairs Q side 4 with at least one of 2 or 6 somewhere in this tiling.

The final assertion uses the [formal contact theorem](obtuse-formal-contact.md). No period conclusion for the surviving case is claimed.

## Straight strips from double contacts

Whole-edge trivalence follows as in the [sparse unit argument](obtuse-binary-six.md). At an endpoint of a QQ unit seam at least one sector must be Q corner 1. Otherwise each Q would present a nonunit to the third sector, but no sector has two nonunits. Since any unit side of Q has at most one end at corner 1, each participating side is in the double run, with its corner 1 at the opposite end from the other's. Thus each endpoint has one sector q₁, one change sector of Q, and a third Q change sector meeting the latter across a nonunit. Both unit edges there are QQ.

The QQ unit edges consequently form disjoint two-sided polygonal lines. The turn has fixed magnitude 180°−q₁ and alternating sign because the q₁ sector changes sides at each step. The resulting zigzag is a graph in the direction bisecting the two forward headings, with a nonzero translation every two steps. In particular it cannot close. Any two such lines are parallel in their mean direction, since each lies in a bounded band and a transverse line of this kind would cross from one side to the other. Oriented in the same forward direction, they are translates, by matching the tails of edges with the same heading.

If there are two lines, the closed strip between them is tiled by whole tiles. Translate it by the vector taking the lower zigzag to the upper one, and all its integer multiples. The transverse component is nonzero and positive since the two ordered graphs have a strictly positive difference of their means. At each horizontal argument the translated boundary heights increase strictly and tend to both infinities. Thus this gives a plane tiling with a nonzero period. Only one period is asserted.

If there is just one such zigzag, take arbitrarily large disks far from its band and extract a tiling without one, by the rooted compactness argument in the formal contact theorem. The same conclusion holds immediately if there is none.

## Forced dimers

In this last tiling all Q units are mixed. Every corner 1 of Q is PPQ, and all other Q corners are PQQ. Take simultaneous limiting frequencies as in the sparse unit argument, normalized per P. The PPQ frequency is one, PQQ three, and PPP zero by counting five P corners. Extract a tiling without PPP by the same disk argument. Every PP edge has two PPQ ends. On a given P no two PP sides can be adjacent, nor can they be separated by a single side, since the intervening Q would need its unit side to end at corner 1 at both ends. Thus each P has at most one PP side. Its average is one since the PPQ vertices count two endpoints per PP edge, and their frequency is one. Extract once more to remove P tiles with none.

The two P sides next to the PP edge necessarily use double-run neighbors and the other two use isolated neighbors because no further PPQ is possible on that P. Finally, side 4 of Q is fixed by every symmetry, being the unique nonunit flanked by isolated unit sides. If it only meets itself, the nonunit graph is disconnected and the formal contact theorem applies.

## Exact next filter

For PP side i enumerate a mate j and relative native traversal sign s=±1. Require
pᵢ+pⱼ+q₁=pᵢ₊₁+pⱼ₊ₛ+q₁=360° for s=+1. For s=−1 the two pairs are instead (i,j+1) and (i+1,j). At each PPQ attach the unique corner 1 in either hand. On each P the residual three PQQ vertices use Q pairs double-end/isolated-end, isolated-end/isolated-end, isolated-end/double-end, in order, where double ends are 0,2 and isolated ends 3,4,5,6. Require matching sums with p and propagate the two ends of each nonunit seam together. A side 4 to side 2 or 6 is compulsory, allowing reversal of Q for the first choice. Use the equilateral P ordering from the [ternary continuation](obtuse-three-completion.md). This replaces unrestricted signed stars on this row. Dimer extensions, metric closure, and periods in this reduced case remain open.

A further necessary condition for asymmetric P is an equality between two gaps. In the equilateral ordering write (p₀,p₁,p₂,p₃,p₄)=(a,d,c,b,e) with a<b<c<d<e. Put L=b−a, M=c−b, N=d−c, R=e−d. Then L<N and R<M as in the ternary continuation. The adjacent sums in increasing order are

    b+c < a+d < a+e < b+e < c+d.

Every nontrivial equality of absolute successive differences forces L=R or M=N, since those absolute differences in native order are

    L+M+N, N, M, M+N+R, L+M+N+R.

If both equalities fail, the endpoint sum test forces each PP seam to use the same native side on both tiles, traversed in opposite native directions. The adjacent sums are distinct, so the common value 360°−q₁ specifies one PP position for the whole tiling. That position then forms a singleton in the unit graph (P is asymmetric), giving a period by the formal contact theorem. Thus in this row an asymmetric P with neither gap equality is excluded outright as an aperiodic candidate.
