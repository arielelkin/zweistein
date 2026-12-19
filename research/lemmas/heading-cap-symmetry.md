# A cap symmetry test with all three midpoints fixed

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species array](heading-two-species.md), [variable-cap arc equation](heading-variable-cap.md), [shared cap](heading-identical-cap.md) and [aligned transport](heading-aligned-transport.md). No computation or particular plane tiling.

Suppose d_i=d_j differs from d_k, and the same-hand i,j directions and **all three selected midpoints** coincide between the two native models after alignment. Write E for the difference between the two closed i,j cap indicators, taken away from k. Equalities of these functions are up to sets of area zero. Assume

1. E has no center of half-turn symmetry.
2. E does not change sign under reflection in the sense of an identity E∘R=−E for any line R parallel to the i,j midpoint chord. Here R denotes the reflection.

Then a periodic alternative exists. If the caps coincide the shared-cap theorem already suffices. For a simple sufficient test, both conditions hold when the caps have different areas and the exterior turn along the native cap arc from one selected side to the other is strictly below π.

## Arc identities

Retain the centered signs, interval indexing and arc-chain notation of the variable-cap theorem. Each constant seam still gives w=±z modulo addition of constants, since the nonidentical caps have nonzero chain difference. Varying seams have y=x for equal hands and y=−x for opposite hands by real turns.

For opposite hands the geometry and reflection argument of the variable-cap theorem hold unchanged. The two bank chord grids are aligned because the k midpoints now coincide, and the horizontal chord displacement is fixed by the reflection exchanging k tangents as before. In the equation F+Pz+Qw+Bx+Dx'=0 the coefficients P,Q are half the differences of oriented cap boundaries in corresponding positions. The common chord cancels. Reflection exchanges the cap placements. If P+Q were zero the corresponding cap indicator differences would be negatives after reflection. Indeed a compactly supported polygonal step function with zero oriented boundary chain vanishes almost everywhere, since it is constant across every open segment of the finite boundary subdivision and vanishes on the exterior. Thus condition 2 forces P+Q≠0. The arc equation and its reflection give z+w constant, hence w=−z modulo constants.

For equal hands the indexed frames at each matched k base differ by a half turn, since y=x. The two opposed k midpoints at consecutive matches are fixed independently of species. Half-turn about the halfway point between them exchanges the two bank placements in reversed order, preserving physical counterclockwise orientations. Indeed the bases at the two ends of each bank differ by translation by the displacement between those matches, and the intervening tile is determined in frame and chord position by the common i,j data. The six arcs therefore again give

    F + Pz + Qw + Bx + Dx' = 0

with the same coefficients after simultaneously swapping z,w and x,x'. Subtracting gives

    (P−Q)(z−w) + (B−D)(x−x') = 0.

Condition 1 implies P−Q≠0 by the same boundary argument. Since the seam is varying, a changing step then determines a scalar c in {−1,0,1} giving w=z+c(x−x'). When traversing so that the upper order is i,j all such comparisons use congruent placements by the common frame, chord and k midpoint data. Hence c is common to all these seams. Reversing the traversal exchanges the endpoint coefficients and negates c.

This is precisely the second linear reduction in aligned transport. In left-to-right indexing equal-hand varying seams give S_{ε c}, opposite-hand varying seams give −T modulo constants, and constant seams permit either common sign. If no equal-hand varying seam occurs take c=0. The reduction and binary orbit proof there, including its limit argument, therefore supply the periodic alternative.

## Sufficient test

Different areas exclude sign reversal under any reflection by integration. A half-turn symmetry would preserve the signed oriented boundary chain of E, hence also the signed distribution of directed tangent lengths on the native cap arc when measured as **net** oriented lengths along each unoriented line direction. The net lengths would have to vanish, since a half turn reverses each direction. When the exterior turn along the arc is less than π, every direction modulo π occurs at most once, so all edge lengths agree between the two arcs by directed angle. Their common starting point gives identical arcs. For turn exactly π the two terminal directions can differ in length between species, but only by the same amount at both ends, because they are opposite. Then all internal edges agree in length and direction, hence one internal chain translates to the other along the initial direction. In coordinates where the initial direction points right and the arc is counterclockwise, the internal chain runs strictly upward between the two horizontal terminal lines. Thus if the translation is nonzero the region between the two chains has horizontal slices of constant positive width, equal to the magnitude of the translation. A half-turn symmetry of this region is possible. Accordingly for turn exactly π require **in addition** that at least one of the two terminal half-side lengths agree, or use the explicit symmetry test above.
