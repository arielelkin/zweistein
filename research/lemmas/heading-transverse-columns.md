# A transverse cut from one transported slot

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species array](heading-two-species.md), [row cut](heading-species-row-shifts.md), [real seam turn](heading-exact-seam-turn.md) and [one fixed slot](heading-one-fixed-slot.md). No computation or particular plane tiling.

Suppose k is the remaining slot and i,j have same-hand matches throughout the formal development. Suppose d_i=d_k differs from d_j. Align the native directed i and k headings between the species by rotation, with the k midpoints placed at zero. **Unless both the i and the j midpoints coincide between species, there is a periodic alternative.** Even in the coincidence case, a nonzero signed j difference recurring in infinitely many columns suffices.

## Columns

Call the two successive tiles of a rightward j step a pair. Index these pairs consecutively across every row. At each seam use the comparisons of the row theorem to align the pair indices in the upper and lower rows, one j step per comparison interval on either bank. This indexes all rows consistently starting from any one row. The real turn equation makes the signed species difference D_j identical at each fixed index over all rows. Thus any nonzero column determines both species in its pair at every row from the row hand and the column value. The row hand may vary without restriction.

We connect one such pair to the next across each seam. Traverse the seam in the direction making the upper order i then j. If this reverses the indexing direction it reverses both signed differences. In the notation x,z,x' and y,w,y' of the row theorem the upper pair is z,x'. With opposite hands the lower pair is w,y', and the k contact x' to y' connects them directly. With equal hands the lower pair is y,w and we use the path x' to y' to w across k and i. We show that the extra tile y' is uniquely specified by the nonzero column and the row hands.

## The extra tile

For equal hands write z=y=u and x'=w=v, with u≠v, by the nonzero transported difference. Let C_t and H_t be the i and j midpoints in model t with k midpoint zero. Take the initial upper tile's native map as identity in physical coordinates. The upper maps along x,z,x' are Id, −Id, Q, where Q rotates the native directed j tangent of species v onto that of u. This follows by the aligned i headings and the j match. The lower maps along y,w,y' are −Id, Q, −Q by the aligned k and i headings. The rotation Q is nonidentity because the prescribed directed j gaps from k are distinct and lie within one full turn. The two displacements of the k midpoints are

    C_x + C_u − H_u − Q H_v,
    −H_u − Q H_v + Q C_v + Q C_y'.

Consequently

    C_x + C_u = Q(C_v + C_y').

There is at most one solution for x,y'. To see this suppose u=0,v=1, renaming species if needed. The left vector belongs to {2C_0,C_0+C_1}, and the vector before rotation on the right belongs to {C_0+C_1,2C_1}. Both C vectors lie strictly on the interior side of the common k support line through zero by convexity. Hence all three sums are nonzero. If C_0=C_1 no solution exists. Otherwise two solutions would pair the two distinct vectors of each list bijectively. Pairing the common vector with itself is impossible under a nonidentity rotation. The other pairing gives Q(2C_1)=C_0+C_1 and Q(C_0+C_1)=2C_0. Equality of the three norms would force C_0=C_1 by strict convexity of the Euclidean unit disk. This proves uniqueness.

## Cutting across the rows

Follow the connections downward, using centroid spokes as in the row cut. Each connection starts at the member of its upper pair based on that seam. When the hands differ it ends at the member of its lower pair based on that same seam. Then traverse the lower j edge to get to the member based on the next seam. When the hands agree it ends at w, already the member based on the next seam, so continue directly without traversing that j edge. At most one extra tile occurs per row, from its upper seam. It belongs to the adjacent pair in that row. The result is a simple proper line by whole matches, packing and the embedding of the selected graph. The labels, species and hands along it are determined by the single nonzero column value and the common sequence of row hands, including the orientation of each traversal. Every two columns with the same value therefore give identical indexed lists along the lines in the same upward traversal, with an orientation-preserving physical isometry between them.

If infinitely many columns are nonzero choose two of the same value at least six indices apart. Their lines are disjoint, since each visits only its own pair and at most one adjacent pair per row. The region between them faces opposite local sides in their upward traversals. Indeed each line intersects a given row in a connected interval of the row graph (the pair itself or one member with an adjacent tile). It arrives from one seam and leaves by the other. The unused row continuations to smaller and larger indices leave this interval on opposite sides by cyclic order, the same for both lines as witnessed by the common formal development. The intervening row segment joins the two facing continuations. Thus the closed region can be chained and developed exactly as in the row cut. The uniform collars used there apply to these lines too, since every transit through a tile joins two distinct selected side midpoints via its centroid and only finitely many such arcs occur up to isometry. The resulting tiling has a nonzero translation.

Finally if only finitely many columns are nonzero, recenter horizontally at indices tending to infinity. The same whole-match compactness and selected connectivity as in the row theorem preserve the indexed row graph, and every j contact in that limit preserves species. The fixed-slot theorem applied with j as fixed slot now gives the claimed alternative unless both native midpoint differences vanish.

No statement is made about arbitrary arrays without the stated heading relation. In the simultaneous midpoint coincidence case the remaining obstruction is a tiling with j preserving species everywhere.
