# A periodic lift from bounded gaps between periodic rows

18 December 2026. **Internal proof awaiting review.** Computer-assisted, no priority claim. Assumes the same-order equal-spread case of [hexagon stripes](closed-side-hexagon-stripes.md), including its trivalent limit, coordinates and notation. Neither species tiles alone.

**Claim.** A periodic plane alternative exists. Reflections and unrestricted contacts are allowed in the original problem.

Write a row as alternating shifts I and II of the ordered word by one and four places respectively. In addition each cell carries a state x, one of four species-hand choices. Use the turns u,p,r,s,t,q of the placed word rotated back to 001011. The involution changing hand reverses and complements, so it exchanges the two horizontal side lengths L (index 1), H (index 4) and preserves u,s. I has L on its right, H on its left and II has the reverse. All statements below concern actual indexed states, even if some have equal geometry.

Mark a row if its two adjacent phase comparisons differ, one equality and one inequality. There are bounded gaps between marked rows in both directions by the stripe theorem. On every horizontal seam of a marked row one opposite tip is u and one is s, by the same tip indexing as in that theorem. If the two row states were identical, then both tip turns would be the same value strictly between u and s of this state. Indeed at an I-to-II seam both endpoints take p+r from the two row cells, and at the other seams both take t+q. Neither tip could then come from the row species. Both would have to be the other species, impossible since its u and s differ strictly.

Consequently adjacent states must differ, and both L and H of each state on a marked row are repeated among the four L entries (the H multiset is identical). If some L occurs just once, the corresponding species is absent in both hands. The two remaining hands must alternate, so the row is two-periodic. Otherwise unless all four lengths agree the multiplicities are two and two. The two species either both have identical lengths within species, or each uses both lengths. In the first case a seam forces the same species and opposite hand. In the second, equality of L is equivalent to equality of H because each determines its complementary length. Thus in either case the two states in one length class alternate, again with period two.

If all four lengths agree use the finite test below instead to obtain horizontal periods at most eight for marked rows. To finish, take the bi-infinite sequence of marked rows as indexed rows including phase. There are finitely many types, so choose two equal rows at distinct heights. Copy the closed slab between them periodically in the vertical index j, merging identical boundaries. Each elementary triangle and each edge uses at most two successive rows, so this preserves the exact local tests. For horizontal periodicity, the sequence of columns of the original closed slab is over a finite alphabet. Two identical columns occur at positive separation divisible by the period of the equal boundary rows. Repeat that column interval, merging identical ends. The boundary rows still agree and all tests still hold because each uses at most two successive columns. Thus a doubly periodic placement field exists. The [flat development theorem](two-hexagon-global-sft-encoding.md) yields a periodic plane tiling. This is an existence implication, with no particular polygon geometry or new atlas instance prescribed.

## All horizontal lengths equal

Number the states 0,1 and 2,3 by species, with hand change denoted by a prime (bitwise XOR with 1). Measure angles in half-turns. In ordered position 001011 write the lengths as

    A, B, C', C, B, A'

where B is common to all four states and primes mean evaluation at the opposite hand. For each state its low triangle has sides A,B,C. Write a for its internal angle opposite B. Its internal angles opposite A,B,C respectively are

    p−a, a, 1−p.

Indeed the direction gap from A to B is p. The gap from C back to A is t+q+u, so a=1−t−q−u. Consequently

    q=p',  t=r',  r=1−u−a'−p,  s=u+a+a'.

These identities reconstruct the indexed polygon up to direct congruence from A,C,A',C',B,u by triangle congruence. If A=A' and C=C', replace the odd state on all copies of that species by its even counterpart, preserving all geometric tests. In particular equal states are still forbidden across a marked seam. The two species cannot have identical data in any hands.

### A monohedral exception eliminated analytically

If in some state 0 (renumbering species and hands as necessary)

    A₀=C₁,   p₁=p₀+a₁,

that species tiles alone. Use a horizontal period of two and choose row phases whose comparisons alternate equality and difference. In rows with equality above use state 0 at I and 1 at II. In rows with difference above use 1 at I and 0 at II. This has vertical period four. Here is a local verification, also giving the test used below.

At any marked row we may rotate the entire array by a half turn to arrange equality above, difference below. The half turn interchanges I and II and leaves state indices unchanged. For state x at I and y at II let seam k=0 mean I left of II and k=1 mean II left of I. Above and below these horizontal pairs the two tips are of kinds u and s, with states z and t respectively (in this table t is a state, not a turn). The necessary and sufficient matching conditions for the two triangles including the four nonhorizontal seams are

    k    (A_z,A_z',C_t,C_t')         upper turn          lower turn
    0    (A_y,C_x',A_x,C_y')         u_z = 1−r_x−p_y     s_t = 1−p_x−r_y
    1    (C_y,A_x',C_x,A_y')         s_t = 1−q_y−t_x     u_z = 1−t_y−q_x

Here A_z' means A at state z'. To check, the upper tip has corner 5, with sides 4 and 5 matching side 1 at left and side 2 at right. The lower tip has corner 2, with sides 1 and 2 matching side 4 at right and side 5 at left. The row corners are 1 and 3 above and 0 and 4 below. For the monohedral array set x=0,y=1 and (z,t)=(1,1) for k=0 and (0,0) for k=1. The table holds by the two displayed hypotheses and the turn identities. Rotating a difference-above row yields exactly the same local prescription. Thus the array develops periodically, contrary to our singleton assumption. This construction is conditional on symbolic data and identifies no specific new geometry.

### Finite branching test

Use the directed graph on eight vertices (I,x) and (II,y) of successive states **actually used** in one bi-infinite marked row with equality above. Each incident vertex has incoming and outgoing edges. The following test rules out two outgoing edges at any vertex. It follows that the graph is a union of disjoint cycles on its incident vertices, giving the asserted period bound.

[Replay script](../searches/stripe_branch.py), from the repository root:

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/stripe_branch.py

Result on the locked environment was Z3 4.16.0 **unsat**, no timeout or randomization requested. This is a solver result, not a formally checked proof log. The query has 24 possible directed edges after forbidding equal states, with 16 possible pairs of tips for each edge. All lengths and angles are exact real variables in quantifier-free linear arithmetic. Only differences of u and s occur, so subtract the first species' u from all of them and let d denote the second u after subtraction. For each selected edge at least one tip pair must satisfy the table, with r,q,t eliminated as above. The query never requires simultaneous consistency of tip choices for neighboring edges. It imposes the incidence condition, a branch somewhere, the even-state convention when hands coincide, distinct species and absence of the monohedral exception.

For clarity the triangle constraints in the script use positivity of internal angles, a+a'<1 from s<1 and u>0, and these consequences of congruence with B common. Equal ordered (A,C) imply equal (a,p), and conversely by equal angles and one matching side. Interchanging A,C preserves a and changes p to 1+a−p. At fixed A, equality of C is equivalent to equality of p by the included angle between A and B. At fixed C, equality of A is equivalent to equality of p−a by the included angle between B and C. These tests are necessary even if repeated lengths occur. No genericity or rationality hypothesis is used.

**Scope.** This implication for the same-order equal-spread case gives no classification for the opposite cyclic order, different spreads or arbitrary hexagons.
