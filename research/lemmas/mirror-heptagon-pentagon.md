# A mirror heptagon with an obtuse pentagon

18 December 2026. **Proved by finite reduction and internally cross-checked.** The [independent project review](../reviews/mirror-heptagon-independent.md) confirms the reduction and the six distinct cells. The exact [five-length reduction](../certificates/mirror-heptagon-five-length-sweep.json), [six-length control](../certificates/mirror-heptagon-sweep.json) and [independent partition and quotient checker](../reviews/verify_mirror_heptagon_reduction.py) give all finite premises below.

## Statement

Let A be any convex pentagon and B a convex heptagon admitting an orientation-reversing self-isometry. Let all native angles be strictly obtuse, and suppose at least five distinct numerical length values occur on the sides of the pair. If these shapes tile the plane, they have a doubly periodic tiling with two pentagons and two heptagons per period cell. At most six distinct length values occur in a tileable pair in this domain.

The construction search was motivated by the [odd-area nonsquare criterion](odd-area-forms.md). A mirror on B makes its odd area matrix vanish on the whole-side closure space. Because of the ratio constraint below, the signed count of A per copy of B would have to be irrational if its square were forced to be a positive rational nonsquare. The conclusion here gives a periodic alternative throughout this domain. It also excludes that particular mechanism for plane existence with no periodic alternative.

## Necessary crowns

Strictly obtuse angles force whole-side contacts. At a native vertex on the interior of a side, the unfilled half-plane would have angle 180°. It cannot be filled with one proper corner or at least two obtuse corners. At every vertex exactly three corners fill 360°. By area and diameter bounds, counting corners in a side-R square differs from counting all corners of tiles anchored in the square by O(R). If the two tile counts are m and n and the number of vertices is V, then

    5m + 7n = 3V + O(R)
    540m + 900n = 360V + O(R).

It follows that m−n = O(R), and m+n has order R². Both species occur, and some side has different species on its banks. To see the latter, join points inside two tiles of different species by a path that avoids vertices and crosses the finitely many intersected sides transversely.

Number B's vertices with its mirror-fixed vertex first. The cyclic angle-variable words for A and B are `01234` and `5678876`. Further coincident angles are allowed. The side labels instead encode exact equalities, with different labels required to denote different lengths. Before equality identifications there are five positions free on A and four on B. In native order B has the length pattern `abcdcba`. A shared length lowers the maximum number of distinct labels to eight. Enumerate partitions of the nine positions, expand the mirror slots and minimize the normalized length word over the dihedral choices for A. B is already indexed at the mirror axis and reversal preserves its length pattern and its angular variables up to the fixed mirror. These symmetries preserve the search domain.

For a host side, select a neighbor's species, native side and its boundary traversal sign relative to the host. Require equality of their side labels. The sign determines which native corner and which remote side the neighbor presents at each end. At a host vertex, require that both remote side labels match and that the three angle variables sum to 360°. A full cycle of such records is a formal crown. Each endpoint of a mixed seam has a crown containing at least one neighbor of the other species. Therefore a tileable pair has one mixed crown of each host species for the same angle values. In the program, anchoring a mixed crown by its earliest unlike side enumerates all these crowns, including ones whose underlying geometry eventually fails. For the six-length control the program used all crowns, including single-species formal crowns.

Pairs of crowns are merged by their sets of star equations and by affine row space with the two angle sums imposed. RREF discards inconsistent systems and systems fixing one angle outside (90°,180°). Larger affine spaces for one labeling already cover their subsets. The code only uses these filters for necessity. [Enumeration](../searches/mirror_heptagon_sweep.py)

| Minimum lengths | Palettes by length count | Palettes with both crowns | Indexed crown pairs | Star-set pairs | Fixed-angle filter passes | Maximal spaces | Flat quotients |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 310, 54, 4 | 4 | 2,816 | 6 | 1 | 1 | 1 |
| 5 | 825, 310, 54, 4 | 29 | 48,000 | 217 | 32 | 20 | 19 |

The separate checker generates set partitions using Sage, builds endpoint chains with their accumulated corner equations, and checks entailment by rational rank. For each surviving pair of crown equations it certifies that the equations imply at least one listed space for that same word. It validates vertex classes of the quoted surface witnesses by union of their glued endpoints. [Cross-check](../reviews/verify_mirror_heptagon_reduction.py)

## The one surviving six-length word and the five-length exception

The only maximal six-length space has A word `00123`, B word `4502054` and star equations `048`, `177`, `238`, `566`. Each triple requires sum 360°. Each remaining tileable word has exactly five lengths. The five-length certificate contains the 20 maximal spaces including the six-length one. It gives a four-face gluing for 19. One of the listed gluings uses one direct and one reflected A. This is a choice of witness and carries no implication that every witness requires both hands.

The sole row without a gluing has words `00123` and `0422240`. The seven stars `005`, `166`, `225`, `338`, `448`, `778`, `888` force the four distinct variables of B and the five corner values of A to have the form

    A = (x, 300−2x, x, 120, 120)
    B = (360−2x, 30+x, 120, 120, 120, 120, 30+x),
    90 < x < 105.

A's angle word is fixed by the vertex reflection `j ↦ 2−j` modulo five. Reflecting across the bisector of vertex 1 exchanges the two emanating side directions away from that vertex. Equal turns then extend the reflection to all native directions. For the counterclockwise directed unit vectors it gives `S u_j = −u_(1−j)`. The paired side indices are 0 and 1, which have length label 0, and 2 and 4, whose labels are 1 and 3. Side 3 is fixed. Apply `−S` to closure and subtract the result from closure. This gives `(length_2−length_4)(u_2−u_4)=0` with `u_2 ≠ u_4` by strict convexity. The lengths must coincide, contradicting their different labels.

A separate test rejects the same row at the crown level. Every angle triple is affine in x, so its possible exceptional roots in (90,105) divide the interval into `(90,100)`, `{100}`, `(100,105)`. Each has the same crown counts. Across a seam, a neighboring crown must reproduce the root tile and the two tiles meeting both seam endpoints, with their same native side indices and traversal signs. Concretely, let host side i match side j of the neighbor with sign s, and let host side i+δ match side k of another tile with sign d for δ=±1. Then in the neighbor's crown, side `j+δs` must match side `k−δd` of that other tile with sign `−ds`. The sign follows from the native signs being the negative of the ratio of face handedness across a seam. The two remote side indices follow by taking the other incident side of each already placed corner. Removing crowns without such support and iterating leaves counts `[8,192]`, `[0,128]`, `[0,0]` in every stratum. This is a necessary compatibility test across shared seams. The metric contradiction already suffices without this additional test. [Reciprocal crown replay](../searches/mirror_heptagon_reciprocal.py) · [Stratum certificate](../certificates/mirror-heptagon-reciprocal.json)

## Existence from the surface witnesses

Take four positively traversed polygon disks in the handedness from the certificate. Pair each whole side with its indicated equal-length mate by reversing boundary traversal. The recorded pairings are fixed-point-free involutions. The checker verifies a connected face graph, eight vertex classes of three corners each, and a 360° sum at each class. Each vertex link is connected because the class is generated by endpoint identifications and has degree two around each face sector. Thus the quotient is an oriented compact flat surface with no singularities. The lifted metric on its universal cover is complete. Development into the plane is a local isometry and a covering, since any finite straight segment lifts through its endpoint by completeness. The plane is simply connected, so the development is a global isometry. The free orientation-preserving deck motions are translations, and compactness supplies a rank-two lattice. The four disk orbits tile the plane. This gives a sufficient criterion for all realizable shapes in each reported angle space and proves the statement.

## Exact drawing fixtures and the odd-area screen

For the six-length space the metric sweep exhausts the angular grid with values 97.5°,105°,…,172.5°. It finds 150 assignments and 100 that admit distinct positive lengths. On all 100 the ternary real area form at the identity character is singular. For the 20 spaces of the larger reduction the metric sweep exhausts the coarser 105°,120°,…,165° grid per space. It finds 46 assignments including duplicates at space intersections, with 16 metric successes. Eight have closure dimension below three, and on the other eight the tested ternary restrictions of the real area form are singular. A grid outcome does not prove a continuous statement about that form. The surface witnesses settle the continuous tileability question in the stated side-count and length domain.

For each tested angle choice, the lengths come from the closed linear space cut by the sum-of-lengths normalization and the nonnegative orthant. The code lists every basic feasible solution by exact elimination in Q(ζ₄₈). The normalized nonnegative polytope is compact. It contains strictly positive lengths exactly when the mean of its vertices is strictly positive. Distinct lengths are possible in that positive region exactly when the closure space does not identically equate a pair of labels. When the mean has a coincident pair, the code tilts it by a sufficiently small rational multiple of a kernel direction chosen outside the union of the equal-coordinate hyperplanes.

Each saved example gives its angles, exact coefficients of the length values in Q(ζ₄₈), the placed faces and the lattice basis. Direction j is obtained by accumulating the exterior turns through successive corners from side 0 pointing along the positive real axis. The replay verifies exact closure and strict convexity, then tests disjoint interiors of every lattice translate whose bounding box can meet a motif face. The total area equals the lattice parallelogram area, so these checks certify coverage. The drawing coordinates are decimal approximations. The second fixture set contains two constructions of the same shapes and arrangement for the word `00121 / 3402043` at their displayed common parameters. There are six distinct drawable tilings across both fixture sets. [Six-length fixture](../certificates/mirror-heptagon-motifs.json) · [Five-length fixtures](../certificates/mirror-heptagon-five-length-motifs.json)

## Replay and scope

The commands are deterministic and require no solver, seed or time cutoff. The symbolic enumeration covers continuous angle and metric parameters under its hypotheses. The geometric fixture searches cover their specified grids only. The domains with four or fewer lengths, angles that include right or acute corners, and other side counts remain open here. No literature priority is asserted.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/mirror_heptagon_sweep.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/mirror_heptagon_sweep.py --five
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_mirror_heptagon_reduction.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/mirror_heptagon_reciprocal.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/mirror_heptagon_motifs.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/mirror_heptagon_motifs.py --five
```
