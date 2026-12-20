# A convex pentagon and a convex heptagon forcing the Hat family

20 December 2026. **[Independently reviewed](../reviews/heptagon-attack.md).**
This is an instance of [Bayly’s dissection](https://doi.org/10.5281/zenodo.23845916).
No priority claim. [Exact check](../searches/switch-heptagon.py) and
[coordinates](../certificates/switch-heptagon.json). The atlas
ID is `switch-heptagon`.

**Claim.** The unmarked convex pentagon P and convex heptagon Q below
tile the Euclidean plane. Every tiling by the pair, with arbitrary
isometries and contacts and allowing omission, partitions canonically
into copies of Tile(1,41√3/100) in the family of Smith, Myers, Kaplan
and Goodman-Strauss. Consequently no such tiling has a nonzero
translation period.

## The two shapes and their parent

Write vᵢ for the point (X/200, Y√3/200) in Cartesian coordinates,
using the positive square root of three.

     i    X     Y          i    X     Y          i    X     Y
     0    0     0          6  723   −41         12    0    82
     1 −123   −41          7  623    59         13   73  −141
     2  −23  −141          8  423    59         14  527    59
     3  377  −141          9  423   141         15  123   −41
     4  477   −41         10  300   182         16  248    34
     5  600   −82         11  200    82

Take the closed polygons specified by these counterclockwise lists.

    P       4   5   6   7  14
    Q      15  13   3   4  14   8  16

The parent H has boundary 0 through 12 in that order. The following
table uses point indices. Each entry Pᵢ is a copy of P, with P₄
reflected relative to P. P₂ is the defining copy.

    P₁      0   1   2  13  15
    P₂      4   5   6   7  14
    P₃     16   8   9  10  11
    P₄     11  12   0  15  16
    Q      15  13   3   4  14   8  16

Here and below the numbers and names serve to describe geometry. No
label or hand is prescribed on the tiles.

Put

    b = 41√3/100,    x = 12/25,    s = 13/25,    r = √13/4,
    t = arctan(2√3)    in degrees, 60 < t < 90.

The directions of the successive sides of P and Q, in degrees, are

    P     −30      30     120     180     180+t
    Q     180+t     0      60       t     180     120+t     300−t.

For example, the displacement 4→14 has integer entries (50,100)
in the table, so its direction is t. Rotate it by 120° to obtain
8→16, and rotate its reflection in the horizontal axis by −60° to
obtain 16→15. Direction differences give the interior angles below.
Each letter denotes the same angle wherever used.

    P corner       A         U      R      U        B
    angle         30+t     120     90    120      180−t
    length out     b         b      1      x        r

    Q corner       C         D      U      E        D      E        F
    angle        300−2t      t    120    240−t      t    240−t     2t
    length out     r        1+s     1      r        s      r        r

All angles are strictly between 60° and 180°. Each directed side
places every nonincident vertex strictly to its left. The four P
copies, read in the order of the table, have corner lists U R U B A,
A U R U B, B A U R U and U R U A B. The side lengths and angles
agree in the asserted correspondences, also checkable by the squared
distance formula (ΔX²+3ΔY²)/40000.

The boundaries of the five polygons cancel in opposite pairs on all
interior edges. What remains is exactly the directed boundary of H,
with v₁₃ on v₂v₃ and v₁₄ on v₇v₈. Thus the sum of winding numbers
off those edges is the winding number of H. As all the polygons are
simple and oriented positively, the pieces cover H without interior
overlap. Closedness gives coverage on the edges too.

## Source theorem and existence

Mark the midpoint of v₂v₃, distinct from v₁₃. The successive headings
of H in units of 30° are then

    −5  −2   0   0   2  −1   1   4   6   3   5  −4   6  −3.

Even headings have length 1 and odd headings length b. This is
Tile(1,b) of Smith, Myers, Kaplan and Goodman-Strauss,
[*An aperiodic monotile*, §6](https://arxiv.org/html/2303.10798v3#S6).
The original Hat has the same list with b replaced by √3. We use
their Theorem 1.1 for Hat aperiodicity, Theorem 2.1 for existence,
and Theorem 6.1 for the change of ratio.
Both ratios are positive and distinct from one. The correspondence
gives existence and transfers a hypothetical translation symmetry
to the original Hat. To see the latter explicitly, their Lemma A.6
aligns all original Hat tilings with a common [3.4.6.4] Laves tiling.
As explained at the end of §6, each maximal segment of a tile boundary
network carries a single length class. Theorem 6.1 preserves the
incident tiles in order on both banks of these segments and their
orientations, changing only the designated lengths. Consequently the
marked steps correspond across neighbors, and the step vertices are
in bijection. On two translated copies of any directed step the
changed vectors agree. Thus the displacement from an image vertex
to the image of its translate is constant on adjacent vertices and
hence throughout the connected tiling. This translates corresponding
tiles to one another and, by injectivity on vertices, a nonzero
period cannot become zero.

It follows that H tiles the plane and admits no tiling with a nonzero
translation. Dissect each H of any such tiling by the displayed table,
transporting the pieces by the isometry of that H. This proves
existence for P and Q.

## Possible corners in an arbitrary tiling

Now take any tiling by the two shapes. It is locally finite by the
common diameter bound and positive minimum area. At a point that is a
corner of at least one tile, a sector of 180° can arise from the
interior of a side of a different tile. There is at most one such
sector. Call the point **full** when there is none.

The angle t is incommensurable with 180°. Otherwise exp(2it), using
degree notation, would be a root of unity and the sum with its inverse
would be an algebraic integer. But twice the cosine of 2t is −22/13,
a rational noninteger. Thus the two coefficients in any sum of the
listed angles, the constant term and the coefficient of t, must agree
separately with the target. At most five corners fit around a point.
Testing multisets of up to five letters gives exactly

    180°       BD   RR
    360°       AAC   ARE   BBF   UUU   UDE   BBDD   BRRD   RRRR.

The 180° list supplies the native corners beside a side-interior
sector. In particular A, U, C, E and F are always at full points.
A corner R can only come from P.

We use two elementary contact facts. If one side has both endpoints
full, its opposite bank is a concatenation of whole sides. Indeed
the finitely many tiles incident on its open segment cover it from
the opposite side by intervals, with disjoint interval interiors.
An interval extending beyond either endpoint would put that endpoint
inside another side. The same reasoning applies to a side starting
from a full point if its endpoint is known to have a corner which
cannot occur beside a straight sector. The shortest side in the
inventory is x and

    0 < x < s < b < r < 2x < 1.

It follows that a side of length r, b or x with both endpoints full
has exactly one whole side opposite. Also, two sides on a common ray
cannot have unequal lengths if the shorter one's far corner is always
full. That corner would lie inside the longer side.

## Every heptagon forces its four pentagons

Normalize any Q to the coordinates above by an isometry, possibly
reversing orientation. A prescribed side with both endpoint labels
and the half-plane containing the tile specifies a unique placement
of P whenever that ordered side occurs only once. In particular the
r side of P is unique and its A and B ends differ.

1. At v₁₅ the C requires two A corners. At v₁₆ the F requires two B
   corners. These are full points, so the r side v₁₅v₁₆ has a whole
   mate. That mate is a pentagon running from A at v₁₅ to B at v₁₆.
   This fixes P₄, the reflected pentagon bridging C and F.
2. At v₁₅ the other side of P₄ goes to v₀. It has length b and ends
   at U. Since A and U require full points, this side has a whole
   mate. The other A there must therefore use its b side against P₄,
   leaving its r side along v₁₅v₁₃ of Q. This fixes P₁. At v₁₆ the
   other side of P₄ goes to v₁₁. Its length is x and its far corner
   is U. The starting point is full by F, so this side likewise has
   a whole mate. The second B there uses its x side against P₄ and
   its r side along v₁₆v₈ of Q. This fixes P₃.
3. At v₈ the E of Q and the A of P₃ leave a right angle. It must
   be the single R of a further pentagon, whose incident sides are
   b and 1. On the ray from v₈ to v₉ the side of P₃ has length b
   and ends at U, which cannot lie inside a side of length 1.
   Thus the new pentagon uses its b side on this ray. Its unit side
   runs from v₈ towards v₁₄, continuing past v₁₄ to v₇ since
   |v₈v₁₄|=s and |v₈v₇|=1. The unit side lies on the
   outer boundary of H and the pentagon occupies the opposite
   half-plane to Q along v₈v₁₄. It supplies the straight sector at v₁₄.
4. The D of Q at v₁₄ must therefore be accompanied by B. The side
   from this B towards v₇ can have length x or r. The remaining
   distance to v₇ is x. The longer option would contain v₇ in its
   interior, impossible since the unit side just traced ends in U.
   Thus the x side runs to v₇. The r side from B lies along v₁₄v₄
   of Q, fixing P₂.

These four pentagons are distinct, since their unique r sides cover
four different full sides of Q. Their union with Q fills H by the
dissection. The auxiliary pentagon of step 3 lies outside this group.
Indeed its R corner is at v₈, where only Q and P₃ of the group
occur. Its role was to force the partial contact. Each placement argument
uses the side facing the specified neighbor, so neither hand offers
an additional choice.

## The partition and periods

A pentagon cannot be assigned to two different heptagons. Its only r
side has been matched in full to one heptagon. Conversely the A of
every pentagon must meet C or E by the two lists. On any Q, C at
v₁₅ has both A corners already supplied by P₁ and P₄. The two E
corners at v₄ and v₈ have their A corners supplied by P₂ and P₃,
respectively. No room remains for any further A at any of them.
This accounts for every pentagon. The same argument excludes omitting
Q, and C excludes omitting P.

Consequently every tiling partitions into the five-piece copies of H.
The groups can be read directly by joining each Q to the pentagons
across its four r sides. This rule commutes with every translation.
A nonzero translation period would preserve the recovered H tiling,
contradicting the source theorem.

## Finite checks

The proof uses only the listed geometry, angle sums and elementary
contact arguments besides the imported Hat results. The exploratory
search which suggested the dissection is outside the proof. A direct
standard-library Python check of the fixed data is provided, using
integers with no sampling, solver or search limit. It includes all
multisets of two through five letters from the eight named angles.
Append `--write` to replace the coordinate record.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/switch-heptagon.py
