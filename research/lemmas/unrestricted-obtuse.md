# A sharp eight-face bound for obtuse pentagon–heptagon pairs

18 December 2026. **[Independently reviewed](../reviews/unrestricted-obtuse-independent.md).** This supersedes both mirror reductions in the common length range.

**Theorem.** Suppose A is a convex pentagon, B a convex heptagon, all twelve interior angles are strictly between 90° and 180°, and at least five distinct numerical lengths occur among their sides. If the two unmarked shapes tile the plane, they admit a translation lattice tiling with 4, 6 or 8 tile orbits, half of each species. At most eight different lengths occur. Both upper bounds are sharp, by different examples. No symmetry of either shape or special contact convention is assumed.

## Reduction to a finite test

A corner cannot be interior to a side. There would have to be one or more corners filling the other half-plane, which is impossible for these angles. Thus the contacts are whole sides. At a vertex two corners are insufficient and four exceed 360°, so precisely three meet. These arguments use local finiteness, immediate by the two finite diameters and positive areas. Count tiles anchored in a square of side R, obtaining m copies of A and n of B. For V vertices in the square, corner counts and degree sums give

    5m + 7n = 3V + O(R)
    540m + 900n = 360V + O(R).

Tiles causing a discrepancy lie in a bounded-width boundary strip, so their number is O(R). Thus m−n is O(R), whereas m+n has order R². Both species occur. A generic path between their interiors finds a mixed seam, hence at least one shared length. On a translation quotient of a plane tiling the same equations are exact and m=n.

Label the twelve side positions by numerical equality, starting each side at the vertex of its index, in counterclockwise order on each prototype. Distinct labels mean distinct lengths. Initially use twelve independent angle variables, named 01234 on A and 56789ab on B, allowing accidental equalities. Consider partitions of the side positions into k classes, with a shared class, for 5 ≤ k ≤ 11. The [producer](../searches/unrestricted_obtuse.py) enumerates a pattern on each species up to the dihedral action, then all partial injections matching B's labels to A's with at least one match. Every unmatched B label is fresh. It canonicalizes B under its dihedral action and all label permutations realized by stabilizers of A's pattern. The [checker](../reviews/verify_unrestricted_obtuse.py) takes the resulting list, constructs all 140 reindexings of each entry and renumbers labels by first occurrence. It verifies distinct minimal representatives, and that orbit sizes sum, at every k, to

    S(12,k) − sum over j of S(5,j) S(7,k−j)

where S counts set partitions, with out-of-range terms zero. The subtracted term is precisely the count with no shared class. This verifies completeness without relying on the stabilizer implementation.

A crown of a host has one record (t,j,s) per side i. A neighbor of species t places side j of equal length on i. Its native traversal agrees with that of the host for s=+1 and opposes it for s=−1. At the two ends of i the remote sides of this neighbor are j−s and j+s. The two remote labels presented at each host vertex must agree. Indices wrap within the corresponding polygon. Each vertex contributes a star equation requiring the host corner and the two presented corners to sum to 360°. For example, side j presents corner j at the start when s=+1, and j+1 otherwise. A mixed crown has at least one neighbor of the other species. First require a mixed crown on each species, using the side labels alone.

Delete any crown with a side i whose neighbor has no supporting crown. For support, if i carries (t,j,s), the neighbor at j must point back to the host on i with sign s. For δ=±1 let the record at i+δ be (p,l,d). The neighbor must carry (p,l−δd,−sd) at j+δs. The indices take the other incident sides at the common corner. Since the relative traversal sign is the negative of the product of the two placement hands, the third sign is −sd. Iterate to stability with all crowns, including nonmixed ones. No crown in a plane tiling can disappear, by induction using all actual neighbors as support.

In every tiling choose a mixed A crown and take B's crown across its first mixed side. List all such supported pairs, using both sets of star equations and the two polygon angle sums. Reject inconsistent systems and those fixing an angle outside the open interval by rational row reduction. Retain the maximal affine solution spaces per word pair, so an angle vector in a smaller space remains covered. Inclusion is reversed for the row spans of the augmented equations.

## Resolving an angle space X

1. A reflection j ↦ t−j on the vertices of either tile that preserves the angles throughout X pairs sides by j ↦ t−1−j. If just one pair of side labels disagrees, closure is impossible. Indeed the vertex reflection has a fixed vertex since the side count is odd. Reflection S in its angle bisector carries the directed unit vectors u_j to −u_(t−1−j), by successive equal exterior turns in opposite order. Apply −S to closure and subtract. This gives (L_i−L_l)(u_i−u_l)=0 for the sole unmatched pair. Distinct directed sides have distinct directions by strict convexity, a contradiction.
2. A recorded flat quotient settles **all** metrics with those length equalities and angles in X, by the construction below.
3. Otherwise take all surviving crowns whose equations together with X pass the inconsistency and fixed-angle tests. Iterate support deletion again. Absence of mixed crowns excludes tiling in X. For the other cases, restrict to crowns whose equations are implied by X, and again delete unsupported crowns. The computation checks that this last collection cannot support a mixed seam. A tiling in X must therefore use at least one crown from the compatible collection whose equations are not implied by X. Branch over every such crown, adjoining its equations to X. Each child has strictly smaller dimension and the children cover every tileable possibility. No claim is made that every compatible crown occurs.

During recursion discarded crowns are still impossible in all specializations. Repeated spaces can be processed just once. The checker uses each initial supported adjacent pair directly, omitting the maximal-space optimization. It tests containment in any certified quotient space of the same words, or recomputes the other exclusions and dimension descent from scratch. It imports the palette generator and certificate path only. Neither program uses a failed quotient search to exclude a metric.

## Flat quotients and counts

Each [certificate row](../certificates/unrestricted-obtuse.json) gives the length words, star equations, face hands and side partners. The first half of the faces are A. A negative hand reverses the side order and reverses the angle order starting at the same vertex 0. Take positively traversed disks in the prescribed hands and identify each paired side by reversing traversal. The checker verifies a connected face graph, fixed-point-free involution on equal-length sides, endpoint classes of three corners each and 360° angle sums by augmented rank. The link of each class consists of corner intervals with endpoints paired. It is connected by the generating identifications of the class and is a circle of angle 360°. Thus the quotient is a compact oriented flat surface without singularities. The complete simply connected universal cover develops by local isometry onto the plane, since by completeness finite segments lift to their endpoints, and the plane is simply connected. The deck group acts freely by orientation-preserving isometries, so consists of translations and by compactness gives a rank-two lattice. The lifted tiles give the required tiling.

| k | Palettes | Both mixed crowns | After support | Adjacent pairs | Maximal spaces | 4 / 6 / 8 face quotients | Reflection | No support | Split |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 12,553 | 2,171 | 1,135 | 15,293 | 1,888 | 1,242 / 11 / 343 | 65 | 229 | 11 |
| 6 | 11,624 | 343 | 296 | 819 | 371 | 307 / 1 / 51 | 12 | 0 | 0 |
| 7 | 5,568 | 34 | 34 | 50 | 38 | 34 / 0 / 3 | 1 | 0 | 0 |
| 8 | 1,508 | 2 | 2 | 2 | 2 | 2 / 0 / 0 | 0 | 0 | 0 |
| 9–11 | 238 + 24 + 1 | 0 | 0 | 0 | 0 | 0 / 0 / 0 | 0 | 0 | 0 |

The final four columns count processed spaces including children, so need not add to the root count. There are 1,994 positive quotient records. These can overlap or have no realizable metrics. The absence of any palette with nine or more lengths and both mixed crowns proves the length bound.

## Sharpness

The [exact examples](../certificates/unrestricted-obtuse-motifs.json) use these angle words in units of 7.5°. The sides use zero-based numerical equality labels.

| A / B length words | A angles | B angles | Minimum faces |
|---|---|---|---:|
| 01234 / 0253647 | 14 16 14 14 14 | 20 18 14 20 14 20 14 | 4 |
| 00123 / 1344255 | 17 16 13 13 13 | 22 18 13 16 22 13 16 | 6 |
| 01234 / 0254635 | 14 16 14 14 14 | 20 18 14 14 14 20 20 | 8 |

Each length is specified by its power-basis coefficients in Q(ζ₄₈), ζ₄₈ = exp(2πi/48), in increasing powers. Start vertex 0 at the origin with side 0 pointing along the positive real axis and accumulate exterior turns at the successive vertices. The [replay](../searches/unrestricted_obtuse_motifs.py) obtains the lengths from the exact normalized closure polytope using the [reverse mirror metric routine](../searches/mirror_heptagon_motifs.py), verifies positivity, distinct labels, closure and strict convexity, and develops the quotient. In lattice coordinates it checks every potentially intersecting pair of translated motif faces by exact separating axes and confirms total area equals lattice covolume. Decimal coordinates are for drawing.

In each case there is exactly one indexed crown per species even before imposing angle equations, as checked by the replay. The length words have no nonidentity dihedral stabilizer fixing numerical lengths, so native sides and hands are intrinsic. In the first and third examples A side 1 faces A side 1 with opposite native traversal. Its neighbor is a half-turn, in the same hand and a distinct translation orbit. Thus each hand of A occurs an even number of times in any translation cell. In the second example the unique crown puts three copies of A corner 1 together at every occurrence of that corner. Counting these corners on the quotient gives a multiple of three A faces. In the third example A side 0 faces B side 0 with matching traversal and A side 3 faces B side 5 with opposite traversal. The first matching pairs opposite hands and the second pairs the same hands. Both are bijections between the two species on the translation quotient, so both A hands occur equally often. The parity condition forces at least four A faces. With equal species counts these arguments give the stated minima over **all** translation lattice tilings of the respective pairs.

## Replay and limits

Use the repository's pinned Sage and Python environment on Linux x86-64, with assertions enabled. These complete deterministic runs have no solver, seed or timeout.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/unrestricted_obtuse.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_unrestricted_obtuse.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/unrestricted_obtuse_motifs.py
```

The example computations only certify the given shapes. The reduction covers continuous metric and angle parameters. This reduction does not treat four or fewer lengths, other side counts, or nonobtuse corners. Later work covers [four lengths](obtuse-four.md), [three lengths](obtuse-three-final.md) and [one common length](unit-census.md). The [two-length pilot](obtuse-two-short.md) covers a subset of the remaining patterns. It gives no reason for all tilings in the domain to be periodic. No literature priority is asserted.

### Scale of the remaining domain

The [cost check](../searches/obtuse_small_counts.py) uses the same canonical length patterns at k = 1 to 4. For each host, count mixed crowns by summing directed paths through its cyclically consecutive side slots. A state records the first and most recent remote length and whether a cross-species contact has occurred. Every neighbor choice with matching previous length extends the path. Close by matching the final length to the first. Multiply the two host counts before applying any support or angular tests.

| k | Palettes | Both mixed crowns | Raw crown pairs | Palettes above one million pairs |
|---|---:|---:|---:|---:|
| 4 | 6,355 | 3,275 | 4,423,026,625 | 71 |
| 3 | 1,239 | 1,005 | 1,866,614,427,011 | 487 |
| 2 | 70 | 69 | 276,500,840,628,224 | 68 |
| 1 | 1 | 1 | 35,232,873,547,182,080 | 1 |

This is a cost estimate only. A promising next step is to separate the high-multiplicity tail and impose the angular tests while building partial adjacent crowns. Replay in the same environment with no seed or cutoff.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_small_counts.py
```
