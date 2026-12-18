# Pentagons with a reflected length word and two-length (5,7) search

18 December 2026. **[Adversarially reviewed](../reviews/junction-binary-independent.md)** for the hand proofs and the separate bounded computation.

The strict obtuseness and unrestricted tilings of the [two-length pilot](obtuse-two-short.md) are assumed. In addition to its seven exclusions, [sparse unit contacts](obtuse-binary-six.md) and the proof below classify five further binary length words. These two proofs do not depend on completeness of the new angular search. There are 58 remaining shared-label words after these results.

## The reflection inequality

Let P be a strictly obtuse convex pentagon. Write xᵢ=(pᵢ−90°)/90° for its interior angles pᵢ, with indices cyclic. Suppose its side lengths, starting with the side leaving a designated vertex, read a,b,c,b,a. This applies to every pentagon with at most two lengths because the less common letter occupies at most two positions, symmetric about a vertex. Renumber this vertex temporarily as zero. After possibly reversing the traversal,

    x₄−x₁ ≥ 0,     x₂−x₃ ≥ x₄−x₁.

Both differences are zero together, and otherwise the second inequality is strict. Indeed write θᵢ=π−pᵢ for the turns in radians. Put d=(θ₁−θ₄)/2 and e=(θ₂−θ₃)/2. Direct sides 4 and 0 at headings −θ₀/2 and θ₀/2. Then sides 1 and 3 have headings d ± (π−(θ₂+θ₃)/2), and side 2 has heading π+d+e. Closure gives

    2a cos(θ₀/2) = 2b cos((θ₂+θ₃)/2) exp(id) + c exp(i(d+e)).

Both coefficients on the right are positive and both arguments lie strictly between −π/2 and π/2. Choose the traversal giving d≥0. Taking imaginary parts yields d=e=0 or d>0>d+e, as required. The orientation of each prototype may be chosen independently since tiles of either hand are allowed.

## An additional exclusion with a nonunit run

A pentagon with side lengths L,L,L,M,M, for distinct L and M, cannot tile with **any** strictly obtuse heptagon lacking length L. This includes binary row 51, 00011/1111111.

The same counting and contact argument as in [sparse unit contacts](obtuse-binary-six.md) gives trivalent whole edges and both species. Index the P sides and vertices by 0 to 4, side i leaving vertex i, with the displayed length word. The reflection fixes vertex 4. Set u=x₃−x₀≥0, so x₁−x₂≥u by the inequality. Every vertex containing P corner 1 or 2 is PPP. At such a vertex, the number of corners 0 or 3 is even because these are exactly where the incident lengths change. Three distinct P indices are impossible since their excess sum is less than one. If there are two changes they must therefore be the same index, with remaining corner i in {1,2}. But 2x₀+xᵢ<1 since x₃≥x₀, and 2x₃+x₂<1 since x₁≥x₂+u. Only 133 could remain. At that triple, side 0 of the tile with corner 1 meets side 2 of a tile with corner 3 by length. Its other end has corners 0 and 2, which was just excluded. Thus every triple containing 1 or 2 contains nothing else.

Now at such a triple all three sectors touch their native side 1. Those three incidences cannot all be paired. Along a seam with just one such incidence the other tile uses side 0 or 2. At the far end this gives a corner 1 or 2 together with 0 or 3, a contradiction.

## Exact prefixes, retained for construction

The [script](../searches/obtuse_binary_axis.py) reruns all 63 palettes beyond the pilot. Index the 70 shared-label binary pairs by increasing product of unfiltered mixed crown counts, breaking ties lexicographically in the two canonical words. Canonicalization uses independent dihedral actions and simultaneous renaming. See the [pilot](obtuse-two-short.md) for the signed stars and incidence branching and [balance extension](obtuse-three-balance.md) for positive supports. For nonconstant P the reflection inequalities give a linear bound on each candidate equation. If the P coefficients beginning at the reflection-fixed vertex are a,b,c,d,e, twice their dot product with x is a convex combination of

    2a, b+e, c+d, c+e, 2c.

The weights are x₀, 2x₁, 2x₃, 2(x₄−x₁), x₂−x₃−(x₄−x₁). The first three are positive. On Q the sum of the seven excesses is three and each belongs to (0,1), bounding the dot product between sums of the three smallest and three largest coefficients, strictly unless all coefficients agree. The implemented test allows coincident extrema only with equal Q coefficients and the first three P values equal. For constant P the script uses the nonregular equilateral ordering in [the three-length order search](../searches/obtuse_three_order.py), retaining the regular alternative separately via [the regular classification](regular-multiple.md). The structural proofs here do not rely on that ordering.

In the locked environment, Python and Sage, assertions enabled, four workers, no randomization or time limits. Each palette stops before visit 24,001 or constructing a list of more than 8,192 cyclic crowns in any call. The [checkpoint](../certificates/obtuse-binary-axis.jsonl) appends one line per completed job with `--write`. Without it the script recomputes and compares the records by index. The [cross-check](../reviews/verify_obtuse_binary.py) uses a separate domain enumeration, trace counts, signed-transition comparison and a side-involution and oriented-link check for every quotient.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_binary_axis.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_binary.py

A total of 1,352,863 visits produced 56 visit stops and four crown stops (46,55,56,69). Rows 33,40,51 finished without quotients. The other two classified by hand are rows 36,41. Across all prefixes the 514 formal gluings comprise 253,7,232,3,18,1 on 4,6,8,12,16,24 faces. There are 56 pending paths. No stopped or pending row yields any impossibility conclusion from this run. The formal gluings alone do not establish closed metrics. The six-face record on row 41 guided the exact construction. Preliminary floating fits for other quotients and an accidental broader palette-count listing were discarded. Continue from new output files, first examining the 18 sixteen-face systems for closure and testing individual seams for crown completion before listing large collections.

## Why the 24-face quotient does not give a new minimum

Row 68, 00001/0000000, has a single formal 24-face quotient. The cross-check recovers its required corner triples and row-reduces their angle equations with the polygon sums. With t the last Q angle in degrees, Q angles must be

    360−4t/3, 60+t/2, 180−t/2, 2t/3, 120, 180−t/3, t.

The Q lengths are equal. Set ζ=exp(iπ/3), z=exp(iπt/1080). Starting with heading one, each directed edge unit has the form ζᵃ zᵇ. The exponent pairs are

    (0,0), (2,−3), (2,0), (5,−4), (6,−4), (6,−2), (9,−8).

Closure and its conjugate require the two polynomials Σ ζ^(±a) z^(8±b) to vanish. Their monic gcd over the sixth cyclotomic field is one, verified exactly by the cross-check. This disposes of this gluing only.
