# Independent review of the mirror-pentagon reduction and six cells

18 December 2026. **Verdict valid.** The proof under review concerns a mirror pentagon and any heptagon, all angles strictly obtuse, with at least six distinct side lengths across the pair. Every tileable pair in this domain has a doubly periodic four-face realization. The discussion of handedness concerns the handedness attained in that realization. The determinant criterion alone is inconclusive on the singular example. [Reviewed lemma](../lemmas/mirror-pentagon-heptagon.md)

## Global assumptions and finite reduction

A corner in the relative interior of a tile side would leave a half-plane of angle 180° for the incident corners. One proper corner is too small and two obtuse corners are too large. Thus there are whole-side mates and vertex valence three. Convexity ensures the corner counts are local, and uniform positive tile area and bounded diameter bound boundary errors by O(R) in a square of side R. The identities for corner number and total angle force equal densities of the two species. In particular neither species alone tiles in this domain. A path avoiding the locally finite vertex set gives a mixed seam. A shared length is therefore necessary.

A pentagon reflection fixes a vertex, since a reflection reverses cyclic order on an odd index set. The angular word and three independent length slots used in the reduction follow. Additional numerical angle equalities are covered because the designated variables are allowed to take equal values. Restricting length labels to first occurrence and minimizing the heptagon word over rotation and reversal preserves every equality pattern. Nine is the maximum because the two species have ten free positions altogether and at least one shared label. The separate partition checker recovers exactly 2,140 canonical palettes. It handles every side handedness by including both orders of the two endpoint records. [Independent partition route](../searches/verify_odd_area_tori.py)

For each host vertex the neighboring faces meet along an edge emanating from that vertex. Its two matched endpoints and its full extent force the outgoing side label of one neighbor and the incoming label of the next to agree. Together with the star angle sum, each record is necessary. A formal ring may fail to embed, and the proof uses the ring enumeration only for necessity. Both selected rings occur with the same angles. I checked the corner indexing against reversal of the native seam. I also checked the direction of row-space containment used for reducing affine systems. A smaller augmented row space gives a larger solution space, which is the one the producer retains. The fixed-angle filter can discard a row only when an angle is uniquely fixed outside the admissible open interval.

On the seventh word `0203445`, the imposed equalities are 3=6, 4=5 and 7=9 among angular variables. They give a reflection on heptagon vertex indices `j ↦ 3−j`, with fixed vertex 5. The corresponding side index reflection is `j ↦ 2−j`. Circumnavigating both directions from the fixed corner proves that the directed side units are transformed to the negatives of their reflected mates. The side lengths match on every orbit except sides 3 and 6. Subtracting the reflected closure from closure makes those two lengths equal because their units are distinct. Their different labels exclude the word. No assumption of the heptagon's metric mirror symmetry is needed in this argument.

## Surface witnesses and exact drawings

For each remaining system I replayed both original computations. The side pairings are free involutions that preserve lengths. Following a glued edge to the next side at its mate permutes the starting corners. Every orbit has length three and total angle 360°. Consequently each vertex link is a single circle. Opposite boundary traversals preserve the surface orientation, and connectivity of the face adjacency graph gives a connected compact flat surface. The lifted metric is complete. Its simply connected development covers the Euclidean plane and is one-to-one. Deck motions are free orientation-preserving plane isometries, hence translations. Compactness makes the translation group a rank-two lattice. The six torus types give a sufficient construction for any realizable polygons on their angle spaces, regardless of extra angle equalities. [Symbolic certificate](../certificates/odd-area-coronas.json)

I also reconstructed the six drawings independently of the original motif producer. I solved their exact length equations, checked every strict convexity side inequality, placed the four faces from the seams, and associated the drawing's reported basis with exact seam offsets. The coordinate error in the saved drawing data is less than 10⁻¹². For each ordered polygon pair I transformed both bounding boxes to exact lattice coordinates, enumerated every lattice translate whose bounding box could intersect, and tested separation on all convex side normals. The resulting exact translate-pair counts are 30, 26, 28, 24, 26 and 26 in certificate order. None overlapped in its interior. The summed tile area equals one period parallelogram. Local finiteness makes any uncovered set open, so an uncovered point would give positive missing area. This independently certifies that the six concrete arrangements cover the plane. [Geometry audit](verify_mirror_torus_geometry.py) · [Drawing data](../certificates/odd-area-motifs.json)

The checks found no unresolved defect. The proof covers existence of a periodic alternative for these shape pairs. It leaves individual nonperiodic arrangements and the unrestricted convex-pair problem open.

## Replay

Run from the repository root with assertions enabled.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/odd_area_coronas.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_odd_area_tori.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/odd_area_motifs.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_mirror_torus_geometry.py
```
