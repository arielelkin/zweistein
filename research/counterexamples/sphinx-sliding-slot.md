# Two individually nontiling pentagons with a movable flat contact

18 December 2026. **Status — proved internally**. [Independent project review](../reviews/sphinx-slots-independent.md#the-physical-example) passed. This is a counterexample to the sufficiency of individual nontilability and a complementary-contact design. The pair admits a six-tile periodic cell. It is **falsified** as an aperiodic candidate.

## Geometry

Use the triangular basis 1, ω = exp(iπ/3), both divided by 84. Each row gives the genuine vertices A,B,C,D,E of one convex pentagon in counterclockwise order.

    H   (23,−4)    (4,19)   (−19,23)   (−42,0)    (42,−42)
    G   (23,−4)    (61,4)    (42,42)    (−4,65)    (4,19)

In unscaled triangular units write m = √453, n = 19√3, o = 23√3 and L = n+o. Then

    m < n < o < 2m < n+o.

Let α be the acute angle with tangent 2√3/21. Its size in degrees is irrational. Otherwise exp(2iα) is a root of unity and twice the cosine of 2α is a rational algebraic integer, hence an integer. In fact 2 cos(2α) = 286/151. Direct subtraction of the coordinate pairs gives the following data, with lengths starting at AB, counterclockwise headings measured from the first basis axis and angles starting at A. All angles here are in degrees.

| | Side lengths | Headings | Interior angles |
|---|---|---|---|
| H | m, m, o, L, n | 120−α, 180−α, 210, 330, 90 | 150+α, 120, 150−α, 60, 60 |
| G | 2m, n, o, 2m, m | α, 90, 150, 240+α, 300−α | 120−2α, 90+α, 120, 90−α, 120+2α |

These data distinguish the shapes, and all genuine edges have the other vertices strictly to their left. The following two exclusions permit reflections, all partial-edge contacts and unbounded straight seams. At a tiling vertex, a straight angle can be provided by a tile whose side contains that vertex in its relative interior. Call such a point a T. The remaining angles then sum to 180°. As usual, finite positive inradius and bounded diameter give local finiteness. Along a ray between two incident corners the two bordering sides coincide up to the shorter endpoint. If their lengths differ, this endpoint is a T.

## H cannot tile by itself

At a vertex with A or C the coefficient of α must cancel. Therefore this vertex has one A, one C and one 60° corner. Call it a marked vertex for this counting argument. Neither A nor C can occur at a T. The possible pairs of corner types at a T are B with a 60° corner, or the T has three 60° corners.

The alternative with B fails. The common ray separating B from the 60° corner has length m on the B side, ending at A or C. The other side has length at least n, forcing a T at that A or C. Thus every T uses three 60° corners.

At each marked vertex the 60° corner has an incident side of length L. It borders a shorter edge of the A or C corner there. Charge the marked vertex to the T at the end of that shorter edge. A T can receive at most two charges, one along each ray of its straight side. In each direction there is only one adjacent shorter tile side ending at the T, and its other endpoint determines the charging vertex.

Take the N tiles whose centers lie in a disk of radius R, with any fixed interior choice of center on each copy. Their A corners give N distinct marked vertices. Each uses one 60° corner. The charged points supply at least N/2 more distinct sites, each using three 60° corners, disjoint from the marked vertices. All of these corners belong to tiles within a bounded enlargement of the disk, so there are at most 2N+O(R) available 60° corners. Here a fixed-width annulus meets only O(R) tiles by the inradius and diameter bounds, and N grows quadratically by covering area. The requirement of at least 5N/2 corners contradicts this estimate.

## G cannot tile by itself

At a vertex let k count corners of types A,C,E and l corners of types B,D. Irrationality forces the α-coefficient to vanish, leaving 4k+3l = 12 at a full vertex or 6 at a T. Thus any A or E occurs in an A,C,E triple. A C belongs to such a triple or to C,C,C. Only B and D can occur at a T, where there is one of each.

At a T, the inner common ray between B and D has side lengths chosen from {n,2m} and {o,2m}. Both of these sides end at A, C or E, where another T is forbidden. Hence these two lengths must agree, forcing 2m on each side. The two outer rays at the T therefore start sides of lengths n and o.

Now consider C in a triple A,C,E. Its two sides n and o face sides of lengths m or 2m. An opposing side of length m would end at A or E and force a forbidden T, so both sides face 2m. Follow the side of length n. Its end is a T inside the side of length 2m. The straight continuation on the same bank as n must have length o. Since n+o > 2m, the end of the opposite 2m now lies strictly inside this continuation. It would be a T with one outer corner side of length 2m, contrary to the forced lengths n and o. This excludes every A,C,E triple and thus a tiling.

## The periodic escape

Here a unit step of the triangular grid has length 84 in the coordinates above. In direction i, place the hub's contact point relative to the grid site by rotating the indicated vector through i times 60°.

    label −3     (23,−4)
    label  3     (19,4)
    label  2     (42,0)

Reading directions 0 through 5, the two words

    q = (−3,−3,−3,2,−3,2),    p = (−3,−3,−3,2,3,2)

give the same hub H after removing the flat point in direction 4. In q this point is (−4,−19), at fraction 19/42 along DE. In p it is (4,−23), at fraction 23/42. The words are inequivalent because q uses only one of the conjugate letters and p uses both. Thus identical unmarked hub geometry locally permits a real shift in the contact. This local observation does not assert that p is independently selectable in the repeating construction.

For the periodic cell use the following two rows at lattice positions u+vω in ordinary unit lengths.

    v even    (−3,−3,2,−3,2,−3)
    v odd     (−3,2,−3,−3,−3,2)

These are rotations of q. Read each counterclockwise triangle ijk by the six directed contacts ij,ik,jk,ji,ki,kj. In each row, for the six successive sectors around the vertex, the resulting words are even shifts of

    (−3,−3,2,−3,−3,2)

or of its reversal with 3 and −3 exchanged. Joining the contact points in boundary order ij,ji,jk,kj,ki,ik gives G up to isometry with one coincident pair. The [exact check](../searches/sphinx_sliding_slot.py) reads all twelve sectors, compares ordered pairwise distances allowing reflection, and checks strict supporting half-planes for every genuine side. The [six polygons and periods](../certificates/sphinx-sliding-slot.json) use two hub rows and both triangle orientations anchored at each site.

All chords around a hub are shared in reverse direction by a face. Along a grid edge the two faces share the same endpoints and oppositely traverse the exposed segment. At a collapse the segment has zero length. These cancellations give plane coverage by the [boundary winding argument](../lemmas/sphinx-sector-subsets.md#geometric-application). Alternatively, the total area in the periodic cell equals its area by the coordinate determinants. Edge cancellation makes multiplicity locally constant off the vertices with the same value across every regular edge interval. The plane minus the discrete set of vertices is connected, so that value is constant and equals one by area. Local finiteness then excludes holes or interior overlaps.

## Scope and reproducibility

This is a physical control for the triangular-grid signal mechanism inspired by the Sphinx matching problem. It is not a derivation of the Sphinx substitution. The construction permits complementary contacts and excludes every one-species plane, but leaves an explicit periodic assignment. No claim is made about unique recomposition or the classification of all other tilings.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_sliding_slot.py --check
~~~

Python 3.12.16, exact integers except in the [atlas drawing](../certificates/sphinx-sliding-slot-atlas.json). No search or seed is required. Atlas ID **sphinx-sliding-slot**. A check of the stored drawings using normalized sorted squared edge lengths found no earlier pair with matching signatures. No claim of literature priority. The two individual exclusions above use no external pentagon classification.
