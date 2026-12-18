# Regular pentagon and strictly obtuse heptagon, including repeated 144° corners

18 December 2026. **Proof with finite computation. [Independent project review](../reviews/rank-regular-independent.md#regular-pentagon-audit) passed.** No literature priority is asserted.

## Exact classification

Take a regular pentagon P of unit side and any convex heptagon Q with all its interior angles strictly between 90° and 180°. The unmarked pair tiles the plane if and only if one of the following four rows holds, in some starting position and traversal of Q. A lattice tiling exists whenever any row holds. The test allows reflections and arbitrary contacts. A row is a sufficient condition for the two actual polygons and does not prescribe a rule for other tilings.

Number Q vertices 0 through 6, with interior angles qᵢ. Side i starts at vertex i and has length lᵢ. The pair ij in the table means qᵢ + qⱼ = 252°. A digit in the unit column requires that side to have length 1.

| Row | Corners of 144° required | Pairs | Unit | Further lengths | Lattice faces |
|---|---|---|---|---|---|
| S | 0 | 12, 34, 56 | 0246 | none | 4 |
| A | 0 | 13, 24, 56 | 0246 | l₁ = l₃ | 8 |
| B | 0 | 15, 26, 34 | 0246 | l₁ = l₅ | 8 |
| D | 1, 2 | 03 | 012 | l₃ = l₆ | 4 |

For D the polygon angle sum implies q₄ + q₅ + q₆ = 360°. Rows S, A, B and their [explicit gluings](mixed-regular-heptagons.md) apply even when there are additional 144° corners. Their earlier necessity proof required a unique such corner. The finite proof here covers all multiplicities directly, with unbounded angle denominators and arbitrary real side lengths. Eight faces can be necessary by the examples in the earlier result.

## The fourth gluing

Take Pᵢ and Qᵢ for i = 0,1, all in positive hand. Use the Q numbering in row D, reflecting the prototype first if necessary so the orientation is positive. Write j = 1−i. Pair sides by reversing their boundary traversals.

* Pᵢ sides 0, 2, 3 meet respectively Qᵢ side 1, Qⱼ side 0, Qⱼ side 2.
* Pᵢ sides 1 and 4 meet the like-numbered sides of Pⱼ.
* Qᵢ side 3 meets side 6 of Qᵢ. Sides 4 and 5 meet the like-numbered sides of Qⱼ.

The paired lengths agree. Each cycle taking a side to the successor of its mate has length three. Reading only the Q corner numbers from the cycles gives two copies each of (1), (2), (0,3) and (4,5,6), disregarding order. All remaining corners are pentagon corners. The row equations give 360° for every link. These identifications form a connected closed oriented flat surface. The links are circles by the paired interval ends and connected vertex cycles. The complete simply connected universal cover develops isometrically onto the plane, since arbitrary finite segments lift by completeness and the plane is simply connected. Its deck transformations are free orientation-preserving isometries, hence translations, forming a lattice by compactness. In particular a pair within the same Q orbit poses no obstruction. The same covering argument applies to the three earlier gluings.

An exact example uses

    q = (126°,144°,144°,126°,120°,120°,120°),
    l = (1,1,1,r,r,r,r),       r = (1 + 2 cos 36°)/√3.

Give the first three directed sides arguments −36°, 0°, 36°. Their sum is 1 + 2 cos 36°. The remaining arguments are 90°, 150°, 210°, 270°, giving sum −r√3. These positive lengths with successive exterior turns in (0°,90°) totaling 360° close a strictly convex heptagon. Indeed the transverse coordinates relative to each directed side first increase and then decrease back to zero. This example needs D since only three sides are unit. Four faces are minimal here. A lattice cell must have equal species counts and some PP edge by the counting below. Two P copies meeting along an edge cannot be translates since a regular pentagon has no parallel pair of sides.

The [drawing](../certificates/regular-multiple.json) is generated over the 60th cyclotomic field by the [replay](../searches/regular_multiple.py). It checks the paired endpoints modulo lattice translations and equality of the basis determinant with total area. The drawing numbers are decimal approximations only.

## Why these rows suffice for a search

Strict obtuseness forces whole-side contacts and trivalent vertices. No sum of corners can fill a half-plane and precisely three corners are required for a full turn. Counting tiles anchored in a square of side R, their counts p and q and vertex count V satisfy

    5p + 7q = 3V + O(R),
    540p + 900q = 360V + O(R).

Finite diameters and positive areas give local finiteness, p+q of order R², and O(R) tiles in a bounded boundary strip. Thus p−q is O(R), and both species occur. For a lattice cell there is no boundary error. PPP vertices are impossible. Let X,Y,Z count PPQ,PQQ,QQQ vertices. Then 2X + Y = 5p + O(R), X + Y + Z = 4p + O(R), whence X − Z = p + O(R). A PPQ vertex exists, so root Q at the corner of one such vertex. Then q₀ = 144° and l₀ = l₆ = 1.

Assign equality labels to Q sides starting at this root, with 0 the unit label. The first six positions run over all partitions of six elements, represented by naming labels in order of first occurrence. Append a final 0 and retain the lesser of each word and its reversal after renaming by first occurrence. This fixes the root and allows either traversal. We get 117 words, including 19 with exactly two labels. Multiple rooted words may describe the same unrooted pair. All angle variables on Q other than the root remain free initially subject to the polygon sum.

## Complete finite reduction

The replay uses the [signed stars and angular descent](obtuse-four.md) of the four-length computation. Here are the details of the tests and the projection specific to regular P. Global indices 0 through 4 are on P and 5 through 11 on Q. The unknowns xᵢ = (angleᵢ−90°)/90° belong to (0,1). Their polygon sums are 1 and 3. Every pentagon xᵢ equals 1/5, and the rooted PPQ gives x₀+x₀+x₅=1.

At a vertex, cyclically order the three labeled corners with a hand on each. Enumerate all choices modulo cyclic permutation and simultaneous reflection, requiring the three touching side lengths to match. For each of the three sectors, record the neighbors across its incoming and outgoing native sides, in native index order. A neighbor record (t,j,s) gives species, native side and relative traversal sign. Coinciding native directions have s=+1. In terms of the two placement hands, s is minus their product. These data give three transitions from one neighbor record to the next around host tiles. The star equation sets the sum of the three x values to one. Stars with the same equation are grouped after replacing all P corner indices in equations by 0. The signed stars themselves retain all indices.

A transition at one end of a side must have the same neighbor record supported at its other end. Delete unsupported stars to stability. Require every host corner and a mixed star to remain. At each step of the search keep an affine system of angle equations and a set of available stars. A tiling in that branch uses only available stars. Apply the following tests.

1. Reduce augmented rows with exact integer operations. Reject a nontrivial row whenever its right hand side is not strictly between the sum of its negative coefficients and the sum of its positive coefficients. This follows from the open box. Delete a star if adding its equation fails such a test. Apply endpoint deletion again. One further rejection uses the [reflection obstruction](unrestricted-obtuse.md). If an angle reflection is implied on a polygon and exactly one pair of reflected labels differs, reflecting closure and subtracting gives a nonzero length difference times a nonzero difference of side directions equal to zero.
2. Collect the available stars by proportional residual equations modulo the system. The zero group is implied. When a corner or the mixed requirement lacks any implied available star, choose one such requirement and branch over all nonzero groups meeting it. Each child adjoins the corresponding equation. After a child remove its group from later siblings, since any tiling using that group has already been covered.
3. Otherwise test the available implied stars alone. Require endpoint support again. Construct complete crowns around both hosts from the surviving transitions by cyclic composition and require reciprocal support to stability as specified below. If the test fails, every tiling on this branch uses some additional nonimplied equation. Branch as in step 2 over every nonzero remaining group. Every child strictly increases rank.
4. Whenever enough equations for any one of S, A, B, D are implied, the branch has a periodic alternative for every actual metric. The replay lists all eligible rows in all seven root positions and both traversals satisfying the length tests. Implied equations need not be available in the branch since this alternative can use different stars. For D the check also includes the implied QQQ sum. Every branch with the required support is covered by some row, verified by an assertion. No unsuccessful quotient search enters this test.

For reciprocal crown support, replace **neighbor** records for P by the single symbol (P,0,−1). Keep intact the host slot indices and all records for Q. This projection is legitimate because a regular P at the other end of a side can always be relabeled in either hand with the contacting side numbered 0. It has no distinguished corner. In particular, if a tiling survives the available-star restrictions, all relabelings of the P copies also survive. The initial conditions are invariant under these relabelings, excluded groups are specified by equations independent of P indices, and every tiling supplies its own endpoint support.

For a host side i with projected neighbor record (t,j,s), a supporting crown on t must point back on j to the host on i with sign s, after projection. If the host record on i+δ is (u,k,d), for δ=±1, the neighbor must show (u,k−δd,−sd) on j+δs, again after projection. Indices wrap within the corresponding polygon. This uses the other incident sides of the third tile at that endpoint and the hand-product sign rule. For t=P choose the allowed labeling just described before applying the formula. When the third tile is P its resulting record projects to the same constant independent of the chosen label. The projected test can admit extra crowns. Every actual crown has the required support by the actual neighboring copies, so none can be lost when deletion is repeated.

## Replay and scope

The search uses the repository lock for Linux x86-64, Python and Sage, with assertions enabled, one process, no random seeds or solver and no cutoff in the proof domain. The certificate stores every rooted length word, counters and the drawing. Earlier exploratory runs restricting the root choices or omitting D were discarded. Run

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular_multiple.py

| Lengths | Rooted words | Angular visits | Unsupported | Reflection | Row accepted |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 59,793 | 38,804 | 0 | 1,140 |
| 2 | 19 | 12,488 | 6,048 | 301 | 737 |
| 3 | 50 | 807 | 290 | 21 | 43 |
| 4 | 37 | 71 | 37 | 2 | 3 |
| 5 | 9 | 9 | 9 | 0 | 0 |
| 6 | 1 | 1 | 1 | 0 | 0 |

Row acceptance sums the early and final implication tests. Counters do not include every interior branching or sibling exhaustion as a rejection. The accepted angle spaces need not all have realizable metrics. This proves existence of a periodic alternative whenever there is a tiling. It says nothing about whether an individual tiling must be periodic.

## Extension to commensurate rational-angle pentagons

In the same strictly obtuse setting the periodic-alternative conclusion also holds when P has all angles rational multiples of π and all its side lengths commensurate. No rationality or commensurability is required on Q. In fact P must be regular.

Scale lengths to be rational and rotate P so that one side is horizontal. The five directed unit vectors are distinct roots of unity and admit a vanishing sum with positive rational coefficients by closure. Take a nonempty support-minimal such sum and divide its directions by one of its own directions. Let N be the least common multiple of the resulting orders. For completeness, the short-root argument of the [equilateral case](rational-equilateral-heptagons.md) works with positive rational coefficients here.

If p² divides N, collecting powers of ζ_N by exponent modulo p gives p coefficients in the (N/p)-th cyclotomic field. The first p powers of ζ_N are independent there by the cyclotomic degree formula. Every group vanishes and minimality leaves only the residue zero group containing 1, contradicting minimality of N. Thus N is squarefree. Let p be its largest prime factor. Group directions as powers of ζ_p with coefficients sums of rational multiples of (N/p)-th roots. The extension degree is p−1, so the p coefficients are equal. Their common value cannot be zero by the same minimality argument. All p groups occur, hence p ≤ 5.

For p=2,3 the lower roots are signs. Apart from an opposite pair, all terms within a group therefore have the same sign. The directions are distinct and the common coefficients agree, so the minimal support is an opposite pair or a regular triangle. Neither is possible here. Every pair of pentagon directions has a separating arc of at most two successive gaps, strictly less than 180° by obtuseness. A regular triangle would require an additional direction in each of its three 120° gaps, but only two directions remain. The only possibility is p=5. Each group is then a singleton with equal weighted value, so all five weights agree and the five directions form a regular pentagon. This uses the original closure coefficients since the minimal support is the full set. Scaling P to unit side gives the classification above.
