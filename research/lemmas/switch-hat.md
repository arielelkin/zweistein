# A five-piece Hat whose dissection preserves nonperiodicity

20 December 2026. [Independently reviewed](../reviews/switch-review.md).
No priority claim. Atlas IDs `switch-hat` and `switch-h3`.
[Exact geometry](../certificates/switch-hat.json),
[checker](../searches/switch-hat.py),
[large drawing](../searches/switch-drawing.md).

**Theorem.** A particular member of the Hat family splits into two
congruent convex pentagons and three congruent convex hexagons. Dissect
each member of any plane tiling by that parent accordingly, allowing
reflected copies. Every resulting tiling by the two unmarked polygons
has no nonzero translational symmetry. The hexagons also admit a
periodic tiling by themselves. This last fact excludes this pair from
the [aperiodicity objective](../../research-problem.md).

## Geometry

Use the basis 1, exp(iπ/3) of the real plane. The squared length of
(u,v) is u²+uv+v² and a positive determinant gives a left turn.
Here are the vertices.

     i   u   v         i   u   v         i   u   v
     0   0   0         6   7  −2        12   1   2
     1  −1  −1         7   8  −1        13  −1   2
     2   1  −3         8   6   1        14   2  −1
     3   3  −3         9   4   1        15   3   0
     4   5  −3        10   3   3        16   4   0
     5   5  −1        11   1   4

The parent boundary follows 0 through 13 in order and closes to 0.
Index 3 marks the midpoint of the long side. This is Tile(2,√3)
of Smith, Myers, Kaplan and Goodman-Strauss,
[*An aperiodic monotile*, §6](https://arxiv.org/html/2303.10798v3#S6).
Indeed in units of 30° the directions are

    −5  −2  0  0  2  −1  1  4  6  3  5  −4  6  −3.

Even directions have length 2 and odd directions length √3. We use
their Theorem 2.1 and §6, including Theorem 6.1, for existence and the
absence of any translation period of a plane tiling by this parent.
The ratio √3/2 is positive and unequal to one. Changing step lengths
in that correspondence preserves translation symmetry in both directions.
For a translation of a tiling, the corresponding displacement of a
vertex after the length change is constant on adjacent vertices by
the common step vectors, hence constant everywhere. This displacement
cannot be zero since vertices remain distinct.

The pieces in counterclockwise order are

    P₁      0   1   2   3  14
    P₂     13   0  14  15  12
    Q₁      7   8   9  16   5   6
    Q₂     11  12  15  16   9  10
    Q₃      5  16  15  14   3   4.

Each directed edge has every nonincident vertex of its piece strictly
to the left. Pairwise squared distances coincide within each species
up to a cyclic shift. Cancel opposite directed edges of the pieces.
The result is the directed parent boundary. This verifies the dissection
because at a point off the edges the sum of the five winding numbers
equals the winding number of the parent. Every polygon is positively
oriented and simple, so the multiplicity is one inside the parent and
zero outside it. Closedness gives boundary coverage as well.

## Why forgetting the parents cannot create a period

In the dissected tiling, join each pentagon to its neighbor across the
middle edge of the three consecutive edges of length √3. This recovers
the two-pentagon groups, since that edge is 0–14 in both copies.
Join each hexagon across its two unit edges. These are precisely the
internal seams between the three hexagons at 16, so this recovers the
three-hexagon groups. Both operations commute with translations.
These assertions are made for tilings obtained by the dissection.

Form a bipartite graph on these two kinds of groups. A pair is adjacent
if its union is congruent to the parent. The original grouping is a
perfect matching. Degrees are finite by bounded diameter and positive
area. Every perfect matching gives a tiling by parents because the
groups already partition the plane up to boundary contacts.

Suppose a nonzero translation preserves the dissected tiling. It acts
freely on the groups, which are nonempty and bounded. Quotient the
graph by its powers. Take a nonempty finite set X on either side of the
quotient graph and let Y be its set of neighbors. Choose representatives
for X and Y. Each edge from a representative of X ends within some
bounded number L of translates in either direction of a representative
of Y. This common bound exists by finite degree. Match N consecutive
translates of all representatives of X using the original matching.
All N|X| distinct partners fit within (N+2L)|Y| vertices. Sending N to
infinity gives |X| ≤ |Y|.

These inequalities on both sides give a perfect matching of the quotient.
For completeness, on one side enumerate the vertices and take matchings
saturating each finite initial segment by the finite Hall theorem.
A diagonal subsequence stabilizes the choice at each vertex by finite
degree. This gives an injection along edges to the other side. Do the
same in reverse. For the injections f from left to right and g from
right to left, let A consist of left vertices outside the image of g
and all their forward iterates under gf. Match A by f and its complement
by the inverse of g, which gives a bijection along edges. The same
argument applies to finite sides directly. The graph is countable
by local finiteness of the tiling.

For each matched pair in the quotient choose one actual edge above it
and take its full translation orbit. Freeness gives a periodic perfect
matching of the original graph and hence a periodic parent tiling.
This contradicts the parent theorem. Unique recovery of which two groups
go together is unnecessary.

## A periodic alternative using only the hexagons

Repeat Q₁, Q₂, Q₃ as listed above by the lattice with basis

    U = (4,−5),    V = (1,4).

The determinant is 21. Each hexagon has area 7 in units of the original
basis parallelogram. For each of the 18 directed edges, the checker
matches its reversal modulo the lattice, with multiplicity. Indeed a
point p is classified modulo the lattice by det(p,V) and det(U,p)
modulo 21, and we retain the full displacement along each edge.

The locally finite union of these translates has constant covering
multiplicity off edges. Along a generic crossing every entering copy is
balanced by a leaving copy because of the reversed edge matches. A path
between any two points off edges can avoid all endpoints and transverse
intersections of edges. Integrating over a period cell gives average
multiplicity one by the area test. Thus no interiors overlap, and
closedness gives complete coverage. This is the classical Reinhardt H3
pattern, with three alternating angles of 120° each flanked by equal
lengths. The direct repeat check suffices.

## Replay and scope

The standard-library Python check uses integer arithmetic up to
Cartesian drawing export. The domain consists of the five listed
polygons and the indicated lattice, with no search limits or solver.
Append `--write` to replace the certificate.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/switch-hat.py

The initial exploratory search over bent outlines was used to find the
straight example. No exhaustion or negative claim from that search is
needed. The [earlier four-piece cut](../searches/hat-four-pentagon-deformation-gate.md)
has different incidences. The [source boundary](../literature/two-convex-primary-boundary-2026-10-19.md)
includes Sugimoto's five-piece constructions for Tile(1,1), which
use three convex classes under a different reflection convention.

[The three-hexagon obstruction](switch-fit.md) shows that the periodic
escape persists under changes of metric with the specified incidences.
