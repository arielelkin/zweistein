# A family of aperiodic pairs of convex polygons

The Zweistein Project · 20 December 2026 · Research manuscript

**Theorem 1.** There exist two unmarked convex polygons, a pentagon and a heptagon, which tile the Euclidean plane but admit no tiling with a nonzero translation symmetry. Section 2 gives exact coordinates.

Copies may be translated, rotated or reflected independently. A tiling covers the plane with pairwise disjoint interiors. We allow partial side contacts and impose no requirement that both shapes occur. A single translation in any direction counts as a period.

**Prior work.** [Andrew Bayly's October preprint](https://doi.org/10.5281/zenodo.23845916) gives this dissection family and a computer-assisted argument for Tile(299, 240). His [December revision](https://doi.org/10.5281/zenodo.25464560) gives a geometric proof for Tile(4, 3). Our independent proof covers a two-dimensional region containing both examples. We claim no priority for the construction, the positive answer or a hand proof.

## 1. Strategy

Cut a member of the Hat family of Smith, Myers, Kaplan and Goodman-Strauss into four congruent pentagons and one heptagon. The published Hat theorem supplies a plane tiling. The difficulty is to recover the parent in **every** tiling after erasing all its outlines.

The heptagon has four particular sides that must each meet a pentagon. Three joins follow from angle sums and comparison of endpoints. The fourth depends on a partial contact with a pentagon outside the parent. Finally a particular angle of the pentagon forces every copy to belong to one of these groups.

![One heptagon surrounded by the four congruent pentagons, with the four joining sides emphasized.](../figures/zweistein-parent.svg)

*Figure 1. The five pieces of one parent. Numbers name points in the coordinate table. The four emphasized sides determine the groups intrinsically.*

## 2. Exact construction

For each row let vᵢ = (X/200, Y√3/200). Use the positive square roots throughout. A list of indices denotes the closed polygon with those vertices in the given cyclic order.

| i | X | Y | i | X | Y | i | X | Y |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 6 | 723 | −41 | 12 | 0 | 82 |
| 1 | −123 | −41 | 7 | 623 | 59 | 13 | 73 | −141 |
| 2 | −23 | −141 | 8 | 423 | 59 | 14 | 527 | 59 |
| 3 | 377 | −141 | 9 | 423 | 141 | 15 | 123 | −41 |
| 4 | 477 | −41 | 10 | 300 | 182 | 16 | 248 | 34 |
| 5 | 600 | −82 | 11 | 200 | 82 | | | |

**The two prototiles are P = (4, 5, 6, 7, 14) and Q = (15, 13, 3, 4, 14, 8, 16).** Put

    x = 12/25,    s = 13/25,    b = 41√3/100,    r = √13/4.

The following generalization includes both of Bayly's examples.

**Theorem 2.** Choose real parameters 0 < x < 1 and 0 < c < 1/2. Define

    s = 1 − x,    b = (1/2 + x + c)/√3,    r = √(c² + 3/4),
    cot t = 2c/√3,    60° < t < 90°.

Suppose b ≠ 1. For the construction below the pair is aperiodic. Every tiling decomposes canonically into the same five-piece groups. All side length coincidences compatible with these hypotheses are allowed. Sections 3–7 prove this for t ≠ 75°. The equal-angle case t = 75° is treated separately in §8.

To construct the general pair take v₀ = (0,0). Walk around the parent using the steps in §3, omitting the midpoint of 2–3 from the numbering. With ordinary Cartesian coordinates set

    v₁₃ = v₂ + (x,0),            v₁₄ = v₈ + (s,0),
    v₁₅ = (√3 b/2, −b/2),        v₁₆ = (1+x/2, b−√3 x/2).

Use the same vertex lists for P and Q. In Theorem 1 we have c = 1/4 and t = arctan(2√3). These parameters give two genuine degrees of freedom. Starting from the unique right angle of P, one path begins with equal lengths b,b. The other begins with different lengths 1,x since x < 1. This determines scale, x and b, hence c.

Each letter below labels a corner type on its own tile, independent of which hand is used. We retain distinct labels even when angle values coincide. Each length belongs to the side starting at that corner in the defining list.

| Shape | Corners in order | Corresponding angles in degrees | Outgoing lengths |
|---|---|---|---|
| P | A U R U B | 30+t, 120, 90, 120, 180−t | b, b, 1, x, r |
| Q | C D U E D E F | 300−2t, t, 120, 240−t, t, 240−t, 2t | r, 1+s, 1, r, s, r, r |

For a direct check let w = (c,√3/2), pointing at angle t. Then v₁₄−v₄ = v₁₅−v₁₃ = w. Rotating w by 120° gives v₁₆−v₈. Reflecting w across the horizontal axis and rotating by −60° gives v₁₅−v₁₆. Thus the four seams have length r. Substitution gives the successive headings, in degrees modulo 360,

    P     −30      30     120     180     180+t
    Q     180+t     0      60       t     180      120+t     300−t.

The headings give the displayed angles by subtraction. Each list turns positively through one turn with all turns less than 180°, so the closed polygons are strictly convex at every corner. Indeed, relative to any one edge, the subsequent steps project first positively and then negatively on its inward normal, with at most one intervening zero, returning to the starting height only at the end.

## 3. Existence via the Hat

Let H have boundary (0, 1, …, 12). The four pentagons below together with Q dissect H. The last two columns give the length and angle checks by the same substitutions.

| Copy | Vertex indices | Corners | Outgoing lengths |
|---|---|---|---|
| P₁ | 0, 1, 2, 13, 15 | U R U B A | b, 1, x, r, b |
| P₂ | 4, 5, 6, 7, 14 | A U R U B | b, b, 1, x, r |
| P₃ | 16, 8, 9, 10, 11 | B A U R U | r, b, b, 1, x |
| P₄ | 11, 12, 0, 15, 16 | U R U A B | 1, b, b, r, x |

For clarity, H is simple. Put k = √3 b/2. The lower chain 1 through 6 strictly increases in horizontal coordinate at heights at most −b/2. The upper chain read backwards from 12 to 7 never decreases in horizontal coordinate and has positive height since b < 2/√3. The left connector 12–0–1 lies at horizontal coordinates at most zero. The right connector 6–7 lies at horizontal coordinates at least 5/2+k. Each connector meets a chain only at its designated endpoint, and the walk is counterclockwise.

P₄ is reflected. The directed interior seams cancel in opposite pairs. The four seams with Q are 15–13, 4–14, 8–16 and 16–15. The other two are 0–15 and 11–16. The remaining boundary is H, with 13 on 2–3 and 14 on 7–8. Off these edges, add the winding numbers of the five positively oriented pieces. The result is one inside the simple parent and zero outside. This proves interior disjointness and, by closedness, coverage.

To identify H, split 2–3 at its midpoint, which differs from point 13. The fourteen headings, in units of 30°, are

    −5  −2   0   0   2  −1   1   4   6   3   5  −4   6  −3.

Even entries have length 1 and odd entries length b. This is precisely Tile(1,b) of [Smith et al., §6](https://arxiv.org/pdf/2303.10798#page=46). Replacing b by √3 gives the standard Hat. For a coordinate check, its thirteen vertices in the basis (1,0), (1/2,√3/2) are

    (0,0) (−1,−1) (0,−2) (2,−2) (2,−1) (4,−2) (5,−1)
    (4,0) (3,0) (2,2) (0,3) (0,2) (−1,2).

We use [Smith et al., Theorems 1.1, 2.1 and 6.1](https://arxiv.org/pdf/2303.10798) for the Hat's aperiodicity, existence and change of side ratio. Both ratios b and √3 are positive and different from one. The correspondence preserves orientations and the ordered incidences on both sides of each maximal boundary segment. In particular a translation period would transfer. Fix a tile and its translate and take the displacement between their corresponding tiles after the length change. On each finite maximal segment the two ordered lists of indexed sides fix all positions from its endpoint after the lengths change. Knowing the chosen tile fixes that endpoint from its place on the list. Thus the same displacement takes every neighbor to the corresponding neighbor. Propagate across the connected adjacency graph, using paths that avoid the locally finite vertices and cross sides transversely. The displacement is nonzero because distinct tiles correspond to distinct tiles. These results allow reflected copies and exclude even a single nonzero period. Thus H tiles and every H tiling has no period. Dissecting each H proves existence for P and Q.

## 4. Which corners can meet?

Consider any tiling by P and Q. Bounded diameters and a positive minimum area imply local finiteness. At a tile corner the incident angles sum to 360°. At most one tile can contribute a straight sector, meaning that the point is inside one of its sides. Call the point *full* if there is no straight sector. The actual corners sum to 360° at a full point and 180° otherwise.

Call a meeting *ordinary* if the constant and t coefficients in the angle sum agree separately with the target. For instance, BD is ordinary next to a straight sector. Theorem 1 needs only ordinary meetings.

For the fixed example in Theorem 1 the number t/180 is irrational. Otherwise the complex number z with argument 2t degrees and modulus one would be a root of unity. But z + z⁻¹ = 2 cos(2t) = −22/13. This is impossible. If zⁿ = 1, the polynomials defined by f₀ = 2, f₁ = X and fₖ₊₁ = Xfₖ − fₖ₋₁ give fₙ(z + z⁻¹) = 2. For n ≥ 1 these are monic integer polynomials, whose rational roots after subtracting 2 must be integers.

Ordinary meetings also suffice for Bayly's parameters a = 299, b′ = 240, d = 208, which give x = d/a, b = b′/a and c = (240√3 − 715/2)/299. Indeed 0.19 < c < 0.20, so 75° < t < 80°. For these bounds use cot 75° = 2−√3 and cot 80° = tan 10° < (2/3) tan 15° by strict convexity of tangent on this range. Section 7 shows that no extra meeting occurs in that interval.

**Ordinary meetings.** For the moment assume all meetings are ordinary. The following consequences suffice. Products of letters here denote multisets.

- **With a straight sector**, the only completions are RR and BD. Each angle exceeds 60°, so just two corners must contribute. Inspecting their coefficients gives the claim. In particular A, U, C, E and F occur only at full points.
- **At C**, the remaining sum is 60 + 2t. Only two A's can supply the constant 60, and they use the entire coefficient of t.
- **At F**, the remaining sum is 360 − 2t. A C would leave constant 60 to fill without changing the coefficient, which is impossible. Without C one needs at least two of B and E, so exactly two B's fit.
- **At A**, the remaining sum is 330 − t. A C leaves exactly one A. Without C there must be exactly one negative-coefficient term, B or E, since two already cost at least 360 in constant terms. Only U and R can then be added. B leaves 150, impossible, and E leaves 90, exactly R.

Hence C forces AAC, F forces BBF, and A forces either AAC or ARE. We have imposed no order on these sectors.

## 5. The forced neighborhood

Fix any Q and carry it to the displayed coordinates by an isometry, reflecting the entire configuration if necessary. We will compare sides starting at the same point on the same ray. If their lengths differ, the endpoint of the shorter side receives a straight sector from the longer side. In particular, if both far corners require full points, the lengths must be equal. We use 0 < s,x < 1 and √3/2 < r < 1.

**Neither side from C can be the shorter side on its ray.** At 16 this follows from F. Suppose a side running from 15 towards 13 continued past 13. At 13 this side would give a straight sector along the line 15–13. Thus D must meet B, and their shared ray must be the other ray of D, towards 3, with length 1+s. The B offers either x ending in U or r ending in A along this common ray. Both are shorter than 1+s and both end at full points. This is impossible. A straight sector along the *different* line 2–3 at 13 remains possible.

**The first two pentagons.** At 15, C requires two A's. Each of the two A corners must face one of the two sides from C. It offers b ending in U or r ending in B. The b option would require b = r since neither side can end short. Even then U cannot occur at F, which requires BBF. At 13 it is conceivable that U meets D, so first fix the tile along 15–16. It runs from A to B and is P₄. The AB edge of P occurs only once, and its distinct ordered endpoints and the prescribed half-plane determine the placement, even allowing reflections.

The second A at 15 shares a ray with the b side of P₄ going to 0, which ends at U. Using r against P₄ would leave b along 15–13, so b = r. But then B would coincide with U at 0. No ordinary meeting contains B and U together. Indeed their sum leaves 60+t, which is neither one available formal angle nor a sum of two or more with that constant and coefficient. Thus the second A uses b against P₄ and its AB edge along 15–13. This fixes P₁.

**The third pentagon.** At 16, F requires two B's. The second B shares a ray with the x side of P₄ going to 11, which ends at U. Its alternative side r ends at A. Both ends would have to be full, hence x = r, and no ordinary meeting contains A and U together. So x faces x, leaving the AB edge along 16–8. This fixes P₃.

![The outside pentagon has a unit side passing from point 8 through 14 to 7, forcing the split into lengths 13/25 and 12/25.](../figures/zweistein-contact.svg)

*Figure 2. The pentagon above the highlighted unit side belongs to a neighboring group. It supplies the straight sector at 14.*

**The decisive partial contact.** At 8 the E of Q and the A of P₃ leave 90°. This must be one R of a further pentagon. Its incident lengths are b and 1. The ray from 8 to 9 already carries a side of P₃ of length b ending at U. A unit side on that ray also ends at U, so it would force b = 1. Consequently the further pentagon uses b on 8–9. Its unit side follows 8–14 and continues to 7, since 8, 14, 7 are in that order on a line and the two distances are s and x.

**The fourth pentagon.** Point 14 is now inside that unit side. The D of Q there requires B, by the straight-sector test. From 14 toward 7 this B has side length x or r. The r choice would compare its far A with U at 7. Both require full points and they cannot coincide. Thus the x side goes from 14 to 7, and the AB edge runs from 14 to 4 against Q. This fixes P₂.

## 6. Every tile is accounted for

The four pentagons just forced are distinct, since they use their unique AB edges against four different sides of Q. A pentagon cannot belong to two such groups. Its AB edge has only one opposite whole neighbor.

Conversely every pentagon has an A corner. In AAC or ARE it meets a C or E, both exclusive to Q. On each Q the C at 15 already has the two A corners of P₁ and P₄. The E corners at 4 and 8 already have the A corners of P₂ and P₃, respectively. Their sector sums leave no room for any other A. This proves that every pentagon belongs to a group. It also excludes both possible single-species tilings.

Replace every group by its union. This is a tiling by H, and the replacement commutes with translations because the four specified sides are intrinsic to Q. Indeed Q has a unique U with different angles D and E immediately beside it, which fixes the indexing. A translation preserving the original tiling would preserve this H tiling by precisely the same vector. No such vector is nonzero. This proves Theorem 1 and the assertion for ordinary meetings in Theorem 2.

## 7. Exceptional angle sums

We now dispense with the assumption of ordinary meetings. For a multiset of corners add their formal angles to obtain h + kt. For a target m of 180 or 360, keep it as ordinary if k = 0 and h = m. Otherwise, when k ≠ 0, retain just t = (m−h)/k if strictly between 60 and 90. The following finite calculation uses degrees. Letters on a line are unordered within each word.

    ordinary 180    BD RR
    ordinary 360    AAC AER BBF DEU UUU BBDD BDRR RRRR

| t | Additional meetings summing to 360° |
|---:|---|
| 66° | AFF ADDF ADDDD |
| 67.5° | FFR AAAD DDFR DDDDR |
| 70° | AFU BCR AADR ADDU |
| 72° | DFF DDDF DDDDD |
| 75° | AAF ABC ABF BBC BER CRU FRU AADD ABDD ADRR DDRU |
| 80° | AFR BBE BCU CCD DFU ADDR DDDU |
| 82.5° | ADF CCR ADDD |
| 84° | BCC |

The only extra 180° meeting is AD at 75°. To reproduce the table, take all nondecreasing lists of two through five indices in ABCDEFRU, in total 36 + 120 + 330 + 792 = 1,278. Apply the preceding two tests to each list. No other list length can work since each angle is strictly between 60° and 180°. The [exact enumeration](../searches/heptagon-angles.py) uses only integer and rational operations. No geometric feasibility or cyclic order is assumed in this calculation.

For the rest of this section take t ≠ 75°. The straight-sector test still holds. In particular every A, U, C, E and F is full. Sides starting at B, R or D have full far ends. Sides starting at C also cannot be shorter on a shared ray by the directional argument in §5. We will apply these facts before assuming any neighborhood.

**Step 1. Every C still requires AAC.** At 70° and 82.5° the triples BCR and CCR fail because the unit side of R would face a shorter side from B or C, which we have just ruled out. At 84° every F requires BBF. From F towards C a B must give r ending at A or x ending at U. Full ends require an exact match and C cannot meet U. Thus C receives A, eliminating BCC.

At 80° there are two more possibilities to eliminate. First, CCD requires both sides of D to match r, hence D is at 14 and s = r. At each far end E meets a neighbor of C. This must be D since E with F would leave a 40° gap. But then the two C's on their shared ray both lead to F, again leaving a 40° gap.

Second, in BCU the B and C must match at r, leaving x from B towards U. The sides towards U from B and C are shorter than one and cannot end short. Thus U has sides b,b. Against x it cannot stop short except at R. Another R would have to complete the remaining length with b or 1, impossible since 2b > x and 1 > x. Thus b = x. At 80° this implies b > r, impossible on the other ray towards C. For the inequality, cot 80° = tan 10° lies between π/18 and (2/3) tan 15° by strict convexity. Hence 0.15 < c < 0.155, giving r < 0.88 and b = (1/2+c)/(√3−1) > 0.88.

**Step 2. At every C the two A's give the expected sides.** Neither r side at C can end short. If b ≠ r then neither A can use b against C. Even for b = r they cannot make different choices. In that case the shared ray between them would end with B and U together, which the lists now exclude since BCU has been eliminated.

Suppose both A's used b against C. This puts U at F, possible only at 70° and 80°, and also puts U at 13 with D. Here b = r implies x = √3r − 1/2 − c > √3 − 1. Indeed this expression decreases with c up to 1/2, by differentiation. In particular 1+s < 2r and 1+s−r < x.

If the meeting at 13 is DEU, the E faces the long side 1+s of D, since U already faces the side towards C. Every side from E is shorter, so it must end at D at 14, the only possible end beside a straight sector. Its length is s or r. The rest of the long side must then be completed by B, with one side of length x or r since its far end is full. Yet the remaining length is either 1 or 1+s−r, respectively too large or too small.

At 80° a DFU meeting is impossible because F would face 1+s with an r side ending too soon at a full C or E. It remains to consider ADDU at 70° and DDDU at 80°. If A faces the long side, it ends short after r, since b = r. Its end must be B, requiring D to finish the length 1+s−r. But this lies strictly between s and r and no side of D has that length. Otherwise D faces the long side and must also offer 1+s since both far ends are full. Its other side leads to C and faces the last corner, D or A. A D must match this side exactly, bringing C or E to C. An A also matches it exactly because b = r, bringing U or B to C. Both outcomes contradict Step 1. This exhausts the possibilities. Hence every Q forces P₁ and P₄.

**Step 3. Finish the reconstruction.** Every F now meets B from P₄, so it requires BBF. This excludes AFU. The only possible remaining meeting of A with U is ADDU at 70°. Each D in such a meeting would have to be at 14 because D at 13 already meets B. The two D corners cannot be adjacent. Their sides would match exactly by fullness, bringing E to E, which leaves only 20°. Hence both sides of A face D corners at 14. Its r side towards B cannot match either length. Equality puts B with E, leaving 80°, which cannot be filled at t = 70°. A shorter side from D would put E beside a straight sector. If r < s and B stops short, a further D must finish the length s−r, smaller than both r and s. This too is impossible.

Thus A never meets U. The arguments in §5 for P₃, the outside right angle and P₂ therefore apply unchanged. Each D at 13 now meets B from P₁, and each D at 14 is in a straight-sector meeting with B from P₂. Each E already meets A and R. Thus no extra meeting in the table survives, since every extra contains C, D, E or F. Section 6 accounts for all pentagons and transfers any period to the parent. This proves Theorem 2 for t ≠ 75°.


## 8. The angle coincidence at 75°

Here c = √3−3/2 and b = 1−s/√3. We must allow the equal angles A and B to exchange roles. The same issue arises for C and F.

Write Z for either A or B, and K for either C or F. Here is the full
geometry needed for the argument. Each length follows its corner.

    P       A   U   R   U   B
            b   b   1   x   r
    Q       C   D   U   E   D   E   F
            r  1+s  1   r   s   r   r
    index  15  13   3   4  14   8  16

In units of 15° the angles D,R,Z,U,K,E are 5,6,7,8,10,11. Taking
two to four terms in nondecreasing order with sums 12 or 24 gives

    12     DZ   RR
    24     DUE   RZE   RUK   ZZK   UUU   DDRU   DDZZ   DRRZ   RRRR.

The first line applies beside a straight sector. The other applies at a
full point. Local finiteness follows from the uniform diameter and area
bounds. U, K and E are always full. When two sides start on a common
ray, the shorter cannot end at a necessarily full corner. At an interior
Z the next native corner on its bank has to be D, and at an interior
R it has to be R. In particular if a side of length L ends at a full
point, every side facing it from the other bank must stop by that point.
No U can coincide with Z, even with other corners present.

We use x < b < 1 and 4/5 < r < 1, immediate from the parameters. At a Z
the two incident lengths are r and either b or x, with the non-A–B side ending at U.
Here b, x and r name specific sides of P by their positions in the
table, even when two of their lengths agree. In particular the r side
means A–B. Once a directed side in the table and the half-plane of
the copy are known, the copy is fixed, including its hand.

**When b differs from r.**

At F both r sides lead to full points. The option RUK would require
b or 1 from R, ending at U, to equal r. Hence F has two Z corners.
Consider the pentagon on 16–8. Its side has length r, since every
option either has length r or ends at U. Using its x side when x=r
would put its U at 8. The required D there would then face that
pentagon’s unit side. This cannot happen. The s and r sides of D end
at full corners too soon. Its 1+s side would run past R and require
a second R to continue for at most s to the full U endpoint. But
s = 1−r < b in this case. Thus the pentagon uses its A–B side.

At 8 the remaining corner is R. B cannot occur there since its x side
ending at U is shorter than either side of R. Thus A is at 8, fixing
P₃. The R uses b along P₃’s b side and its unit side along 8–14,
passing through 14 and ending at U at 7. The D at 14 requires Z.

This Z uses x toward 7. A longer side would pass U. An r shorter than x
would leave b or x toward 4, both longer than r and thus passing
the full E there. Equality r=x would put Z beside U at 7. This fixes P₂.

![Two pentagons at t equal to 75 degrees, with the sides of length r emphasized.](../figures/zweistein-coincidences.svg)

*Figure 3. At 75° the A and B corners are both 105°. On the left x = r. On the right x = 1−√3(1−r), giving b = r. The highlighted edges all have length r, so the proof must distinguish them by their positions.*

**When b equals r.**

Here s = √3(1−r) > 1−r, s < 2/5 and x > 3/5.
A Z cannot face a unit side from its start **if the unit side has a full
far end**. The lengths b and x end at full U too soon. The side r ends
at Z and needs a D continuation of length at least s > 1−r.

Start at E at 4. In DUE the D cannot face the unit side to 3,
since s and r end too soon at full corners and 1+s would pass U.
Against the r side to 14, s is too short and 1+s would require a
Z continuation from 14 of length at most 1+s−r < x, also impossible.
An equal r side of D from index 13 places C beside D at 14, which
is forbidden. An equal r side of D from index 14 leaves s ending in
E against the other side of U. Every side incident to U has length at least
x, greater than s. This excludes DUE.

In RZE at 4, R faces the unit side toward 3 by the unit observation.
R uses 1 there, leaving b ending in U toward Z. The Z cannot use x
against b, or r there as this would put Z beside U. It must use b.
Thus A is at 4 and its r side runs to 14, fixing P₂.

At E at 8, DUE would require D toward 14. Indeed none of its sides
can face the r side to F, since an equal side ends in C or E, both
incompatible with F. If D uses s toward 14, it places E beside the
D and B already there, impossible. A longer D side would pass 14 and
have to agree with the entire length s+x = 1, since P₂ follows
from 14 to 7, a full U, and the longer side ends at a full corner.
No D side has length 1.

Thus 8 has RZE. If R faces the r side to F, R must use b there,
leaving a unit side ending at U against Z, impossible. Hence R faces
14 and must use 1, by the same continuation along P₂ to 7.
Its other side b forces A using b as at 4. This fixes P₃.

**Finishing both cases.**

At F the presence of P₃ forces the other corner to be Z. This Z
faces P₃’s x side to U and Q’s r side to full C. It must use x
against x. Longer sides would pass U. If r=x, using r would put Z
beside U. If r<x, using r would leave b or x too long along Q. Thus P₄ is fixed.

At C the remaining Z faces P₄’s b side to U. Longer sides would
pass U. The x side is too short and r=b would again put Z beside U. Suppose r < b and the
Z uses its r side along b. If x ≤ r, the Z at the end of r requires
a D continuation of length at most b−r. Every D side has length
at least min(s,r), which exceeds b−r since s ≥ 1−r. If x > r,
the other side of Z toward 13 has length x or b, runs past D at
13 and ends at U. That D needs a Z continuing for at most b−r < r,
less than every Z side. Hence b faces b, fixing P₁.

The four assigned pentagons use their A–B sides against four distinct
sides of Q. No pentagon can be assigned twice. At C, F and both E
all Z positions are already filled, by ZZK and RZE. At any remaining point with Z
the angle list has exactly as many D as Z, counting native corners
only. Every D already comes with its own assigned B, from P₁ at 13
or P₂ at 14, and these B corners are distinct. Hence every pentagon
is accounted for. The grouping is translation-equivariant, since
one follows the four indicated Q sides to the unique assigned copies.

Thus §6's period argument applies here too. This completes the proof of Theorem 2.

![A patch of pentagons and heptagons with one five-piece parent picked out.](../figures/zweistein-window.svg)

*Figure 4. The four emphasized sides pick out one group in a finite patch of the example from Theorem 1. The proof recovers a group at every heptagon, including those in the opposite hand.*

## 9. Evidence and scope

The proof of Theorem 1 needs only elementary geometry, the short angle argument in §4 and the published Hat result. The general theorem adds the explicit finite angle table of §7 and its exceptional cases. All the sums are linear in t with integer coefficients. Neither theorem depends on a search for a plane tiling or a numerical test for periodicity.

**Replay.** From the repository root, prefix each command below with `mise exec -- conda run --no-capture-output -n arisearch`. Use the locked environment with assertions enabled.

    python research/searches/switch-heptagon.py
    python research/reviews/heptagon-attack.py
    python research/searches/heptagon-angles.py
    python research/reviews/heptagon-family.py
    python research/reviews/heptagon-75.py
    python research/reviews/heptagon-entire.py
    python research/searches/heptagon-window.py
    python research/searches/zweistein-figures.py

The [integer checker](../searches/switch-heptagon.py) verifies the [coordinates](../certificates/switch-heptagon.json), orientation, strict convexity, lengths, headings, cancellation and parent simplicity. The [independent check](../reviews/heptagon-attack.py) uses 6,175 multisets of the twelve individual corners. The [angle record](../certificates/heptagon-angles.json) gives all sums in §7. An [independent symbolic calculation](../reviews/heptagon-family.py) recovers the family geometry and the table before merging equal labels. A [separate check](../reviews/heptagon-75.py) tests the local constraints at 75°. An [ordered enumeration](../reviews/heptagon-entire.py) uses a further independent implementation. The [atlas window](../searches/heptagon-window.py) is a finite illustration. Its 1,156 parents give 5,780 pieces. The infinite tiling and the universal assertion come from the proof.

**Related work.** Smith, Myers, Kaplan and Goodman-Strauss, [*An aperiodic monotile*](https://arxiv.org/abs/2303.10798), *Combinatorial Theory* 4(1), 2024, provide the nonconvex parent and the theorems cited in §3. Teruhisa Sugimoto, [*Aperiodic sets of three types of convex polygons*](https://arxiv.org/pdf/2404.00534#page=14), §2.2, dissects Tile(1,1) into four pentagons and one heptagon with two pentagon types and disallows reflections.

Andrew Bayly's [*An Aperiodic Set of Two Convex Polygons*](https://doi.org/10.5281/zenodo.23845916), October 2026, §2, introduces the same two-parameter dissection. His P,Q,R,S correspond to our 14,16,15,13. Normalize his parameters by taking x = d/a and b = b′/a, where b′ denotes his second side length. Theorem 2 treats the open region 0 < x < 1 and 1/2+x < √3 b < 1+x with b ≠ 1. This includes his October example. His Theorem 1 uses a computer enumeration at that point. Sections 6 and 7 ask about uniformity. Our proof establishes the grouping and aperiodicity conclusions across this region. It does not assert identical counts of the surviving finite neighborhoods in his computation.

In [Bayly's December revision](https://doi.org/10.5281/zenodo.25464560), §2 takes a = 4, b′ = 3 and d = 2. Thus x = 1/2, b = 3/4 and c = 3√3/4 − 1 lies strictly between 0 and 1/2. In §5 his neighbor E has incident sides of lengths 3 and 4. Either extends past P (our point 14), just 2 units away. In our family b can be shorter than 1 − x, so §5 here first determines which side follows 8–14. His §8 cites this project's two-parameter result.

The [literature record](../literature/zweistein-2026-12-20.md) compares both versions and identifies the pieces. The mathematical checks received independent project review, which is distinct from journal peer review.