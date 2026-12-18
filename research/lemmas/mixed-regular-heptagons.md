# Eight-face periodic alternatives for a regular pentagon and a rooted heptagon

18 December 2026. **[Independently reviewed](../reviews/regular-heptagons-independent.md).** No literature priority is asserted.

## Statement

Let P be the regular unit pentagon and Q any strictly convex heptagon with interior angles strictly greater than 90°. If Q has at most one 144° angle, then either the shapes cannot tile or they have a lattice tiling with four or eight face orbits. This concerns ordinary unmarked polygons with arbitrary reflections and contacts. It gives the following exact test over continuous metrics.

If 144° is absent there is no tiling. Otherwise start at that corner, label the corners 0 through 6 in either traversal direction, and let side j join corner j to the next one. Write q_j for the angle there and l_j for the length of side j. The four even-indexed sides must be unit. In addition at least one row of the table must work in some traversal direction. A pair ij requires q_i + q_j = 252°. These conditions suffice for any actual Q with those data.

| Row | Pairs | Extra length condition | Faces |
|---|---|---|---|
| S | 12, 34, 56 | none | 4 |
| A | 13, 24, 56 | l₁ = l₃ | 8 |
| B | 15, 26, 34 | l₁ = l₅ | 8 |

In particular the four previously open words in the [pentagon dimer reduction](balanced-heptagon-pp-dimer-purification-2026-10-19.md) all admit periodic alternatives whenever they tile. For those words the row A construction works with every positive closing choice of lengths satisfying the unit and equal-pair requirements. It uses both hands of Q. The earlier [four-face test](../searches/regular-pentagon-heptagon-fourface-carrier-sol-2026-10-19.md) had correctly excluded smaller four-face gluings at 124° and 128°.

## Counting and reduction to three slots

There are finitely many tiles in each bounded disk, by positive areas and bounded diameters. At an interior point of another side, corners would have to fill a straight angle, impossible with these strict bounds. Thus contacts are whole sides. Exactly three corners meet at each vertex. The species counts p and q in a side-R square obey p − q = O(R), by counting corners and total angle as in the [obtuse bound](unrestricted-obtuse.md). Each is of order R². These and all subsequent window identities use any fixed intrinsic tile anchor. Boundary errors are O(R) by packing in a bounded-width strip.

A vertex of three P is impossible. Write X,Y,Z for counts of PPQ, PQQ and QQQ vertices. Then

    2X + Y = 5p + O(R)
    X + Y + Z = 4p + O(R)
    X − Z = q + O(R).

A PPQ vertex requires a Q angle of 144°. This proves the zero-occurrence assertion. With a unique such angle, X ≤ q + O(R), so Z = O(R). There are only O(R) copies of Q that fail to have the prescribed PPQ vertex, or touch a QQQ vertex. Moreover each P has at most one P neighbor. Two adjacent PP sides would give a PPP vertex, and two nonadjacent PP sides flank an intervening side. The same Q across that side would have two 144° angles. Since PPQ vertices count twice the number of PP sides, the number of P with no P neighbor is p − X + O(R) = O(R).

For each fixed radius, bounded enlargements of these exceptional tiles have total area O(R) in the window. Hence disks of arbitrarily large radius occur free of all exceptions. Translating and taking a diagonal limit gives a tiling with none. Here one can first center a P with fixed frame in each disk, still retaining radii tending to infinity. Such a P exists within bounded distance of the center since every vertex in these disks meets P. A given tile has only finitely many whole-edge neighbor placements and a disk meets a uniformly bounded number of tiles, connected by side paths inside a slightly larger disk. Thus the tiling can be fixed successively on growing disks along subsequences. Alternatively only a large exception-free disk is needed for the local arguments below.

In this tiling each Q has P neighbors on both sides at corner 0. Every other corner touches one PQ and one QQ side. Alternation forces Q sides 0,2,4,6 to meet P, giving the unit lengths, and sides 1,3,5 to meet Q. The P polygons are paired across their unique PP side.

## The order restriction

Each QQ side has a type given by its length and its **unordered** pair of endpoint angles. Its mate must have the same length and the pair obtained by replacing both angles x by 252° − x. This is an involution. Opposite nonfixed types occur with the same multiplicity among the three QQ positions of a single Q. Indeed they occur equally in windows up to O(R) and every Q has the same inventory. Fixed types already have endpoint sum 252°. If all are fixed we get S. Otherwise exactly one is fixed and the other two must mate each other. By reversal the two nonfixed positions are either 1 and 3, or 1 and 5.

Around any P, read its four consecutive PQ sides. The first and last see Q sides incident to Q corner 0. Call them end sides. The middle two see Q sides 2 or 4. Call them middle sides. This follows because at the common endpoint of two consecutive PQ sides the vertex is PQQ. Thus at a QQ seam a P cannot see two end sides meeting. An end side of Q is incident to a QQ seam only at corner 1 or 6. The middle sides are incident there at corners 2 through 5.

* For positions 1 and 5, at a seam corner 1 cannot meet corner 6, since both would show end sides. It must meet 5, and 2 meets 6. This gives B.
* For positions 1 and 3, the fixed position is 5, which can only mate position 5. At such a seam corner 6 cannot meet 6. Each endpoint consequently shows one end and one middle side. At the central vertex between the two middle sides of any P the seam must therefore be 1 against 3. The Q side 1 presents corner 2 to this P. If side 3 showed corner 3, the associated middle side would be Q side 2, whose other endpoint is incident to QQ position 1. Across this latter seam the mate is position 3, offering only a middle side, whereas the next PQ side on P must be an end side. This contradiction forces 2 against 4 at the central vertex, hence 1 against 3 at the other endpoint. This gives A.

No assertion of distinguishable equal angles or of a permitted chirality is used. Even when two endpoint angles coincide, the end and middle sides are distinguished by their other incidences.

## When eight faces are necessary

If positions 1 and 3 have nonfixed types, as in the five examples below, eight is the minimum over all translation lattice tilings. Indeed on a compact translation quotient the counts above are exact, so every P has one PP neighbor and no Q touches a QQQ vertex. Q cannot have a reflection symmetry. Such a symmetry would fix the unique 144° vertex and exchange the nonfixed slot 1 with the fixed slot 5. Thus the two hands of Q are intrinsic.

At any seam 1 against 3 the endpoint at corner 2 faces another middle side, so it lies at a central P vertex. The order argument consequently forces 1 against 3 and 2 against 4 at the two ends of this seam. The two native traversals run in the same direction, which requires opposite hands. Pairing every side 1 to a side 3 gives equal counts of the two Q hands. At each seam 5 against 5 the end-side restriction forces corner 6 against 5, so the two traversals oppose each other and the hands agree. Since each Q has a single side 5, the count in each hand is even. A side cannot be matched to the same side of a translated copy in this case, since that would preserve its directed traversal. There are at least four Q and hence at least four P in the quotient. In particular there is no irrational signed frequency of Q in these examples from which to deduce aperiodicity. Even on expanding squares the same seam count forces equal limiting frequencies of both Q hands, since only O(R) tiles and their neighbors can be exceptional.

## Periodic constructions

Here is a native-side gluing prescription. The [producer](../searches/mixed_regular_heptagons.py) checks exactly these three prescriptions and records the oriented side permutations and vertex links in the [certificate](../certificates/mixed-regular-heptagons.json).

Use indices i = 0,1 for S or 0,1,2,3 for A and B. Write d(i) for toggling the low binary bit and f(i) for toggling the high bit in the four-index case. In the following rows write d, f and df for their values at i. Use Q_i directly for i < 2 and reflected otherwise. Use P_i in the opposite hand to Q_i. Side numbers below are native even on reflected faces. Identify each specified pair by opposite traversal of the positively oriented boundaries.

Always join P_i side 0 to P_d side 0, side 1 to Q_i side 0, and side 4 to Q_d side 6. Complete the identifications as follows, counting repeated undirected pairs only once.

| Row | P_i side 2 | P_i side 3 | QQ seams |
|---|---|---|---|
| S | Q_d side 2 | Q_i side 4 | Q_i side j to Q_d side j for j = 1,3,5 |
| A | Q_f side 2 | Q_i side 4 | Q_i side 1 to Q_f side 3, Q_i side 5 to Q_d side 5 |
| B | Q_f side 4 | Q_df side 2 | Q_i side 1 to Q_f side 5, Q_i side 3 to Q_d side 3 |

Every edge is matched at the same length. The face graph is connected, since every P_i sees Q_i and the identifications connect indices by d and, where used, f. Following each oriented side to the next side after its mate gives a permutation of the corners. For each index the resulting multiset of links consists of one PPQ with Q corner 0 and three PQQ using the pairs in that row. The replay verifies this by converting native side j on a negative face of size m to oriented side m−1−j, then walking all permutation cycles. Each link is a single circle of angle 360°.

Thus the glued oriented surface is compact, connected and flat with no singularities. The complete simply connected universal cover develops isometrically onto the plane. Indeed finite line segments lift all the way by completeness, giving a covering of the simply connected plane. The deck transformations are free orientation-preserving isometries, hence translations, and form a lattice by compactness. Its lifted faces give the claimed tiling. The argument produces one periodic alternative and places no periodicity requirement on the original tiling.

## Five exact drawings

In each case use the A construction. For each of the four words ABBCCBC, ABBCCCB, ABCBBCC and ACBBBCC take letters A,B,C to mean 144°,124°,128° respectively. Reverse the six letters after A when necessary to put identical letters at positions 1,2. Take side 0 along 1 in the complex plane. Let u_j be the unit direction of side j obtained by the successive exterior turns. Set

    a = u₁ + u₃,     b = u₅,     c = −(u₀ + u₂ + u₄ + u₆).
    l₁ = l₃ = det(c,b)/det(a,b),     l₅ = det(a,c)/det(a,b).

All even sides have length one. This construction is exact in the 180th cyclotomic field. The replay checks positivity and closure.

For an example with **all twelve sides unit**, let z = exp(2πi/20). Use a positive real square root in

    m = 1 + z³,     n = −1 − z⁹ − z¹² − z¹⁸,
    D = m conjugate(m),     E = n conjugate(n),
    B = (D+E−1)/(2E),     r = D/E − B²,
    a = n (B − i√r)/m,     c = (n − ma)/z¹².

The successive unit exterior-turn multipliers at Q corners 0 through 6 are

    z², a, z³, z⁶/a, z³, c, z⁶/c.

Here r > 0. Both a and c have modulus one by the two intersecting circle equations |ma|² = D, |n−ma|² = 1. The replay checks that all seven multipliers lie in the open first quadrant. The three complementary pairs of exterior turns then each sum to 108°, so the total turn is 360°. With u₀ = 1 the side sum is ma + z¹²c − n = 0. A closed polygon with strictly cyclic edge directions making a single turn of 360° in positive steps below 180° is strictly convex. For example relative to each side, the subsequent transverse displacements are positive then negative, allowing zero at an opposite side, and return to zero only on closing. This also applies to the four preceding constructions.

The deterministic replay uses the repository lock, exact cyclotomic and quadratic-extension arithmetic in Sage, no solver, seed or timeout. The displayed cell basis comes from the developed edge offsets. The replay checks all paired endpoints, that every offset is an integral combination of the selected basis, and that its oriented determinant equals the sum of the eight face areas. Decimal coordinates are only for drawing. Run from the repository root with assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/mixed_regular_heptagons.py

The counting argument used a unique 144° corner. Its local part also applies whenever a tiling has been reduced to the same fixed assignment of one PPQ corner per Q, all other Q corners PQQ, and exactly one PP side per P. Multiple choices of the active Q corner and QQQ vertices are not covered in general. The one-length case has no automatically available three-dimensional length kernel for the [odd area test](odd-area-forms.md), and the species counts here already agree asymptotically.
