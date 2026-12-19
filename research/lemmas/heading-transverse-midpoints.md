# A transverse cut for a repeated projection at the remaining slot

18 December 2026. Internal analytic proof awaiting independent review. Depends on the [two-active-species array](heading-two-species.md), [midpoint identity](heading-species-midpoints.md), [fixed-slot test](heading-one-fixed-slot.md) and [transverse cut](heading-transverse-columns.md). No computation or particular plane tiling.

Assume all directed selected headings coincide between species after rotation, i,j are same-hand slots, and k is the remaining slot. Take each native k midpoint as zero. Let u,v be the differences between species in native i,j midpoints and e the common directed k tangent. Assume

    u ≠ 0,     e·u = 0,     e·v ≠ 0.

Then the pair admits a tiling with a nonzero translation. More generally one needs only that the sums of species bits across corresponding j steps agree between banks at all seams, and u≠0.

As in the transverse cut proof index j pairs by consecutive integers, aligning the corresponding steps in every seam comparison. The midpoint identity projected on e forces the sums J_t of species bits on j pairs to be identical across all rows at each index t. If J_t is always one, every j match exchanges species, impossible without a periodic alternative by the fixed-slot test since u≠0. The same applies if only finitely many columns have J_t different from one, by taking a horizontal recentering limit. Otherwise choose two columns at least six apart with identical J equal to zero or two. Both members of each pair there have the same fixed bit b in every row.

At a seam traverse so the upper steps are i then j. For opposite hands the k edge connects the corresponding pairs directly through x',y', as in the transverse cut. For equal hands use the path from x' through y' to w across k then i. We must check that the extra species at y' agrees on the two paths. This need not follow from a single six-tile comparison.

Index in the traversal direction and call the two columns p<q. Write x_t,z_t,x_{t+1} and y_t,w_t,y_{t+1} for corresponding triples. Since the full vector identity holds for equal hands and the j sums are equal, u≠0 implies

    x_t+z_t = w_t+y_{t+1},      z_t+x_{t+1}=y_t+w_t.

Subtract and sum over p≤t<q. This gives x_p−x_q=y_q−y_p=0 because the two lower j pairs have the fixed bit b. At the two chosen columns z_t=w_t=b as well, so y_{p+1}=x_p=x_q=y_{q+1}. This is the required equality of extra species.

Thus the two indexed paths agree in all species and hands, whether or not a single column would determine them without the other. Follow each connection downwards, traversing the lower j pair only after an opposite-hand seam. At an equal-hand seam w is already based on the next seam. The proper disjoint lines, opposing sides and uniform collars are exactly those of the cited transverse cut, yielding a periodic alternative.

Combined with the distinct projection result this leaves, for pairwise distinct midpoint changes, only equality of the two same-hand projections or equality of all three projections on the k direction.
