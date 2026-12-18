# Three side lengths for an obtuse pentagon and heptagon

18 December 2026. **[Adversarially reviewed](../reviews/obtuse-three-independent.md) for the stated domain and exact construction.**

Consider an unmarked pentagon A and heptagon B with every angle strictly between 90° and 180°. Exactly three distinct numerical lengths occur among their twelve sides. Reflections, partial contacts and tilings omitting a species are allowed at the outset.

**Claim within a restricted domain.** Suppose each length occurs at least twice and at most six times, counting both polygons together. If the pair tiles the plane then it has a lattice tiling with 4, 6, 8, 12 or 16 tile orbits, half of each species. The bound 16 is attained. The computation includes additional length words specified below.

**Example.** There is an open two-parameter family of these pairs with just one plane tiling up to isometry for each pair. The smallest translation cell always has 16 faces. A designated member has coordinates in a sextic number field.

## Exact family and example

Use length words 00102 and 0112122. Side i starts at vertex i, numbered locally from 0, with global corner names 01234 and 56789ab in hexadecimal. The length multiplicities are 4,4,4. For a real variable t write

    U(t) = (1−t²+2it)/(1+t²).

Use unit complex numbers a=U(A₀), b=U(B₀), c=U(C₀), d=U(D₀) and e=−1/(a²cd). In the next formula letters are these numbers, independent of corner names. Prescribe the unit complex numbers of the interior angles by

    A    a, ae/b, bc/e, de/b, b
    B    1/(ae), 1/(ac), 1/(cd), 1/(de), c, d, e.

Start each polygon at the origin pointing along the positive real axis. Multiply the heading by minus the conjugate of the angle unit at each subsequent vertex. For each numerical label sum the headings of its sides on A and on B separately. The real and imaginary parts give two rows per polygon in a 4×3 matrix M. Closing lengths form its right kernel. Let F,G be the determinants of the submatrices using the two A rows with, respectively, the first or the second B row.

At the designated member take A₀=8/7 and C₀=7/2. For B₀ take the unique root between 11/10 and 6/5 of the irreducible polynomial

    1043137388987874383139013 t⁶ + 34759349308652022054598376 t⁵
    + 26873324092953100656574569 t⁴ − 51686785212448603014671588 t³
    − 60756090075068467079798301 t² + 44971726435088815435445036 t
    − 6883658070597282836949857.

For D₀ take the unique root of the linear gcd of the numerators of F and G as functions of D₀ over Q(B₀). Normalize the kernel vector to length 1 for label 0. The [exact replay](../searches/obtuse_three_sextic.py) checks the isolating interval, gcd, rank two of the A rows, the nonzero determinant of the Jacobian of (F,G) in (B₀,D₀), positive distinct lengths, strict support inequalities against every side, all twelve angle units in the open second quadrant and no two equal. The [certificate](../certificates/obtuse-three-sextic.json) stores lengths in increasing powers of B₀, a quotient and decimal geometry for drawing.

Since the A rows remain independent, F=G=0 suffices for both closures locally. The implicit function theorem supplies B₀,D₀ near this point for every A₀,C₀ in a sufficiently small open neighborhood. All strict inequalities persist, and kernel normalization varies continuously. Both parameters are recoverable from the angles at two designated corners. Because the length words have no nonidentity dihedral symmetries fixing their labels and length order persists, distinct parameters give distinct shape pairs even up to similarity.

By the [obtuse contact and counting argument](unrestricted-obtuse.md), every admitted tiling is edge-to-edge and trivalent. Indeed at an interior side point no sum of corners can be 180°, and precisely three corners fit at a vertex. Counts m,n of the species and V of vertices in a square of side R satisfy

    5m+7n = 3V + O(R)
    540m+900n = 360V + O(R).

The discrepancy is supported in a bounded-width strip, by finite diameters and positive areas. Thus m−n is O(R), both species occur and a mixed seam exists. In a lattice cell m=n exactly.

A crown lists the neighbor across each side. Each entry gives the neighbor's native side with a sign indicating whether native traversals agree (+) or oppose (−). Both signs are allowed. The only possible crowns by lengths and angle sums at the designated metric are

| State | Neighbor records |
|---|---|
| A0 | +5 −1 +6 −1 −b |
| A1 | −5 −3 +7 −3 +8 |
| B0 | +0 +2 +2 +4 +6 −8 +a |
| B1 | −0 +9 +9 −a +7 +b −4 |

For the finite check enumerate each neighboring native side of the right length, both signs, with matching exposed lengths between consecutive choices. The two presented corners and the host corner must multiply to 1 in the angle units. Since the angles are strictly obtuse this is equivalent to sum 360°. The only triples used by the four crowns are

    05b 069 126 145 237 348 79a 8ab.

Each product is identically 1 by the displayed formulas. Other potential crowns remain impossible on a small neighborhood since there are finitely many and each fails a strict test there after shrinking the neighborhood.

Across a host side i with neighboring side j and sign s, the reciprocal crown must point back on j. If the record on i+δ for δ=±1 is side k and sign d, then the record at j+δs of the reciprocal crown must be side k−δd of the same species and sign −sd, wrapping native indices within each polygon. This follows by matching the third tile at that endpoint. The replay verifies that exactly one crown matches across each side. The neighbor's placement hand is minus s times the host's. The eight signed states are connected by these transitions and each transition reverses on its specified mate.

There is a 16-face translation quotient. Its sides are paired by equal lengths and reversed boundary traversal, and its links are three-corner circles with sum 360°, verified on the eight triples above. Gluing gives a compact oriented flat surface, whose universal cover develops isometrically onto the plane by completeness. The deck transformations are free orientation-preserving Euclidean isometries, hence translations, forming a rank-two lattice by compactness. At the designated parameter the replay also develops all faces, verifies that every paired side differs by an integral period combination and checks the period determinant against the total area.

Every tiling contains all eight signed states. Align one tile of the same state in two tilings. Matching a side and a hand determines its neighbor's placement, and the transition determines that neighbor's crown. Thus all neighbors agree, and induction through the connected face adjacency graph forces equality of the tilings. In a translation cell each state has the same number of occurrences by the reversible transitions. In A0 the record −1 on side 1 pairs the same state in the same hand to itself by half-turn. The paired tiles differ in orientation, so these orbits are distinct. Their common multiplicity must be even. This proves both the minimum and uniqueness throughout the local family.

## Classification domain and algorithm

The [producer](../searches/obtuse_three.py) and [batch replay](../searches/obtuse_three_run.py) use the signed vertex representation and angular descent of the [four-length computation](obtuse-four.md). The [cross-check](../reviews/verify_obtuse_three.py) lists the restricted-growth words on three labels of lengths 5 and 7 concatenated, with a shared length and all three letters present. Disjoint palettes are already impossible by the mixed seam argument. Removing duplicate representatives under independent dihedral relabelings of the two polygons and first-occurrence renaming gives 1,239 pairs.

For each host let N be its mixed crown count before any angular or reciprocal pruning. For each host side build a 3×3 transition matrix counting the choices of equal-length neighbor side and sign by their left and right exposed labels. The trace of the product counts closed crowns. Subtract the same trace restricted to neighbors of the host species. The cross-check selects every pair with product N(A)N(B) at most 5,000,000 and all pairs with multiplicities (2,4,6). This includes every palette with multiplicities between two and six. Counts for the five multiplicity triples (2,4,6), (2,5,5), (3,3,6), (3,4,5), (4,4,4) are respectively 194, 112, 130, 330, 78. The 121 extra palettes yield 965 in total, with 692,143,091 raw mixed crown pairs. A zero factor excludes tiling outright.

A signed star records the three sectors at a vertex by native corner and hand, modulo cyclic shift and global reflection. The three sectors determine transitions between neighbor records on the two incident sides of each sector. Reversal of hand reverses the order in which the circuit reaches the sectors, and the relative sign is minus the product of adjacent hands. The earlier checker reconstructs all 2,312 distinct transition sets before imposing lengths. Retain stars with three agreeing length matches. A record present at one endpoint of a host side must also occur at the other, so repeatedly delete unsupported stars. Require all corner indices and at least one mixed star.

### Selecting individual stars first

Let V be the available stars and S a set of selected stars. The search covers tilings whose occurring signed star set T satisfies S ⊆ T ⊆ V. Maintain the two polygon angle equations and the star equations already selected. Write xᵢ=(αᵢ−90°)/90°. Each xᵢ is in (0,1), sums on A,B are 1,3 respectively, and each triple in T has sum 1. The initial obligations are to hit the choices for each corner and the choices for mixed stars. Every selected star also requires an opposite endpoint for each incident side record. An obligation disappears when met by a selected star. These tests are necessary even if a single star meets several obligations.

Pick an unmet obligation of smallest cardinality in V. An empty one excludes this branch. Iterate the candidate stars in bit order, adjoining each to S with its angle equation. After visiting a child remove its specific star from V for later siblings. For any admissible T the first choice in T therefore has a branch. If a candidate equation is impossible, all stars giving that same equation can be removed. Occasionally the code screens all candidates against the current row tests and repeats endpoint deletion, checking all selected stars still survive. A previously verified flat quotient using only implied angle equations covers the entire branch, since an alternative tiling need not respect S or V.

When all obligations are met or 12 stars have been selected, switch to the earlier angular recursion, dropping the requirement to realize S but keeping its equations. Two costly palettes 00011/0121202 and 00011/0120212 instead start that recursion directly after a full crown and reciprocal prefilter with no angle equations. Only stars occurring in the surviving crowns are needed there.

### Finishing an angle space

Here are the retained rules of the earlier recursion. Primitive integer row reduction tests consistency and that each nonzero row's right side is strictly between the sums of negative and positive coefficients. A reflection matching all angles but leaving exactly one pair of unequal lengths is impossible by subtracting reflected closure, as in the earlier proof. Delete impossible stars and unsupported endpoints. Among the rest, group stars by proportional nonzero residual equations. An available star with zero residual is implied. If an obligation for a corner or mixed star lacks an implied choice, branch on the groups meeting it, dropping each group after its child. Otherwise try just the available implied stars, requiring endpoint support, complete cyclic crowns and reciprocal crown support to stability. If this fails, a tiling requires some extra equation, so branch over every remaining nonzero group. Each such child strictly increases angular rank.

Supported implied stars either yield a quotient or undergo the extra checks below and the earlier two-row and crown-frequency tests. The two-row test eliminates a variable from two equations and applies the same strict interval bound. The frequency test counts occurrences of three consecutive records on a tile and their reversed descriptions across the central seam. Large-square limits normalized by the A count give nonnegative crown frequencies with sum 1 per species and equal frequencies of paired descriptions. An echelon row contradicting nonnegativity excludes that restricted support and triggers the additional-equation branches. No failed quotient search is an exclusion.

### New closure and incidence checks

The subscript on α is the global hexadecimal corner label, while local side numbers refer to positions in one word. All hypotheses on x are checked by integer row reduction.

* **Palindromic chain.** In 00112/0j02222 for j=0,1,2, triples 059, 089, 05b and 167 imply α₅=α₈ and α₉=α_b. Omitting B side 1 leaves the chain of sides 022220 with palindromic turns. Reversing the chain gives its mirror image. Closing its endpoint chord forces the endpoint angles α₆=α₇, so one may adjoin 166.
* **Pentagon reflection.** For A=00121 put d=α₀−α₂ and f=α₃−α₄. If either is zero or d=±f, closure forces both to vanish. Choose the bisector of the directed headings of sides 0 and 1 as heading zero. These equal sides sum along zero. Sides 2 and 4 are equal, and their intervening two turns sum to less than 180°, so their sum has positive magnitude and heading 180°+d/2. Side 3 has heading 180°+(d−f)/2. These headings follow by adding the turns 180°−αᵢ. In the stated cases their transverse components cannot cancel unless both vanish, since d and f lie strictly between −90° and 90°. This is applied with B=0121022, 0011002 or 1122222.
* **Direction.** In B=0202222 suppose α₉=αₐ=α_b=120° and α₅+α₈=α₇+α₈=240°, allowing also the reflected indexing 5↔8, 6↔7. Put v=α₈, so α₆=v+60° and 90°<v<120°. Orient local side 1 horizontally. Sides 0 and 2 have headings v−120° and v−60°. Their sum has heading v−90°. The five equal sides 1,3,4,5,6 have headings 0°,120°,180°,240°,300°, with resultant along 240°. Opposite resultants would require v−90°=60°, impossible.
* **Length ratio.** For B=0011122 let p,q,r denote labels 0,1,2 and assume α₈=α₉=αₐ=α_b=120°. Orient local side 2 horizontally. Its successors 3 through 6 have headings 60°,120°,180°,240°. The first two sides have mean heading H=α₇−180°−θ/2, with θ=180°−α₆. Project closure perpendicular to 30° to eliminate r and get q/p=2 cos(θ/2) sin(30°−H).
    * For A=00011 require x₆=2/3, x₄=1/3 and 1/2<x₇<2/3. The last bounds follow from a positive x₁ or x₂ equal to 2x₇−1 and a positive x₀ or x₃ equal to 2/3−x₇. Hence θ=30° and −60°<H<−45°. Thus q/p exceeds 2 cos²15°>√3. But the two q sides of A sum to magnitude √3 q while the three p sides sum to at most 3p.
    * For A=00001 require x₀+x₄=2/3, x₆=5/3−2x₇ and x₂=1−2x₇. Then 1/3<x₇<1/2, θ=180°x₇−60°, H=−60° and q/p>2 cos15°. In A the exterior turns at 0 and 4 add to 120°. The two p sides touching the sole q side project along its direction with total at least p cos30°, by the cosine sum formula and strict obtuseness. The two remaining p sides project no lower than −2p, forcing q/p≤2−cos30°.
* **Odd triangle.** In 00011/0001221, if every retained B crown has records −5,−4 in *local* B numbering at sides 4 and 5, the three tiles about local corner 5 are all B with that same corner. Use as a color the native neighbor side number from the record at local B side 3. If there are precisely two values, and every reciprocal choice across sides 4 and 5 changes the value, the triangle is impossible. The test only excludes this restricted crown support and triggers further angular branches.

These geometric tests are why 24-face formal quotients seen during exploratory searches need not raise the bound. A compatible quotient alone does not guarantee a metric.

### Evidence and limits

The [checkpoint](../certificates/obtuse-three.jsonl) gives one row per selected palette. Each quotient is encoded as in the four-length record, by signs in face order and a base64 string of side partner indices in positive traversal. Half the faces are A followed by B. A negative sign reverses the side order and reverses the corner order keeping the initial corner. The producer verifies that the angle equations for the partners follow from the current space with the proved closure consequences. The cross-check recomputes the quotient identifications, equal lengths, connectedness and trivalent links, and recovers the required triples independently. As for the example, these checks give a flat translation quotient for any input metric satisfying those equations.

The search visits 1,638,727 nodes and leaves no pending spaces in this domain. Of 965 palettes, 439 receive a total of 2,183 quotient records. These need not correspond to distinct or realizable metrics. Counts at 4,6,8,12,16 faces are 1,169, 71, 868, 13, 62 respectively. The counters for the palindrome, pentagon mirror, direction, length ratio and triangle checks are 127, 1,964, 5, 15, 40 respectively. The checker verifies the domain, transition convention and output quotient data. The angular recursion is replayed by the producer. No conclusion of aperiodicity, unrestricted impossibility or priority follows.

In the repository's pinned Linux x86-64 Sage and Python environment, with assertions enabled, no seed or timeout, run

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_run.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_three.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_sextic.py
```

The fixed batch uses three workers, keyed by palette so scheduling has no effect on comparisons. The early interrupted pilot and floating-point parameter reconnaissance are discarded. The exact example replay uses only rational and algebraic arithmetic for checks. Only the displayed geometry uses decimal conversion.

## Handoff for the remaining 274 palettes

The [tail probe and continuation](../searches/obtuse_three_tail.py) uses the [ordered 274-row record](../certificates/obtuse-three-tail.json). Each row is the next independent restart unit, sorted by increasing product N(A)N(B), then by word pair. These products sum to 1,865,922,283,920. This number is a raw baseline, not a practical estimate of signed search time. The 965-palette proof and its checkpoint do not depend on the probe.

The two-worker diagnostic stops a palette before node 1,501 or before materializing a crown collection with more than 4,096 rings across both species, whichever comes first. The latter count includes nonmixed rings and comes from cyclic DP on the actual available transitions immediately before reciprocal filtering. The recorded fields give raw mixed ring counts, surviving signed stars and distinct angle equations, stop cause, total nodes, nodes using the rank recursion, calls to the crown routine, maximum prefilter ring count, pending visits and positive quotient count. Positive counts in this diagnostic serve only to measure workload. They are outside the theorem and require a full continuation to retain the quotients.

* 50 palettes ran to completion with no pending space in this diagnostic. These can be recovered cheaply as full records. No extra cases are claimed in the theorem.
* 217 hit the node bound, with median maximum crown count 40. Of these, 42 never asked for a crown. The length of the signed and angular branching tree is the more common obstacle in these prefixes. Across all 274 prefixes, 356,100 nodes include 36,143 visits to the rank recursion. No wall-time extrapolation is justified.
* Seven hit the crown bound first. Their zero-based indices are 191, 197, 212, 261, 262, 264 and 271. The maximum was 261,360 rings for 00000/0010201 at index 264. At these palettes consider a cyclic transition test for the support of a **specific selected star** before materializing its surrounding crowns. Equilateral hosts also admit changes of the native starting index.
* Two incomplete prefixes already have pending spaces. At index 33 (00101/0000222) there were 12 pending visits and at index 198 (00112/0000002) there were five. They may duplicate angle spaces. Inspect their mandatory star equations and test forced closure equalities before enlarging quotient searches.

Diagnostic replay and a single example of a new, uncapped continuation respectively use

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_tail.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_tail.py --resume --begin 33 --end 34
```

Indices are zero-based, end exclusive. Continuation uses one worker, writes a separate `research/certificates/obtuse-three-continuation.jsonl` after each complete palette, and skips existing keys even if pending. Use a fresh `--output` file for a revised search on pending rows. An interruption loses the current palette only. Uncapped continuation has no automatic crown or time bound. No claim follows for a palette unless all pending spaces are resolved and the positive certificates checked.

The [balance and closure continuation](obtuse-three-balance.md) treats 242 further palettes in a [separately reviewed computation](../reviews/obtuse-three-balance-independent.md). The [final theorem](obtuse-three-final.md) covers all 1,239 shared-length patterns.
