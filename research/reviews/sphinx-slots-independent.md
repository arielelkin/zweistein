# Independent audit of the triangular sliding-contact constructions

18 December 2026. **Verdict — valid** for each restricted statement below. None of these conclusions settles the unmarked pair problem. The original periodic example and proofs were developed separately from this audit. No repair to those arguments was required.

## The physical example

I checked [the singleton exclusions and six-tile escape](../counterexamples/sphinx-sliding-slot.md) against unrestricted contacts. The two species have the stated five side vectors up to rotation, with the following independent checks. In triangular coordinates the angle of (38,8) has tangent 2√3/21. The squared lengths in order are 453,453,1587,5292,1083 on H and 1812,1083,1587,1812,453 on G. Computing turns by the dot products and signed determinants gives the angle tables in the example. Twice the cosine of twice that angle is 286/151, which cannot be the sum of a root of unity and its inverse. Thus the rational-degree and irrational parts really must cancel separately.

I attempted to put auxiliary corners into the shorter side of a contact, use a second straight angle, or charge several marks along a single ray. In an open segment simultaneously in the relative interiors of sides of two tiles, the two open half-disks are filled locally. A third corner there is impossible. A point with a genuine corner allows at most one straight angle. These arguments use neither a discrete set of directions nor any common endpoint subdivision. Even on an infinite fault line the shorter endpoint test holds on a ray separating two genuine corners.

For H the complete full-star list, writing U for either 60° corner, is ACU or a combination of B,U with twice the B count plus the U count equal to six. At a T the corresponding sum is three. BU at a T would put the other end of the m side, an A or C, strictly inside a longer edge. Every mark ACU therefore injects its charge into one of two directed rays of a UUU site. The charged ray has just one short edge abutting it on the half-plane opposite the straight angle and that edge's other end determines the mark. Distinct marked vertices counted by A cannot charge the same ray through a sequence of subdivisions. The bounded enlargement for all charged tiles can be taken as three diameters. Quadratic area growth with a linear annulus error then gives the claimed contradiction.

For G, the full possibilities are ACE, CCC and BBDD. The only T has B,D. Their common ray must have two equal 2m sides since each ends in a corner forbidden at a T. At ACE neither neighbor of C can show the short m side towards C. The ray from C along n encounters the BD point and its continuation on that bank is the entire o edge. The opposite 2m ends strictly inside it. In particular even if that endpoint is B or D, the new T has an impossible outer edge of length 2m. Every tile has A, so allowing CCC elsewhere does not remove this contradiction.

I checked the cell independently by separating lines between pairs of translated pentagons and exact area. The spread in each lattice coordinate is less than twice the corresponding period. Hence only nine translates per polygon can meet a cell copy in the interior. Each pair has a separating supporting line. The total area is the torus area, so a hole would be open and have positive area. The [integer audit](../searches/sphinx_slot_integers.py) also checks the two flat contact fractions, strict supporting lines and the two congruence classes via cyclic side and short diagonal data, which together give the full distance table. The periodic pattern does not establish independent sliding choices. No atlas uniqueness or prior-art judgement was attempted here.

## Radial hubs

I checked [the seven-wedge bound](../lemmas/sphinx-flat-hubs.md) including an adjacent alternative slot, coincident radii, and reflection. In the adjacent case the common axis P₁P₄ has the same direction in both configurations as seen towards P₁. The next ray towards P₂ therefore fixes the center uniquely. In the nonadjacent case the second center is on P₀P₂ and P₁P₃. The triangular-coordinate rotation maps P₂−P₀ to (−x,−1), giving d=kx. Intersecting yields λ as stated and the remaining ray gives p=x(k−1). In particular r=x(x−t)/Z is positive. Interchanging the registrations and reversing order preserves the designated pattern, so normalization by B≤1 loses no case. Equality gives identical reversed words. For the strict branch f is smaller than every other radius in the first word, even if x<1. The repeated-wedge exceptions p=1 and x=1 cannot occur together and the stated new wedges do have distinct unordered pairs in both cases. I replayed the supplementary real-algebra test, which returned UNSAT. The reduction from six wedges uses the two earlier reviewed radial face and unsigned symbol results. This argument requires genuine radial contacts.

## Signed one-hub and mixed-hub proofs

I reviewed [the single-hub result](../lemmas/sphinx-chiral-hubs.md) and [the two-alphabet metric result](../lemmas/sphinx-multihub-metric.md). The extraction of positive density requires first excluding smaller supports, as done there. A missing orbit in arbitrarily large translated balls gives a smaller support by compactness over a finite alphabet. The wedge operation under reflection is conjugation **and** reversal. The incidence normalization counts three wedges per face and six per hub. In the single-hub verifier, any differing doubled face coordinate determines a positive fraction with denominator at most six. Equality throughout admits the midpoint. Signs attached to each partition block include every conjugate-pair orbit. The finite contradiction tests need only enclosed faces, and the unpinned center in the separate verifier excludes any hidden orientation restriction. Repeated sites in a quotient are checked by reading lifted arrays in all directions. I replayed the producers and both verifiers. All 15,674 signed spoke survivors and both mixed-support sets of 956 and 4,710 entries matched the printed tables. Reading the four index-eight witnesses directly yields the listed failing face words. Their collapse counts are zero or three.

I checked specifically the possibility of unnamed offsets or free real positions. The metric domain needs a fixed finite alphabet of actual offsets. The enumeration of complement involutions is exhaustive there, including a real fixed point and conjugate off-axis pairs. In the metric scripts the coordinate determinant is a doubled area with lattice cell value one. It is legitimate to require each hub's area to be one minus twice the common gap area, even if a hub occurs at zero limiting density, since every hub is congruent. All geometric tests used to reject cases are necessary. In particular the disjunction admitting any pair of flat hubs is a relaxation, so it cannot exclude two genuine realizations differing only at the flat slots. My [separate calculation](../searches/sphinx_gap_cliques.py) works in the triangular basis with boundary-order letters and all supporting lines of a gap. See [the search record](../searches/sphinx-gap-cliques.md). The original direct and mixed metric scripts both reproduced the published numbers. All numerical rejections here rely on exact solver procedures without archived proof traces.

### Independent one-face check

The seven one-face positive masks longer than four in the specified alphabets can be rejected without a real-algebra solver. Reading the retained [mask table](../certificates/sphinx-sector-subsets.json) gives the following list, with words in the original face convention.

| Face | Mask | Reason |
|---|---:|---|
| 2,2,2,5,5,2 | 6 | Regular |
| 2,5,5,2,5,5 | 129 | Regular |
| 2,5,5,2,5,5 | 130 | Equal area |
| 2,5,5,2,−5,−5 | 66 | Threefold |
| 2,5,5,2,−5,−5 | 129 | Regular |
| 3,3,5,−3,−3,5 | 9 | Threefold |
| 3,−3,−3,−3,−3,3 | 18 | Threefold |

In the regular rows one hub has a constant letter, so the other hub (−5,2,−5,2,5,2) must have six genuine vertices of a regular hexagon. Its equally spaced occurrences of 2 give three alternate vertices whose centroid is the origin. This determines all other vertices by 60° rotation and contradicts distinct letters.

In the threefold rows one hub repeats a two-letter pattern three times. It cannot have exactly one flat vertex and is invariant under rotation by 120°. The congruent second hub must therefore be hexagonal with all edge lengths and turns repeating after two steps. Five consecutive letters in it are equal, supplying four equal consecutive edge lengths and three consecutive 60° turns. Thus it is regular. Three consecutive vertices in the run determine its circumcircle centered at the origin. This forces the sixth letter to agree.

In the remaining row put z equal to the offset for −5 and L that for 2. The words are (−5,−5,−5,−5,−5,2) and (−5,2,−5,2,5,2). Sum the successive coordinate determinants in the triangular basis. They give 4|z|² + 2L Re z and 6L Re z. Equality forces |z|² = L Re z, hence |z| < |L| since z is nonreal. The second polygon contains the three alternating L contacts, an equilateral triangle of circumradius |L|. The first is contained in the closed disk of that radius and touches the circle at only one point. No such disk can contain a congruent triangle without all three vertices on the circle, since the mean squared distance to its vertices equals the squared circumradius plus the squared distance to its centroid. This also handles a possibly flat contact on either polygon.

### Replay

Use Python 3.12.16, OR-Tools 9.15.6755 and Z3 4.16.0 in the pinned environment. Original checks ran to completion with assertions, no cutoffs and no stochastic search. The earlier sector verifier and radial result are dependencies of this review, as in the [previous audit](sphinx-signals-independent.md).

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_slot_integers.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_sliding_slot.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_flat_hubs.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_chiral_hubs.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_sphinx_chiral_hubs.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_chiral_hub_pairs.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_sphinx_chiral_hub_pairs.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_chiral_metric.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_multihub_metric.py
~~~
