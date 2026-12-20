# Independent review of the regular pentagon and equilateral pentagon

20 December 2026. **Verdict — valid** for the [stated family](../lemmas/regular-needle.md), with the imported monohedral and root-of-unity results described below. I did not develop the argument or its two scripts. No proof repair was needed. I added a [separate exhaustive check](regular-needle-independent.py).

The claim is an equivalence for a regular pentagon R and any genuine convex equilateral pentagon Q at arbitrary relative scale. They tile precisely when Q tiles alone or the lengths agree and Q has the specified unit headings −108, −β, 0, β, 108 after normalization. In every such case **some** admitted tiling has two independent periods. The assumption of tilability permits omissions, either hand, arbitrary orientations and partial contacts. There is no conclusion about every tiling having periods or about arbitrary convex pairs.

## Imports and possible omissions

I checked the scope against the [monohedral source audit](pentagrid-monohedral-filter-review.md), [root classification audit](new-angle-equilateral-rational-review.md) and [uniform occurrence proof](../lemmas/two-type-uniform-density.md). The monohedral implication uses Rao's general classification and the known periodic constructions, beyond the three fixed words of the linked filter. I did not independently certify the external classification. Type 1 covers consecutive supplementary corners. A nonconsecutive pair is two steps apart in one hand and all lengths agree, so Type 2 applies. Repeated values on distinct indices count. There is no exclusion for twice the same index.

For rational angles in degrees, cyclically ordered unit boundary vectors, after rotation, form a vanishing sum of five roots of unity. The imported minimal asymmetric weight bound is six. A minimal sum must therefore be a regular five-orbit. A decomposable sum must split 2+3. In the latter case the antipodal sides bound a chain with one intervening side in the shorter combinatorial direction. Its endpoint angles sum to 180 by the total turn. Genuine convexity rules out coincident directions. This checks the actual irrationality implication without assuming a bound on denominators. R alone and two regular sizes both fail at any genuine corner. Thus in the remaining tilable case both types are unavoidable. The uniform occurrence proof applies to either singleton, including after any realignment of the tiling.

## Geometric attacks

All angles below are in degrees. The triangle on two successive unit sides has base angles (180−aᵢ)/2 strictly smaller than the adjacent polygon angles, by strict convexity. The three remaining vectors have squared resultant
`3−2 cos y−2 cos z+2 cos(y+z)`. Subtracting one gives
`−8 sin(y/2) sin(z/2) cos((y+z)/2)`. Comparison to the other two vectors gives the exact threshold 60, with equality forcing a supplementary pair. Two small adjacent corners violate the triangle bound. Two at 0 and 2 would give the disjoint sums a₂+a₃ and a₄+a₀ below 180, leaving a₁ above 180.

With one small angle, a₂+a₃<180 and a₁+a₄>360−a₀ force a₁,a₄>120 and 60<a₂,a₃<120. As a₁+a₄<360, the magnitude of the sum of the two outer vectors in the three-vector chain is
`2 cos((a₂+a₃)/2)<2 sin(a₀/2)`. The middle unit vector has length at most the sum of that magnitude and the magnitude of the entire chain. This proves 4 sin(a₀/2)>1. In particular 28 is strictly safe since 14π/180<1/4.

I checked the potentially reversed comparison at i=4 directly. With outgoing headings i and i+1 centered at zero in increasing order, the next heading is 270−aᵢ₊₁/2−aᵢ₊₂ and the last is 90+aᵢ₊₁/2+aᵢ. Their mean is 180+d/2 and their difference in traversal order is 360−aᵢ₊₃−aᵢ₊₄. The middle heading is 180+(d−f)/2. Hence
`sin((d−f)/2)=2 cos((aᵢ₊₃+aᵢ₊₄)/2) sin(d/2)`.
When the cosine is negative, d and d−f have opposite signs unless both vanish, as |d−f|<360. When i=4 and a₀ is sharp, the multiplier is in (0,1). Both |d| and |f| are below 60, so sine is strictly increasing on the relevant interval. Then d−f lies strictly between 0 and d for d≠0, with the reversed interval for negative d. This validates swapping d,f only there. Choosing the minimum at 0 and a₁≤a₄, the sign equations at i=0,3,4 give a₃≤a₄, a₁≥a₂, a₂≥a₃ respectively. These steps allow ties.

I rederived the three extra exclusions in either hand.

* At E=144 and B+C=252 the outer pair has magnitude 2 cos 54. Its angle with the middle heading is strictly below 54. Thus the squared excess over the two remaining sides is greater than 1+8 cos²54−(2−2 cos 144)=(7−3√5)/2.
* At B=144, A+D=144 and C+E=252 the first, second and fifth headings give squared length 3+2 cos 36−2 cos A−2 cos(36−A). The other two give 2+2 cos(36+A). Equality reduces to (1+2 cos 36)(1−2 cos A)=0, forcing the excluded 60.
* At D=84 and A+B=204 the required zero is
  `1−2 cos 36+4 sin 12 cos(A−102)`, by the cosine sum formula. The positive threshold 2 cos 36−1 lies between 0.60 and 0.64. For A=48 the second term to compare is below 4·0.22·0.60 by sin 12<π/15 and cos 54<0.60. For A=78 it exceeds 4·0.20·0.80 since strict concavity gives sin 12>0.20 from the chord to 30 and cos 24>cos 36>0.80. This independently checks both cyclotomic exclusions.

For the retained angle equations the two unknown headings straddle zero in (−108,108). The sum of their vectors is strictly negative real by the other three headings. Zero imaginary part implies they are negatives of each other or the vectors cancel. Cancellation is impossible. The resulting cosine lies strictly between cos 108 and zero, fixing Q uniquely up to similarity.

## Contact and density attacks

A line of tile boundaries containing a T has unit subdivisions on both banks in the equal case. Local finiteness ensures an endpoint of a maximal such interval must end both subdivisions. A side continuing through that point would itself continue the boundary. Unit grids counted from such an endpoint cannot be offset anywhere in the interval. Thus a T forces a complete line, with no shared bank endpoint anywhere. Any crossing with another complete boundary line would need a shared endpoint there, since a through side occupies a half-disk and blocks the crossing. The family of these parallel lines is locally finite by the bounded number of sides meeting a compact set. Its complementary strips and possible half-planes have a linear order, so aligning one seam at a time fixes all phases with no cycle. Every tile stays in its own closed strip and coverage survives. This changes the witness. It entails no assumption about the initial tiling having whole sides.

At unequal scale I tested multiple charges to a single T and contacts starting in the middle of a bank. Only rays between two genuine corners are charged. Their incident sides have a common start and stay adjacent until the shorter ends, since interiors fill both sides of their shared segment locally. For each of the two straight directions at the receiving T there is at most one possible start, at the shorter length back on that ray. A full multiset containing R gives at least two transitions around its circle. A half multiset containing R gives at least one transition along its path, regardless of the flat sector's species. This yields exactly the necessary inequality used. Pure Q half-fans are included, even on an R host.

Fixed-width boundary layers contain O(L) tiles for a square of side L by area packing. The two unavoidable types have counts of order L². A common convergent subsequence of all normalized counts exists since the alphabet of signatures is finite. At each positive full signature in the realigned equal case, refine occurrences by the two neighboring labels, their signs and the two remote signatures. A positive refinement exists. Each remote vertex receives boundedly many incidences, so its signature has positive frequency on the same subsequence. The two neighbors are distinct occurrences even if labeled alike. Equal labels at opposite endpoints of a shared edge in the same remote signature need two occurrences there. The code checks multiplicities in both places and allows independent signs. Its relaxed pair tests need only be necessary. Irrationality supplies the nonzero rational-linear functional on the finite span by extending 1 and one irrational coordinate to a basis. It annihilates all positive signature equations and the polygon sum.

## Independent finite verification

Run from the root with assertions enabled in the locked environment.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-needle.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-needle-drawing.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/regular-needle-independent.py

The original four Z3 calls returned UNSAT and the drawing check passed. My separate script uses exact rational polyhedra with strict facets via pplpy 0.8.10. It imports neither producer nor Z3. All cases completed without randomization, timeouts or search caps.

I generated six-component counts recursively, reducing a budget of target minus one by the integer lower bounds for each occurrence. A signature composed only of 108s cannot attain either target. Every other attainable signature has a strict lower sum. Minimum cardinalities are three and two. The counts agree including multiplicity and half-fans. For each of the 16 patterns of equality between successive sorted angles, the verifier intersects the corresponding linear constraints. It branches on signature hyperplanes. At each node it tests the rows already identically satisfied and considers adding each still optional row in increasing order. For any actual positive support, follow the branch choosing the first remaining optional positive row. Earlier optional rows omitted on that branch have zero weight, even if they become implied later. The forced rows may also have zero weight. Each optional cut decreases dimension. An isolated rational-polyhedral point has rational coordinates and is impossible by irrationality. This replaces the nonzero functional test. If an excluded conjunction holds identically on the node the entire node is discarded.

When all labels occur, the equal-length test repeatedly deletes signatures lacking endpoint witnesses among the remaining rows. Induction preserves every member of an actual positive support. Exact feasibility then uses nonnegative frequencies, Q totals one, R total strictly positive and the unequal-scale charge bound where applicable. All tested frequency systems were empty. The region counts are visits to nonempty positive-dimensional nodes before discarding exclusions, with possible repetitions.

| Q | lengths | full | half | regions | all labels | frequency systems |
|---|---|---:|---:|---:|---:|---:|
| nonsharp | unequal | 372 | 20 | 5022 | 320 | 320 |
| nonsharp | equal | 372 | 0 | 4192 | 302 | 41 |
| sharp | unequal | 343 | 30 | 28805 | 1117 | 1117 |
| sharp | equal | 343 | 0 | 23569 | 1032 | 86 |

## Drawing and final scope

With t=cos 72, r=cos 36=t+1/2, u=sin 72, v=sin 36 and z=sin β, direct substitution gives q₁=−t−iu, q₂=−1/2−i(u+z), p₁=0, p₂=−r+iv. The periods are 2r and i(2u+z+v). I checked the Sage script tests strict support, unit length, every reversed edge pairing with its lattice displacement and the signed area of all four faces. A translated edge cancels against its mate even across the period boundary. Generic transverse crossing therefore preserves multiplicity, including coincident edge segments. Area gives multiplicity one off the boundaries, ruling out interior overlap. Local finiteness makes the union closed. Rounded JSON coordinates, including tiny residues in zero entries, are display data only. The script compares the supplied [atlas data](../certificates/regular-needle.json) to its serialization.

**Defects and uncertainty.** No outstanding defect or repair. The external monohedral and root-of-unity theorems remain imports. The two exact computations use different arithmetic engines and neither requires a numerical tolerance. This review establishes no priority claim, no classification of all tilings by the exceptional pair and no resolution of unrestricted aperiodicity.
