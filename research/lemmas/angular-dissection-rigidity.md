# Angular rigidity of exact polygon substitutions

18 December 2026. **Internal proof awaiting independent review.** No external results or computations required. Inspired by the mean gradient in [the spin budget](angular-spin-budget.md).

## Finite criterion

For each of finitely many convex polygons P fix a dissection of a positive homothet λ_P P, λ_P > 1, by copies of members of the family. Reflections, repeated labels and arbitrary partial contacts are allowed. Every polygon must have at least three **unoriented** edge directions. Assume the graph with arrows from parent to occurring child is strongly connected. This suffices without primitivity, plane tilability or a common scale.

On each counterclockwise native side of length ℓ and unit direction u choose a real number b, subject to closure

    Σ ℓ b Ju = 0

on each polygon, with J the positive quarter turn. Assign each child occurrence T in each canonical dissection a real number h_T. On a side of T with native coefficient b and placement hand ε set B = h_T + ε b. Require equal B across all positive-length interior contacts. On each exposed side require B equal to the corresponding parent b.

**Conclusion.** Every b is constant on its own polygon. The constants for distinct polygons may differ.

Equivalently one can impose that interior angle changes (incoming b minus outgoing b) sum to zero at full stars and straight fans including boundary fans, and at each parent corner sum to the parent change. In fact add the exterior face as one more vertex of the dual graph with side coefficients those of the parent and height zero. Along a dual edge height differences are prescribed by coefficient differences. Around each vertex of the primal subdivision they telescope precisely under the stated conditions, since reflection negates b and reverses the order. The exterior sector uses the opposite order to the parent. Facial circuits generate cycles on the sphere by summing inside a simple circuit, including digons. This gives the required heights.

## Proof

Integrate the native increments ℓ b Ju on each polygon boundary, linearly on edges, and extend continuously by coning from an interior point with any chosen value. Write M_P for the mean gradient of this piecewise affine map. On a child with orthogonal frame O use the conjugated map plus h_T Jx. The tangential derivative along any unit tangent v is B Jv. These maps match after translations, since all planarized edge increments agree and each simple boundary circuit encloses whole children whose increments cancel internally. The exposed map matches the inflated parent map up to translation. Mean gradient depends only on boundary values by integration on triangles. Consequently

    M_P = Σ_T p_T (O_T M_type(T) O_Tᵀ + h_T J),

where p_T are positive area fractions summing to one.

Subtract the skew coefficient of M_P from every b on P and subtract that multiple of Jx from its map. Adjust h_T by adding ε times the child skew coefficient and subtracting the parent skew coefficient. This preserves all equations and leaves every M symmetric. Taking symmetric parts, a parent of maximal Frobenius norm is a convex average of matrices of at most this norm. Strict convexity of squared norm forces every summand of that symmetric average to equal M_P. Strong connectivity propagates maximality to every polygon.

For the full matrices the remaining h_T are controlled by an additional boundary identity. Let D_P be the mean determinant of the native map. Integration on triangles gives signed area of the boundary image divided by polygon area, since internal edges cancel. Conjugation preserves determinant and adding hJ contributes h² on average since the mean skew vanishes. Thus

    D_P = Σ_T p_T (D_type(T) + h_T²).

At a minimum of D every child attains the same minimum and every h_T vanishes. Again propagate by strong connectivity.

Iterate each dissection inside the children, normalizing the outer polygon to fixed size. After every iteration there is a continuous piecewise affine map on the parent with unchanged boundary, by replacing the maps inside the previous leaves with the corresponding rescaled dissections, conjugating by their frames. Gradients are uniformly bounded by the largest native gradient norm because all h vanish. Each leaf has mean gradient M_P in parent coordinates by the matrix equalities, and the maximum diameter tends to zero since min λ_P > 1. Hence gradients converge distributionally in the interior to M_P, by replacing any smooth test function on each leaf by its value at a point of that leaf and using uniform continuity. Convexity and the uniform gradient bound give uniformly Lipschitz maps with fixed boundary. A uniformly convergent subsequence has affine limit with derivative M_P (a continuous function with zero distributional gradient is constant, by smoothing on interior balls). Thus M_P u = b Ju on every side. The symmetric matrix M_P has quadratic form vanishing along at least three distinct lines and must be zero. All normalized b therefore vanish.

## Consequences and limits

Normalize one native direction of each polygon to 1 in complex coordinates. Let r be the rational dimension of the span of π and all native angles in radians, less one. The space of additive real homomorphisms H on the group generated by native unit directions and −1 has dimension r, by lifting directions to angles modulo rational multiples of π. Set b = H(u). Every child rotation coefficient belongs to this group since exposed children share a direction up to sign with a parent and interior contacts propagate membership. Taking h as H of that coefficient satisfies all contact and boundary equations. Therefore the map

    H ↦ (Σ ℓ H(u) Ju)_P

is injective. In particular **r ≤ twice the number of polygons**, so for two polygons the angle span including π has dimension at most five, at any length rank. The finite criterion can also be used without knowing all multiplicative relations, by checking the real system directly or exhibiting one nonconstant solution. More generally if the homogeneous star and parent-corner equations on angle changes with zero sum per polygon have nullity greater than twice the polygon count, the two closure rows per polygon leave a nonzero solution and the dissection is impossible.

For a reducible family the argument applies separately to closed strongly connected components. Parallelograms admit shears and are excluded by hypothesis. This result gives no restriction on stepped or nonpolygonal parents unless the displayed finite hypotheses can be established. It neither constructs nor rules out general plane tilings.
