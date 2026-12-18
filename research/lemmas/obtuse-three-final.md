# The complete three-length case for strictly obtuse pentagons and heptagons

18 December 2026. **Adversarially reviewed.** The [terminal audit](../reviews/obtuse_three_final_audit.md) confirms the theorem and sharpness. The [clean replay supplement](../reviews/obtuse-three-replay-supplement.md) confirms the remaining continuation replays.

**Theorem.** Let A and B be convex polygons with five and seven genuine sides respectively. All interior angles are strictly between 90° and 180°. Exactly three distinct numerical lengths occur among their sides together. If the two unmarked shapes tile the plane, they have a lattice tiling with 4, 6, 8, 12 or 16 tile orbits, half of each species. The upper bound of 16 is sharp.

The premise allows reflections, arbitrary contacts, and omission of a species. The result is confined to this shape class. It makes no claim of novelty or resolution for arbitrary convex pairs.

## Dependencies and domain

The [initial theorem and example](obtuse-three.md) give the sharp example, the counting and contact arguments, and the first 965 palettes. Strict obtuseness forces trivalent whole-edge contacts. Both species have positive and asymptotically equal counts in growing squares. Some seam is mixed, so the two words must share a length. Up to renaming and independent dihedral relabelings there are 1,239 pairs of length words sharing a length and having exactly three lengths in total. The [frequency argument](obtuse-three-balance.md) treats another 242 palettes, and the [later continuation](obtuse-three-completion.md), with the corrected treatment of index 217, treats another 29. This leaves precisely three rows of the [zero-based tail](../certificates/obtuse-three-tail.json).

| Index | A | B | Signed starting choices |
|---|---|---|---:|
| 270 | 00102 | 0000000 | 4 |
| 271 | 00000 | 0001002 | 24 |
| 272 | 00001 | 0000002 | 17 |

Use global labels 01234 for A and 56789ab for B. Side i starts at vertex i. Write Eᵢ for the interior angle minus 90°, in degrees, and xᵢ=Eᵢ/90. The two polygon sums of x are 1 and 3, and every vertex triple sums to 1. In a simultaneous subsequential frequency limit per A, each native corner has count one. Choose a native frame on each tile before taking this limit. Only positive-frequency stars must survive. Either hand of either shape remains legal throughout.

## Index 270

The two private sides of A, with labels 1 and 2, each occur once. At an endpoint of a private seam both incident A tiles contribute one corner between a private side and a common side. The third tile contributes a corner between two common sides. Thus the four private-adjacent A corners per A account for two such vertices in the normalized count. At most one unit can have A in the third position since only A corner 1 lies between two common sides. At least one unit has B there.

Choose a positive star of this last kind. Reversing the A numbering about vertex 1 interchanges the private sides and preserves the word up to exchanging length names 1 and 2. Thus the private seam can be taken to meet side 2. Rotate the B numbering so its participating corner is 5. The required triple is now 225, 235 or 335. Changing both numberings consistently on all tiles preserves positive frequencies. This replaces all previous mixed-seam numbering conditions. There are four allowed signed choices, including two for 235.

## Index 271

Use the [regular pentagon theorem](regular-multiple.md) for a regular A. Otherwise use the [equilateral order](obtuse-three-completion.md) with its gap inequalities, simplex test, and rational-angle exit. The rational exit uses that a strictly obtuse equilateral pentagon whose angles are rational multiples of π is regular, as in the [short direction sum proof](rational-equilateral-heptagons.md). The common length occurs five times on B with three intervening corners between successive common sides, so k+h=8. Neither of the extra small-k+h requirements applies. Start at the compulsory B corner 5. Across the unique final private side its mate supplies corner 5 or b. The third corner is one of 0 through 4, 6, 7 or a, giving eight choices, each with one equal-end signed star and two opposite-end signed stars.

## Index 272 and the four equal sides of A

Orient the unique private side of A east and write

    U=E₀,  V=E₄,  X=E₀+E₁,  Y=E₄+E₃.

The four equal sides have headings 90°−U, 180°−X, 180°+Y and 270°+V. Hence

    cos U − cos V + sin X − sin Y = 0,
    cos((X+Y)/2) sin((X−Y)/2) = sin((U+V)/2) sin((U−V)/2).

Choose the native traversal with U≥V, allowed by reversal about the private side. Since 0<U+V<X+Y<90°, the cosine multiplier strictly exceeds the positive sine multiplier. If U=V then X=Y. Otherwise 0<X−Y<U−V by strict monotonicity on the relevant interval. Thus for d=E₀−E₄ and f=E₃−E₁ we have either d=f=0 or 0<f<d.

In particular the normalized A angles have the form

    (s+u+v, t, r, t+u, s),   2s+2t+r+2u+v=1,

with s,t,r positive and u,v nonnegative. For any angle row with coefficients a,b,c,d,e on A, twice its A contribution is a weighted mean of

    a+e, b+d, 2c, a+d, 2a.

The first three weights are positive. As before, the B contribution lies strictly between the sums of the three smallest and three largest B coefficients unless they all agree. For a row equality the two ranges must overlap, with equality at a common endpoint possible only when B contributes a constant and all first three A values equal that endpoint after scaling. This is a necessary filter. It may retain points on boundary faces which no metric realizes.

Start at the compulsory A corner 0. Across the private side the adjacent A corner is 0 or 4. The third corner is one of 1,2,3,6,7,8,9,a. The opposite-end case with three different A indices is impossible by positivity of the other A excesses. The equal-end case 003 also fails. The A at corner 3 touches an A at corner 0 along its side 3. That neighbor uses side 0 there. At the far end of this seam the two corners are 4 and 1, requiring a third corner 0 or 4 by the private label. Triple 014 is impossible by positivity. Triple 144 implies x₄=x₀+x₂+x₃, contradicting x₀≥x₄. This leaves 17 signed choices, five opposite-end triples in two signs and seven equal-end triples. The initial endpoint and angle filters remove the same forbidden choices automatically.

### Unmatched paths and large formal codes

The previous [three extra codes for 272](../certificates/obtuse-three-additional.json) are loaded before the search. Each is a sixteen-face gluing verified separately. They are used only when all their triple equations are implied. This covers some angle systems immediately without requiring their stars in the chosen support.

After the search, 287 paths remained without a recorded gluing. The [row and link checker](../reviews/verify_obtuse_three_final.py) reduces their polygon and triple sums by rational elimination, obtaining four row spaces. It also applies the [symmetric-chain closure rule](obtuse-three-balance.md). Every resulting space implies the following excesses in degrees, up to reversing B about the private side.

    A   t/2, 90−2t, 3t−90, 90−2t, t/2
    B   90−3t/2, 3t−90, t/2, 90−t, 90−t, 90−t, t

The second and third A entries force 30°<t<45°. Orient the last B side east. Its six equal sides then have headings

    3t/2, 180°−3t/2, 270°−2t, 270°−t, 270°, 270°+t.

The transverse sum in units of their common length is

    2 sin(3t/2) − cos(2t) − 2 cos t − 1 < 2 − √2 − 1 < 0.

None can close. The six records for 24 faces also have impossible angle data. The same checker derives from their links, up to reversing A,

    A   30+u, 30, 30−2u, 3u−30, 30−2u.

Here 10°<u<15° gives d=3u>0 and f=3u−60<0, impossible by the heading calculation above. Reversal changes both signs, leaving their disagreement intact.

## Exhaustion and replay

The [producer](../searches/obtuse_three_final.py) uses the [signed-star search](obtuse-three.md) with the [frequency and symmetric-chain tests](obtuse-three-balance.md), and the [two previous simplex tests](obtuse-three-completion.md) except for the refinement at 272. Each part starts with one signed star and its triple equation, includes all remaining corner and endpoint obligations, and removes earlier signed choices at this compulsory position. Any feasible positive support is included by the first of its starting choices. The two subsequent stages select individual stars and then branch by independent residual angle equations. Only a proved contradiction or a gluing whose equations are implied can finish a branch without further search or recording a pending path. The endpoint and crown tests are necessary for the particular support under examination. Failure on the currently implied support alone leaves the additional-equation branches to be searched.

Positive codes encode the hands and the mate involution in boundary order. The checker enumerates both neighbors at each corner to reconstruct all starting choices. It tests equal side lengths, involution, connectedness and trivalent vertex links of every distinct code, and checks all exceptional row spaces as above. Angular coverage within each part requires replay of the producer. By the flat oriented surface argument of the initial theorem, a verified gluing gives a lattice tiling whenever the actual metric satisfies its angle equations. These conditional gluings do not assert any additional realized plane example.

| Index | Visits | Angular visits | Crown calls | Largest ring count | Distinct codes by size 4 / 6 / 8 / 12 / 16 / 24 |
|---|---:|---:|---:|---:|---|
| 270 | 118,907 | 18,175 | 5,071 | 2,390 | 10 / 0 / 28 / 10 / 6 / 0 |
| 271 | 1,343,669 | 139,874 | 45,066 | 580 | 15 / 0 / 67 / 0 / 9 / 0 |
| 272 | 1,675,057 | 294,366 | 97,590 | 5,920 | 23 / 0 / 92 / 2 / 79 / 4 |

The [checkpoint](../certificates/obtuse-three-final.jsonl) is keyed by index and part. It includes the three seed codes on each part of 272 and repeated discoveries across parts. Distinct means literal code equality within one palette. All 45 parts finished. The generation used six workers and the following caps per part, neither reached. Stop before visit 6,000,001 or before generating more than 65,536 rings at one call. No randomization, time limit or numerical tolerance. In the repository's locked Linux Python and Sage environment with assertions enabled, replay with

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_three_final.py --workers 6
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_three_final.py
```

Generation adds `--write` to the producer command and appends only missing parts. A changed method needs a different target. Earlier batches and their exact replay commands are in [initial classification](obtuse-three.md), [balance](obtuse-three-balance.md) and [continuation including the replacement for 217](obtuse-three-completion.md). The [hostile review of the continuation](../reviews/obtuse-three-completion-hostile.md) records the superseded argument.
