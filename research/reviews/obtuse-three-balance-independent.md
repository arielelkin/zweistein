# Independent audit of the two balance passes

18 December 2026. **Verdict valid** for the [additional 242 palettes](../lemmas/obtuse-three-balance.md) and their stated list of cell sizes. I tested both hands, unequal index multiplicities, symmetric tiles, zero-frequency exceptional configurations, branch deletion, weakened angular systems, nonreal cyclotomic coefficients, and the 24-face records. I found no defect requiring a repair. This audit excludes later extensions from its verdict.

## Support and deletion

In a square census of one tiling, normalize by the pentagon count. The trivalent counting equations give a limiting heptagon count of one. Passing to one subsequence for all finite types is sufficient. The corner frequencies are therefore all one, and strictly positive signed stars have opposite incidence differences represented whenever an index pair has unequal multiplicities. A putative limit containing only pure stars fails already on the pentagon contribution. The sum of its corner counts would give 5/3 stars while the sum weighted by angle excess gives exactly one star. Each of the finitely many corner, side and reciprocal-crown projections preserves positivity in at least one incident type, by bounded multiplicity and vanishing boundary errors. Thus using support in place of actual occurrence is legitimate here, even when the tiling has exceptional patches of zero density.

For a symmetric word the chosen native frame is still attached consistently to each tile across all its corners. At most one species is equilateral. Rotating all its native indices by a fixed offset reindexes the finitely many types without changing which reindexed frequencies are positive. Choose a positive mixed seam as the reference for side zero. Both endpoint masks in the chain pass are then met and imply the earlier corner-zero mask. No claim is made that an arbitrary choice of index would meet these masks.

I followed the support invariant in the code. Selected stars initially have their opposite-end obligations only, so the added pair constraints can be delayed. When applied to available masks, they delete no element of a feasible positive support. The implied branch tests support again. Failure of its restricted support triggers the extra equation branches. Eliminating a branch by a verified quotient is valid irrespective of availability in that branch. The quotient only needs the equations implied there. The chain argument is sound for every distance from the axis vertex, including a one-edge complementary chain. Reversing a reflected chain preserves signed intervening turns. Its two matched endpoints are distinct by strict convexity, so the direct rigid motion fixing them is the identity. The forced additional equation applies to every actual metric on the branch. Omitting such equations when rereading a pending path only enlarges its affine space.

## Direct metric checks

For index 17 the respective heading lists in degrees are

    0, 60, 150−u, 210−u, 210+b
    0, 60, 120, 150+u, 240, 300, 30−b.

Projecting off the last direction gives the two displayed ratios in the lemma. The denominator sines are positive. Their ratio uses cotangent at b+u−60 strictly between 0 and 30 degrees and cotangent at b strictly below cotangent at 60 degrees, giving the strict contradiction.

I checked the one-variable routine against the convention that side zero begins at corner zero. The turn accumulated on entering side j uses corner j. The pivot coefficients are positive primitive integers. Multiplying by the common denominator gives integer exponents for both the constant and free parts. Opposite signs on both exponents implement conjugation on the unit arc. Each row shift is a nonzero factor, and every length vector of a closed pair must annihilate all four rows. A nonzero monomial gcd cannot vanish there. In the remaining spaces the code checks the stated bounds on the last coordinate from positive pivot variables. The connecting arc has length less than a half-turn, c has argument between −π/2 and zero, and 1+cy never vanishes for y positive. Its argument changes strictly from zero to the argument of c. The parameterization therefore traverses the desired arc, and the coefficient half-plane check after clearing denominators excludes a positive y. The five successful arc tests all used exact algebraic real signs in the indicated embedding.

The [independent link check](obtuse_three_last_metrics.py) confirms that every 24-face record of the first batch is at 201 and requires 123. Sum one at this triple contradicts the strict positivity of the other two pentagon excesses. The two records in the next batch are at 268, outside the 242. Nevertheless both are metrically impossible. Row reduction on the actual links forces heptagon excesses 40,50,50,30,50,20,30 degrees. Word 0000022 then gives headings 0,40,80,140,180,250,310. The last two have sum along 280° and the first five have transverse component relative to 100° equal to

    −sin(60°) − sin(20°) + sin(40°) < 0

per unit length of label zero. This also excludes these codes on later branches with the same implied triples. It does not by itself close the word.

## Reproduction

I ran all four commands in the [original proof](../lemmas/obtuse-three-balance.md), including exact comparison of producer output to each stored row. All completed in the locked environment. The two passes gave 2,603,154 and 2,913,128 visits. The separate domain and link verifier recovered 192 and 50 complete rows respectively, with 1,714 formal records after deleting the impossible 24-face cases. I additionally ran

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/obtuse_three_last_metrics.py

The extra script checks links and rereads native vertex sums without importing the sweep classes. Angular coverage depends on the audited producer and its exact replay. I did not implement an independent enumeration of the entire descent. No metric is asserted for the remaining formal records.
