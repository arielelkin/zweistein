# A private path of four sides with no adjacent repetition

19 December 2026. [Independent review](../reviews/four-private-path.md) passed.

Use a genuine convex pentagon A and another genuine convex polygon
B, allowing both hands. Suppose they have a whole-edge witness in
which the first four consecutive sides of each indexed A meet only
sides in the same four-slot set of A. Write the four lengths in
order as a,b,c,d, requiring only

    a ≠ b,   b ≠ c,   c ≠ d.

Then the unmarked pair has a doubly periodic tiling. This allows
repetitions away from adjacent positions, including a=d, and
requires no special behavior of the fifth side. In particular it
works when these four lengths are private to A and the remaining
side meets only copies of the fifth side or of B. The [earlier
private-side result](pentagon-rail-palette.md) used matching to
the same index.

Use the [singleton results](../reviews/four-private-path.md#singleton-dependencies)
and assume neither species tiles alone. In fact only the whole-edge
case of [Sugimoto, Theorem 1 and §3](https://arxiv.org/pdf/1602.06372)
is needed to obtain uniform presence. If there are arbitrarily large
disks missing one species, the other has a whole-edge singleton
tiling by compactness, since a whole matching neighbor persists in
the limit of the two placements.
Thus the two species are
[uniformly present](two-type-uniform-density.md), and consecutive A
angles never sum to π.

## Small faces

Draw a graph G on A centroids across the four selected sides, joining
the centroids through the matched midpoint. This is a simple embedded
four-regular graph. Convexity rules out two separate side contacts
with the same neighbor. Each passage along a face at an A uses two
consecutive selected sides in their cyclic order. Its sector is one
of three ordinary corners, or the remaining sector through the fifth
side, called a gap.

Consider a simple closed boundary of length three or four, bounding
an empty face of G on its bounded side. Empty here means no graph
in its interior. Each sector between successive spokes at a boundary
centroid belongs to that face on the indicated side. No other A
sector occurs inside. Indeed the four sectors of each A, from the
centroid to successive selected midpoints along the boundary,
have connected interiors missing G and are incident to their centroid.
Each B meeting the interior in positive area lies wholly inside the
closed face. These finitely many B tiles can have exterior edges
only on the fifth sides in the gaps. A side separating two of the
gap sectors instead of meeting B uses two gaps.

If B occurs there, the boundary of the union of B tiles consists
of at most four full segments. To check this without a disk assumption,
orient every tile boundary counterclockwise and cancel shared sides.
The remaining directed edges balance at each endpoint and have
positive signed area, so at least one cycle remains. They decompose
into simple cycles, each of at least three edges by whole matches
and the absence of duplicate edges. With at most four edges this
gives a single simple triangle or quadrilateral, allowing suppression
of flat vertices. The union fills that polygon by the boundary and
winding count. Every such polygon tiles periodically, including
a concave quadrilateral as in the
[turn constraint proof](species-interface-turns.md). Repeating the
B filling gives a forbidden singleton tiling. Thus every such face
has no B, and all its gaps are paired internally.

A triangular face would therefore have zero or two gaps. Its
three successive edge labels trace a closed three-step walk
using the transitions ab, bc, cd for ordinary corners and da
for gaps, in either direction. With two da steps the remaining
transition would be a loop by parity, impossible. With no gaps
all three transitions are loopless and hence must form a triangle,
using ab, bc and cd once each. The corresponding ordinary corners
meet at one physical point. Following their common endpoints gives
the same point all the way around, and the prescribed sectors are
consecutive at each crossing. They must fill a full angle there.
These three consecutive corners would sum to 2π, contrary to the
adjacent-angle exclusion. This rules out triangular faces.

## Finite and infinite components

No finite component of G is possible. Otherwise take a finite
component without another component inside any of its bounded
faces. This choice is possible by local finiteness, since inside
a bounded face any component is finite. A finite connected simple
four-regular plane graph has a bounded triangular face. Indeed
it has 2V edges and V+2 faces by Euler, and all boundary lengths
are at least three. If all bounded faces had length at least four
their total length alone would exceed 4V. A three-step boundary is
a triangle, contradicting the preceding paragraph.

Now induce a finite graph on A centroids in a square of side R.
Only O(R) vertices lose neighbors by bounded diameter and area
packing. The number of components is O(R), since each must lose
a neighbor. With V vertices there are 2V+O(R) edges and V+O(R)
boundary walks by Euler, counting components separately and one
walk per isolated vertex. Only O(R) walks visit vertices of
reduced degree. A complete walk, meaning all its vertices retain
degree four, has length at least three. A complete walk of length
three or four is a simple cycle, by simplicity and absence of
immediate reversals. Its empty side in its component must be
bounded. If instead the whole component lay on the bounded side,
a vertex losing a neighbor could occur inside that cycle only
within bounded distance of the square frame, since its neighbor
has bounded distance. In this case the cycle itself lies in a
fixed-width frame collar by its bounded diameter. Discard all
such short walks, also O(R) in number. Away from the collar no
other component or omitted vertex can be inside an empty bounded
side of such a walk, since this would give a finite component of
G. Thus the remaining short walks have length four and their
sectors cannot meet B across an edge.

The total length of the walks is 4V+O(R). Since only O(R) walks
can have length below four, the sum of lengths on those of length
at least five is O(R) as well. Hence only O(R) gaps can meet B
across a whole edge, including the frame errors. But mixed contacts
have positive lower density. In each sufficiently large fixed-radius
disk find both species by uniform presence and join interior points
inside a slightly enlarged disk along a path missing all vertices.
Some crossing is mixed. Packing disjoint such disks contradicts
the perimeter bound and finishes the proof.
