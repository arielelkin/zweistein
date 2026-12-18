# Extending the three-length result by vertex frequencies

18 December 2026. **Proof with exact computation. [Independent project review](../reviews/obtuse-three-balance-independent.md) passed.**

Use the hypotheses and notation of the [three-length reduction](obtuse-three.md).
Number the 274 deferred shared-length palettes as in its [tail record](../certificates/obtuse-three-tail.json), starting at zero. The same 4-, 6-, 8-, 12- or 16-face translation-cell conclusion holds for **242 more palettes**, all except the 32 indices listed below. Together the two computations cover 1,207 of the 1,239 shared-length palettes. No new realizable metric is asserted. This does not resolve unrestricted aperiodicity.

## Passing to positive frequencies

Suppose a plane tiling exists. Strict obtuseness gives trivalent edge-to-edge contacts. As in the original proof let m count A tiles meeting a square of side R. The B count is m+O(R) and m grows quadratically. Choose a native frame on each tile. Divide the counts of vertices of each signed star type and tiles of each crown type by m and take a simultaneous convergent subsequence as R tends to infinity. These finitely many counts are bounded after normalization. Counting at either endpoint of a seam and at either incident tile changes any such limit by zero because the discrepancies are supported in a bounded-width strip.

Use T, the set of star types with *positive limiting frequency*, as the support to be covered by the search. If f(s) is this frequency and cᵢ(s) the multiplicity of native index i in the star, then

    Σ f(s)cᵢ(s) = 1  for every i.

Thus every corner occurs. There is also a mixed star in T. Otherwise pure A stars would have total frequency 5/3 by summing A incidences, but total frequency 1 by weighting A incidences by xᵢ=(αᵢ−90°)/90°. Indeed the five A excesses sum to one and each vertex triple also has sum one. Every positive star has positive incident crown types, since there are finitely many choices for them. Every positive crown uses only positive stars and has positive reciprocal choices on all sides. Its seam descriptions satisfy the same frequency balance as in the original proof. These facts suffice throughout the search. No assertion that every star of the original tiling recurs is needed.

For each pair i,j the presence in T of a star with cᵢ greater than cⱼ requires a star with cᵢ less than cⱼ, and conversely. This follows by subtracting the two displayed equalities. Add these 66 support tests to the iterative endpoint filter, deleting either sign if its opposite is missing. In the initial signed-star selection the individual endpoint obligations are unchanged. If a species is equilateral, cyclically reindex every frame of that species to put corner zero on a positive mixed star. The second pass chooses the numbering to put **side** zero on a positive mixed seam, hence corners zero and one see a foreign neighbor across that side. At most one species here is equilateral. The obligations are necessary for the renumbered tiling, and positive certificates may use any implied triple.

## A closure rule for symmetric length words

In the second pass also remove stars with three distinct A indices from initial availability since their three excesses sum to less than one. For each odd length word test every vertex v whose reflection preserves the side labels, pairing side v+k with v−1−k. Suppose the angle equations imply equality at all reflected pairs of vertices except possibly one pair v±j. Closure forces equality at this last pair as well.

Indeed reflect across the internal bisector at v. The two chains from v to v±j are exchanged because the corresponding lengths and intervening turns agree. The remaining chain joining the two endpoints also agrees with its reversed reflection in its edge lengths and internal turns. Such data determine the chain up to a direct rigid motion. Because its ordered endpoints already agree and are distinct by strict convexity, that motion is the identity. Thus the endpoints also have equal angles. The second pass adjoins this equation at the quotient stage, when applicable. It remains free to ignore other valid deductions.

## Five additional exclusions after the second pass

The [residual checker](../searches/obtuse_three_residual.py) reads the independent angle rows on the retained pending paths. Dropping any further closure constraints enlarges these spaces, so excluding the enlarged spaces suffices.

### Index 17, words 00112 and 0001002

All seven paths imply the same formulas. Write b=90°x_b and u=90°x₉, using global hexadecimal corner names as subscripts. In degrees the twelve excesses above 90° in native order are

    A   b−60, 30, u, 30, 90−u−b
    B   120−b, 30, 30, 60−u, u, 30, b.

Consequently 60°<b<b+u<90°. Write p,q,r for lengths 0,1,2. Starting both side-zero headings at zero, add the exterior turns. A gives resultants of magnitudes √3 p, √3 q, r at headings 30°, 180°−u, 210°+b. For B the p headings are 0°,60°,120°,240°,300°, with resultant p at zero, while q,r have headings 150°+u, 30°−b. Taking a cross product with the r direction in each polygon gives respectively

    q/p = sin b / sin(30°+b+u),
    q/p = sin(b−30°) / sin(b+u−60°).

The second expression divided by the first is

    (cos 30° − sin 30° cot b) cot(b+u−60°) > (1/√3)√3 = 1.

Thus no metric exists on these paths.

### Indices 110, 113, 143 and 150

The pending counts are 19, 6, 36 and 1. Row reduction over the integers gives respectively 2, 2, 4 and 1 distinct angle spaces. Each has at most one free coordinate t. Write xᵢ=(pᵢ+qᵢt)/M with integer numerators and positive common denominator. For ζ=exp(πi/(2M)) and z=exp(πit/(2M)), the exterior turn unit is ζ^(M−pᵢ) z^(−qᵢ). Multiply the turns to obtain the side headings. Sum by length class to form a three-column closure matrix with two complex rows and their conjugates. Conjugation negates both exponents. A nonzero real length vector requires all four maximal minors to vanish. Shift each row by a power of z to give polynomial entries. Compute the monic gcd g of the four minors over the cyclotomic field. A nonzero monomial excludes a solution.

For the other gcds the free variable is x_b. Strict positivity of dependent coordinates and 0<t<1 put t inside the following open intervals. The checker verifies their sufficiency as outer bounds.

| Index | M | Degree of g | Interval |
|---|---:|---:|---|
| 110, both spaces | 5 | 20 | (1/5,1/2) |
| 113 | 4 | 41 | (0,1/3) |
| 113 | 8 | 41 | (1/3,1) |
| 143 | 9 | 33 | (0,1/2) |

For interval (l,h) set A=exp(πil/(2M)), B=exp(πih/(2M)), c=exp(πi(l−h)/(4M)). The map z=(A+cyB)/(1+cy) traverses the open arc for 0<y<∞. Indeed z=A(1+conjugate(c)y)/(1+cy), whose argument increases continuously from the first endpoint to the second. For d=deg g compute

    H(y)=(1+cy)^d g((A+cyB)/(1+cy)).

The checker multiplies each nonzero coefficient by the conjugate of the middle nonzero coefficient. All products have strictly positive real part, as tested in the specified algebraic embedding. Hence H has no positive real root. This check uses no root approximations.

## Computation, scope and restart

The [balance pass](../searches/obtuse_three_balance.py) and [chain pass](../searches/obtuse_three_chain.py) inherit the original signed selection, angular recursion, crown filters, torus construction and exact verifier. Each records one JSON line per palette, keyed by tail index. The first runs all 274, stopping before visit 20,001. The second starts over on the 82 without a completed classification, stopping before visit 75,001. Both stop before constructing more than 4,096 rings at one call, by the earlier cyclic count. No randomization or time limit. Three workers per pass. The original seed and tail records are unchanged. The two new checkpoints are [balance](../certificates/obtuse-three-balance.jsonl) and [chain](../certificates/obtuse-three-chain.jsonl).

The first pass visited 2,603,154 nodes and closed 192 palettes. The second visited 2,913,128 nodes and closed 45 directly, plus five via the exclusions above. The [cross-check](../reviews/verify_obtuse_three_balance.py) regenerates the domain independently and verifies every positive record by the side involution and oriented vertex links. On the 242 covered rows it counts 698, 23, 829, 10 and 154 records on 4, 6, 8, 12 and 16 faces. Three formal 24-face records at index 201 all require the triple 123 of three distinct A indices. This is impossible by positivity of the other two excesses, so those branches do not increase the bound. Formal records on incomplete rows have no role in the result. The cross-check verifies the positive objects and bookkeeping, while angular coverage requires the producer. The two 24-face records at incomplete index 268 are outside the claim.

With assertions enabled in the locked environment, replay against the retained records as follows.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_balance.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_chain.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_residual.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_three_balance.py
```

The first two used `--write` for generation, appending only missing indices. Computational decisions are exact. Preliminary floating root checks for the one-variable method are discarded. The following cases remain open after these passes.

* Ring limit at 44, 191, 197, 212, 250, 256, 261, 262, 263, 264, 266, 271, 273. Test cyclic support for individual selected transitions before expanding all rings.
* Visit limit at 175, 217, 227, 240, 247, 252, 253, 259, 260, 265, 267, 268, 269, 270, 272. Of these, 267 and 272 already have pending spaces. Apply closure tests before increasing the visit limit.
* Completed enumeration with pending metrics at 140, 141, 144, 198. Deduplicate their angle spaces with `residuals` and try multivariate closure minors or a two-angle projection as at index 17.

Use new output files for revised passes. A pending path, budget stop or failed quotient search gives no negative tiling conclusion.
