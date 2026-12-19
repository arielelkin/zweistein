# Removing arithmetic exceptions in the midpoint projection test

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species array](heading-two-species.md), [midpoint calculation](heading-species-midpoints.md), [row shifts](heading-species-row-shifts.md), [middle base](heading-middle-base.md), and [middle side](heading-middle-side.md). No computation or particular plane tiling.

Suppose all three directed selected native headings coincide between A and B after rotation. For the remaining slot k of the formal development, project the three midpoint changes between species on the common directed native k tangent. If these three projections are pairwise distinct, the pair admits a periodic alternative. When all hands in the array agree, one may project on **any** common axis. In particular with one hand it suffices that the three midpoint changes be distinct as vectors. A translation of a model adds a common scalar to the projections and has no effect on the test.

## Checkerboard species

Take the left-to-right upper and lower triples of the row theorem. Temporarily call the upper first step i. Write u,v for the projections on slots i,j minus the projection on k. The midpoint identity is

    u(x+z)−v(x'+z) = u(y'+w)−v(y+w)   for equal hands,
    u(x+z)−v(x'+z) = u(y+w)−v(y'+w)   for opposite hands.

The vector version holds for equal hands by the same calculation, since all successive native frames differ by −Id. This permits any common projection in that case.

Color the triangle array in two colors so partners across each edge have opposite colors. Concretely alternate within a row and take opposite colors on the two banks of each seam. All k bases on a given bank have the same color. Complement the species bits on one color. Up to global complement the new upper and lower triples at the comparison are thus

    x,1−z,x'     and     1−y,w,1−y'.

The projected identities become precisely the real row turn equation with effective differences d_i−d_k=u and d_j−d_k=v on the **new bits**. Indeed the upper differences are x+z−1 and 1−x'−z. On the lower bank subtract the weighted differences for equal hands, add for opposite, taking account of the step order. The constants cancel. Changing the color chosen for complement negates the entire difference equation.

## Applying the arithmetic arguments

Only the real equation and the binary nature of the data are required for sequence propagation. For clarity, if the three projections are distinct and the two weighted coefficients in the real turn identity do not both vanish, the three coefficients sum to zero and belong to [−2,2] in integers. With no repeated projection they must all be nonzero, hence are a permutation of ±(1,1,−2) up to common sign. Thus outside an arithmetic progression the sequence transport of the row lemma holds, and with k in the middle the middle-base argument applies unchanged.

For i or j in the middle use the middle-side proof with two details made explicit. First, if the persistent i-change sequence (naming i the middle) vanishes in a horizontal recentering limit, the real equation directly transports the signed j differences since v is nonzero. The i differences vanish too, giving the row result. This replaces any appeal to the physical fixed-slot exception for the new bits. Second, in an all-same-hand limit the same three projected numbers still give the real equation after choosing a different remaining slot. Indeed the vector equality holds on any seam in that array, so project on the **original** fixed native axis. The coloring continues to alternate across every edge, and one can apply the middle-base argument for that new base.

In all cases a repeated row of new bits with hand and phase gives a repeated physical row after recording the color of one reference triangle as well. In the finite-word arguments this adds only one bit. In the short-run cancellation of the middle-side proof, the aligned i pairs have identical color phase on the two repeated rows. To see the phase change across a seam, compare the colors at the left endpoints of corresponding i steps. They coincide for equal hands (reversal of the step order below compensates for the color change across k), and differ for opposite hands. There are exactly two hand switches in the cancellation. Thus the original physical lists agree, as required by the periodic cut. All translated limits may keep the two colors as compact marks throughout.

This result leaves coincidences in the axis projections when hands can change. It imposes no species rules.
