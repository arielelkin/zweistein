# How the tiling explorer grows

The [browser generator](infinite-hat.js) starts with the same 1,156 Hat
parents as the [saved window](../certificates/heptagon-window.json).
When the view moves farther out, the generator finds a larger patch that
contains the previous one in exactly the same place. It descends the
hierarchy only where a group can intersect the screen. There is no
repeated unit cell. Returning to the same camera and settings recovers
the same tiles, independent of the route.

The four metatiles H, T, P, F are those of Smith, Myers, Kaplan and
Goodman-Strauss, [*An aperiodic monotile*](https://arxiv.org/abs/2303.10798).
The [reference calculation](source-decoration-hat-patch.py) follows
[Kaplan's viewer](https://github.com/isohedral/hatviz) in exact arithmetic.
The five convex pieces inside each parent use
[Bayly's dissection](https://doi.org/10.5281/zenodo.23845916).
For the parameters, the two unmarked shapes and the proof covering
every tiling, see [the manuscript](../proofs/zweistein.md). This page
describes the implementation of one example. The theorem is independent
of the drawing.

## Changing the geometry

Let x be the cut position, c the offset, and b the second side length.
Then √3 b = 1/2 + x + c. The outer shape depends only on b.
For the drawing, w = b/√3. A step is stored as four integers representing
the vector

    (i, j, p, q) ↦ ((i+w p)/2, √3 (j+w q)/2).

The first two entries accumulate steps of length one and the other
two accumulate steps of length b. A 60° rotation takes each pair
(u,v) to ((u−3v)/2,(u+v)/2). Reflection across the horizontal axis
negates each second coordinate. The original Hat is w = 1.
The generator keeps these integers until projecting a position into
the selected geometry. The initial reference point of a parent is
vertex 0 in the paper.

The camera follows the large-scale change of shape while a slider
moves. In complex coordinates E = i + √3 j ı and O = p + √3 q ı,
where ı denotes the imaginary unit, the expanding eigenspace of the
matrix below has O/E = (3−√15 ı)/4. Changing w replaces the projection
E+w O by E+w′ O. The ratio of the two projections on that eigenspace
gives the scale and turn used for the camera. Individual tile vertices
still follow the exact dissection.

## Recognizing the pieces

Congruence gives every pentagon one color, including reflected copies,
and every heptagon another. The small diagrams use the same scale.
The angles listed under the two drawings follow the cyclic order of
P₂ and Q in the paper. Moving the split x changes the lengths while
the offset c alone controls t and hence all twelve angles.
At c close to 1/2, t approaches 60°. The heptagon's angles C = 300°−2t
and both E = 240°−t approach 180°. Exactly at the excluded endpoint
the three corresponding corners would flatten, leaving a parallelogram.
At the other end, F = 2t approaches 180°. The optional corner markers show
where the slight bends remain in the displayed heptagon. At x = 0.99
and c = 0.49 the three nearly straight angles are about 179.00°,
179.50° and 179.50°. The side between corners 5 and 6 has length 0.01.
The numbered schematic exaggerates the bends and the short edge.
The tiling itself always uses the selected geometry.

The [other six color modes](hat-colors.js) follow properties of the
actual pieces and the chosen substitution. The choice of palette
changes the colors in any of these views and preserves the grouping.

* **Position in Hat** follows P₁ through P₄ and Q in Figure 1 of
  the paper. These are five positions filled by two shapes.
* **Handedness** compares each piece with the reference pentagon
  P₂ or the reference heptagon Q. Within a direct parent, P₄ alone
  is reflected. Reflecting the parent reverses all five hands.
* **Unit edge** groups parallel sides of length 1. In piece order
  the unit sides are 1–2, 6–7, 10–11, 11–12 and 3–4. Their undirected
  angles before transforming the parent are 120°, 120°, 60°, 0° and 60°.
* **Metatiles** identifies the type H, T, P or F containing each Hat
  at level zero. These clusters contain 4, 1, 2 and 2 Hats respectively.
* **Larger metatiles** uses the type two levels higher. Here H, T, P
  and F contain 169, 25, 96 and 112 Hats. Zoom out to see these groups.
  Adjacent groups of the same type share a color.
* **Long strips** follows rows of at least 16 heptagons. Each Hat around
  one of those heptagons takes the color of the row’s direction.

The browser requests two extra entries on each placement record when it
needs the metatile types. Both are taken from the ancestry of that very
Hat during traversal. A camera move or change of geometry preserves them.
The letters P and F for metatiles are separate from the pentagon and
angle names in the paper.

## Following a strip

A long row of heptagons stands out in the two-color drawing. To trace
it, find the Hat enclosing each heptagon. The 120° corner at vertex
3 of one Hat fits the 240° notch at vertex 11 of the next. We follow only these two
indexed vertices. At a join the two angles use the entire 360°, so
the resulting chains cannot branch.

For a Hat with rotation k sixth-turns and reflection flag m, use
the frame rotated by k + 2m − 1 sixth-turns. In that frame a direct
Hat has rotation 1 and a reflected Hat has rotation 5. The two sides
at vertex 3 and the two at vertex 11 point along the same pair of
rays, at 120° and 240° in that frame. Thus consecutive Hats share the
same frame even if one is reflected. With sign a = 1 for a direct
Hat and −1 for a reflection, the four-coordinate offsets of 11 and 3
from vertex 0 are

    vertex 11    (1, a, −3, a)
    vertex  3    (4, 2a, 0, −2a).

Match the full four integers, before projection. Each link advances
i and p by 3. Its horizontal advance in that frame is 3(1+w)/2,
and its vertical component can vary with the two hands. The rows
can tilt and bend slightly. Opposite directions share a color.
These rows need not repeat periodically.

The minimum of 16 is a display choice. Complete runs of 1, 5, 16, 45
and 121 Hats occur in the sample windows. The shorter runs stay pale
to bring out the long ones. A step moves vertex 0 by less than 4
units for all the slider settings. The generator expands each side
of the queried box by 60 units, enough to see 15 links in either
direction, then trims the padding. This keeps the color of a row
stable even when only one member is on screen.

## Placing the children

At level zero the four metatiles contain 4, 1, 2 and 2 actual Hats,
respectively. Anchor each metatile at its first Hat, except that P and
F above level zero take their second child as anchor. A child record
contains its orientation in sixth-turns, whether it is reflected, its
type and a displacement in the four coordinates above. The first
four levels are stored explicitly. From level 2 onward the child types
and rotations are stable. Let R be the child's rotation and a =
(3,1,−3,−1). For a displacement dₙ at level n, put zₙ = dₙ + Ra − a.
The level update is zₙ₊₁ = M zₙ with

    M = 1/6  [  9   9   0  −12 ]
             [ −3   9   4    0 ]
             [  0  18   9   −9 ]
             [ −6   0   3    9 ].

The identity M² = 3M − I gives the equivalent integer rule used in
the browser, dₙ₊₁ = 3dₙ − dₙ₋₁ + Ra − a, for n ≥ 3.

The [exact check](infinite-hat.py) reads the seed tables. At every
level the offsets projected at w = 1 agree with the reference
substitution in each child's chosen frame. For each of the four
metatiles at that level the checker also finds a spanning tree among
the children using shared actual Hat vertices, including the midpoint
of the long side. It searches pairs of subtrees, skipping separated
bounding boxes. At a successful contact the two expressions for the
vertex agree in **all four** integer coordinates, hence for every w.
These connections fix the relative translations once the anchor and
orientations are given. This verifies the geometry without expanding
a high-level patch into all its individual Hats.

## Avoiding an outer edge

In the saved level 3 H patch the anchor has rotation 4. Each subsequent
enlargement makes the previous H the third H child, undoing the child's
rotation and translation. Let g = (3+√5)/2. A query with largest
absolute coordinate D uses a level n ≥ 5 with D ≤ gⁿ/32. The central
area is well inside the chosen patch.

The check for this last property is finite. For levels 5 through 34
it checks an even larger central box using the integer upper bound
gⁿ + g⁻ⁿ for gⁿ. For every block meeting that box it tracks nearby
blocks at the same level. A child can be paired with a sibling or with
a child of a nearby block. A cache stores equivalent neighborhoods.
At the bottom it checks the fourteen directed Hat steps for reversed
mates, including all four coordinates. A block with all steps paired
has no exposed edge. Otherwise the checker descends again into those
parts where an exposed edge could matter. The enclosing rectangles
use both endpoint values w = 1/6 and w = 2/3, since each vertex depends
affinely on w. The root contains vertex 0 at the origin and no exposed
step reaches the central box. Consequently the patch covers it. The
substitution and the change-of-ratio theorem supply interior disjointness.

The construction permits continued enlargement. In the browser, floating
point limits camera precision. URL centers are accepted up to 2⁴⁰ units
on either axis. The generator rejects a viewport extending past 2⁴¹.
There is no wrapping at those limits. The discrete sliders avoid b = 1.
The final positions and pixels are floating-point approximations.

## Replay

Run from the repository root with assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/infinite-hat.py
    mise exec -- conda run --no-capture-output -n arisearch node research/reviews/infinite-hat.cjs
    mise exec -- conda run --no-capture-output -n arisearch node research/reviews/hat-colors.cjs
    mise exec -- conda run --no-capture-output -n arisearch node research/reviews/hat-strips.cjs

The exact calculation checks 35 levels with 617 contacts in the spanning
trees, bounds intermediate integers below 2⁵³ and checks 7,059 local
neighborhoods. The [independent numerical tests](../reviews/infinite-hat.cjs)
check 145 views with 15,670 parent appearances and all 1,156 stored poses,
including changes of scale, returns to earlier views and distant pans.
The latter tests sample browser behavior. They make no mathematical
claim beyond those checks.

The stored patch's child order independently recovers both metatile
types at all 1,156 placements. The [color checks](../reviews/hat-colors.cjs)
derive the edge orientations and hands from the vertex data and test
all seven views across five palettes. The [strip checks](../reviews/hat-strips.cjs)
rebuild the chains from the projected corners of the parent polygons
in larger windows and compare 8,058 strip assignments.
