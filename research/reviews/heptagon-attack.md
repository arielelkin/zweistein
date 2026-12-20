# Independent hostile review of the fixed pentagon and heptagon

20 December 2026. **Verdict — valid** for the individual pair below.
This covers the [fixed construction](../lemmas/switch-heptagon.md) and
the corresponding complete argument in [the manuscript](../proofs/zweistein.md),
including its hand proof of the required corner cases. It makes no
priority claim and gives no verdict on any generalization.

## Exact claim and assumptions

Take (X,Y) to mean (X/200, Y√3/200). The two closed polygons are

    P   (477,-41) (600,-82) (723,-41) (623,59) (527,59)
    Q   (123,-41) (73,-141) (377,-141) (477,-41) (527,59) (423,59) (248,34).

The claim is existence of a plane tiling and absence of even a single
nonzero translation period in every such tiling. The only hypotheses
about a tiling are coverage by isometric copies of these two shapes and
disjoint interiors. One can try to use a single species, reflected copies,
arbitrary rotations or partial contacts. The numbers below refer to the
vertex table of the fixed construction, reproduced in the
[independent checker](heptagon-attack.py). The review uses the published
Hat theorems below as external results.

## Geometry and attempts to break the dissection

I tested all cyclic and reversed vertex identifications of P by complete
squared distance matrices. In the order of the five defining vertices
of P the unique corresponding lists are

    P₁      15  0   1   2  13
    P₂       4  5   6   7  14
    P₃       8  9  10  11  16
    P₄      15  0  12  11  16.

Only the last is clockwise. Q likewise has trivial symmetry. The two
classes have different numbers of extreme points. Strict support by
every side proves convexity. For the parent H with vertices 0 through
12, I checked positive area, no straight turns and separation of every
pair of nonconsecutive edges. I also checked pairwise separating lines
for the five pieces. Adding their directed boundary chains to the
reversed parent boundary, with 13 inserted strictly between 2 and 3
and 14 strictly between 7 and 8, gives opposite pairs only. Therefore
their winding numbers sum to the indicator of the interior of H off the
edges. This excludes holes and protrusions, since the closed polygons
are closures of their interiors. No planar embedding is inferred from
side counts or area alone.

## Arithmetic and omitted stars

Local finiteness follows since the tiles meeting any bounded disk fit in
a common enlargement and have areas bounded away from zero. At a corner
each incident tile supplies a corner sector or a straight sector. The
latter can occur at most once. Measure a corner by the primitive integer
pair for the complex ray X + i√3 Y from multiplying the conjugate of
the outgoing vector by the vector to the preceding vertex in positive
order. I obtained

    A      U      R     B      C       D     E      F
    -3,7  -1,1   0,1   -1,2   -23,7   1,2   -7,1   -11,4
    P     A U R U B           b b 1 x r
    Q     C D U E D E F       r (1+s) 1 r s r r

The final columns are outgoing lengths with
x = 12/25, s = 13/25, b = 41√3/100, r = √13/4.
Every ray lies strictly between 60° and 180°. I tested all 6,175
multisets of two through five corners drawn with repetition from the
twelve individual corners. Multiplication adds arguments. Keeping a
residual in [0,π) and counting each removed half turn distinguishes
a true 360° sum from larger multiples. Each step adds less than π.
The resulting multisets, merged by equal angle, are

    straight sector present   BD RR
    no straight sector        AAC ARE BBF UUU UDE BBDD BRRD RRRR.

This check does not use independence of arctangent values. I also
checked the hand argument. For t = arctan(2√3), twice the cosine of
2t is −22/13. The monic recurrence for a root of unity excludes
rational t/180 in degrees. Coefficient comparison in the manuscript
correctly forces the C, F and A stars. In particular at F, using C
would leave constant term 60 with t coefficient zero, whereas two A
corners already have coefficient two and the zero-constant corners
only increase it. At A, using exactly one B and no C would leave 150
to be filled by 90 and 120, which is impossible.

## Partial contacts, handedness and the auxiliary pentagon

Here is an independent way to force the four joins. If sides start at
the same point and run along the same ray with unequal lengths, the
shorter one ends beside a straight sector. Its far corner must be
B, D or R. This argument allows the longer side to continue arbitrarily
far. It uses no lower bound for lengths of *contact intervals*.

Normalize a Q by any isometry. At its C at 15, the two adjacent A
corners each face one r ray of Q. Neither can use its b ray there
since b < r and that b ray ends in U. Both therefore use r. Likewise
the two B corners at F at 16 cannot use x against r because x < r and
their x rays end in U. This forces the three whole joins across
15–13, 15–16 and 16–8. The middle join has a single tile on its far
side, since two distinct full mates would overlap inside. The ordered
A and B endpoints of the unique r side of P and its required half-plane
determine each placement, including the reflected one. Thus these are
exactly P₁, P₄ and P₃ above.

At 8 the E of Q and A of P₃ leave a single R. Its b and unit sides
are both longer than s. Whichever runs along 8–14 must extend past 14,
forcing a straight sector there. At 14 the D of Q must then meet B.
Across 14–4 this B cannot use x against r because x ends in U.
It follows that it uses r, forcing P₂. This already suffices without
knowing which side of the auxiliary tile extends past 14.

For a separate test of the manuscript's stronger geometric description,
the unit ray of R cannot run toward 9 because the b side of P₃
ends there in U. The R tile thus uses 8–9 and 8–7. Its coordinates,
in the same order as P, are

    (546,182)  (423,141)  (423,59)  (623,59)  (671,107).

These are obtained by rotating P by −120° and translating its vertex
6 to 8. The checker verifies congruence and separation from every piece
of the parent. The unit side runs through 14 and ends at 7 in U.
The alternative r side from 14 toward 7 would pass through that U
since x < r. Thus both the shorter proof and the manuscript's
argument exclude the wrong hand and permit the required partial contact.
The manuscript's whole-side observation is also valid. A full endpoint
excludes an opposite interval extending beyond it, and finite coverage
then gives whole opposite sides, only one when the total length is
less than twice the minimum side length.

## Stray components, existence and periods

A P has just one r side, with room for at most one full opposite Q.
Its A corner needs C or E, both belonging to Q. At every such Q, both
A places at C and the unique A place at each E are already occupied
by its four forced pieces. This covers every P and excludes all-P
tilings. An all-Q tiling fails at C. The partition is determined by
following four r sides from each Q. It commutes with translations even
across a putative fault line. Parent interiors cannot overlap, as an
open overlap would include a point off the finitely many child edges
of the two parents.

I compared the 13 steps with Kaplan's
[Hat outline](https://github.com/isohedral/hatviz/blob/main/geometry.js#L92-L96)
using its [retained coordinates](../certificates/hat-voronoi-primary-geometry.js-2026-10-19.txt).
Interpret the hexagonal basis exactly. Multiplying each √3 step by
41/100 and keeping the other steps gives the parent in the very same
index order. The length-two step is split at (177,−141) for this
identification, distinct from vertex 13. Thus H is Tile(1,b).

In Smith, Myers, Kaplan and Goodman-Strauss,
[*An aperiodic monotile*](https://arxiv.org/html/2303.10798v3),
Theorem 1.1 excludes any translation of an original Hat tiling and
Theorem 2.1 gives existence. [Theorem 6.1](https://arxiv.org/html/2303.10798v3#S6)
applies to the positive ratios √3 and b, neither equal to one. It
preserves orientations, including handedness, and ordered incidences
along maximal boundary segments. The end of §6 and Lemma A.6 also
give single length classes along these segments. In particular, a
period in H cannot disappear under the change of lengths. The offset
between corresponding oriented tiles sharing a side interval is fixed
by their positions in the two ordered lists on that segment. Translated
pairs have identical changed offsets. The adjacency graph is connected
by taking polygonal paths avoiding the locally finite vertices and
crossing edges transversely. Consequently the changed displacement
from each tile to its translated partner is constant and is nonzero
by the tile bijection. This would give a forbidden period of the Hat.
Conversely an original Hat tiling changes to an H tiling and can be
dissected parent by parent. This proves existence independently of the
finite drawing.

## Checks, defects and scope

The initial lemma citation to Theorem 2.1 needed the separate
aperiodicity reference. I checked the corrected citation to Theorem 1.1
in both presentations. I found no mathematical defect requiring a
repair. The independent computation uses Python 3.12.16 standard
library integers with assertions enabled, no solver, seed or time
limit. All finite domains stated above completed, including the two
choices for each of the relevant P rays. The script imports neither
the producer nor its data. I separately replayed the producer and
the finite illustration, which gave 1,156 parents and 5,780 children.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/heptagon-attack.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/switch-heptagon.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/heptagon-window.py

No uncertainty remains in the fixed-pair implication given the published
Hat theorems. This review does not reprove those theorems or evaluate
the novelty of the construction. Andrew Bayly's
[*An Aperiodic Set of Two Convex Polygons*](https://github.com/andrewbayly/aperiodic_convex_polygons)
already describes the dissection scheme. His §2 indices 0 through 13
correspond to 10, 11, 12, 0, 1, 2, the midpoint, 3, 4, 5, 6, 7, 8, 9.
His P, Q, R and S correspond to 14, 16, 15 and 13, respectively.
The fixed data audited here have (a,b,d) = (1,41√3/100,12/25).
