# A periodic escape from equal flanks at two right corners

18 December 2026. The [independent review](../reviews/three-angle-right-glide-strips.md)
confirmed the singleton escape and mixed sample.
A genuine convex pentagon with exactly two nonadjacent right
corners admits a doubly periodic singleton tiling if its two
sides immediately following those corners in cyclic order have
equal length. The statement also holds for the two sides
immediately preceding them. A mixed four-tile witness for
the rank-two profile 00 is given below.

Walk counterclockwise around the native pentagon and call the
outgoing sides of the right corners E and F. Take two copies.
Glue E of the first to F of the second, and F of the first
to E of the second, in both cases identifying the right endpoints.
The selected sides are disjoint, since they consist of distinct
right and nonright endpoints. The gluing produces an annulus,
as can be seen by thickening the two polygons joined by their
two side seams. The remaining boundary in each copy consists
of two paths between E and F. One path goes from the nonright
end of E to the right end of F, and the other from the nonright
end of F to the right end of E. Each boundary component
therefore uses one copy of each path. The path joining the
nonadjacent right labels through one intermediate corner has
a single unglued side, and the other path has two. Thus each
boundary cycle has two sides after dropping the straight join
of π at the paired right corners. Their lengths agree between
boundary components, with one a native side and one the sum
of two unglued native sides.

The nonright endpoint of each seam forms one boundary corner
of angle equal to the sum of the two nonright incident angles.
The other boundary corner is the remaining single angle. This
pair is complementary to 2π since a pentagon has angle sum 3π,
and its two right angles sum to π. On the two boundaries identify
the two sides by arclength, using the correspondence that
exchanges the two corner roles. This is a well-defined
boundary isometry since a cycle with two edges admits the
reversal that fixes each indexed edge setwise and swaps its two
vertices. Each combined vertex now has angle 2π. All interior
points of the glued boundary have total angle 2π including any
straight subdivision points. The resulting connected closed
flat surface has a translation torus cover of degree at most
two. Its Euclidean development yields a periodic singleton
tiling with at most four pentagons per cell. Reversing the native
cycle treats the case of equal preceding sides.

For right words 01022 and 01202 this gives respectively aliases
0=2 or 1=4, and 0=3 or 2=4, in local side indices. It applies
at every angle of these profiles and without a condition on
the lengths of other sides or on possible mixed witnesses.

## Mixed exact sample

The [continuous-flow relaxation](../searches/three-angle-right-continuous-flow.md)
at cos b=3/5 and sin b=4/5 with mixed contact allowed a
metric in profile 00, aliases ((0,2),(5,7)). Both cyclic angle
words are 01022. Take directions

    (1,0), (7,24)/25, (−24,7)/25, (−4,−3)/5, (0,−1)

and the respective lengths (39,23,39,10,27)/64 and
(151,7,151,10,43)/64. The two species are distinct by
their different side-length multisets. Let P,Q be the coordinate
lists obtained by accumulating these vectors from the origin,
omitting the final return to the origin. Let R be the reflection
matrix with rows (−24,7)/25 and (7,24)/25. For S=P,Q define
g_S(x)=Rx−R S_2, where S_2 is vertex index 2 counted from 0.
The map takes side 2 onto side 0, aligning the right endpoints.
Its square translates by (−1/8,−7/8) for either species.
The boundaries of the resulting glide strips use the plain
side 3 and the concatenation of sides 1 and 4.

For an exact plane witness use motif P, g_P(P), H(Q), H(g_Q(Q))
with H(x)=(0,5/16)−x. The map H aligns one zigzag boundary of
each species, swapping their corner roles. On the other
boundary the alignment is g_P H g_Q^{-1}. The composition
of the two half-turns gives the second translation of the
listed motif. Explicitly its basis vectors are

    (−1/8,−7/8), (−47/16,21/16).

The [rational certificate](../searches/three-angle-right-glide-strips.py)
checks the motif directly, without using the boundary argument.
All directed side vectors close with successive positive turns.
The absolute basis determinant equals the sum of polygon areas, 175/64.
For each ordered polygon pair, bounding boxes in lattice
coordinates give a finite exhaustive set of integer translations
at which the interiors could intersect. At each such translation
other than a tile against itself, the polygons have disjoint
interiors by an exact supporting-axis test. The union of the
periodic translates is locally finite and closed. Its complement,
if nonempty, would be open and have positive area on the
translation torus, contradicting the area equality. Hence this
is a periodic tiling using both prototiles. The singleton
construction above also applies to each prototile individually.

Replay uses the standard library only and has no timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-glide-strips.py

Stable atlas ID **right-pentagon-mixed-glide-strips**.
The [drawing geometry](../certificates/three-angle-right-glide-strips-atlas.json)
is exported by the same certificate with the `--atlas` option.
A cyclic direction and length-ratio comparison against 639
pentagon faces in the literal atlas catalogs found neither
prototile up to uniform scaling and reflection.
