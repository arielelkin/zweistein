# Two pentagons and the seven-child ear

18 December 2026. Draft with a finite solver check, independent review requested.

Let A and B be genuine convex pentagons, without adjacent supplementary
angles in either one. There is no dissection of λA into seven copies
of A and B of either hand at λ>13/5, including partial contacts.
Consequently a common similarity substitution on two pentagons with
both images nontrivial either has a periodic singleton escape or
requires at least eight children per image and λ²≥8. Indeed the
[six-child exclusion](wheel-pair.md) first gives λ²≥7 by applying
area to the smaller parent. Seven exceeds (13/5)². With seven ruled
out, use the smaller parent again. No periodicity statement follows
for larger images, one-child images or tilings lacking a substitution.

## The unique topology

Take a convex pentagon partitioned into seven genuine convex pentagons,
even of seven arbitrary shapes. Use the seam counts of the
[boundary-defect identity](six-child-topology-substitution-consequences.md)
with F=7. Write b=B+J for active boundary nodes including those at
parent corners, D for the degree excess of interior seams above
three internally and above one on the boundary, and H for straight
incidences. Then

    b+J+2D+H=6,    E=18−b−D

where E counts elementary internal seam edges. There are at least
two active boundary nodes since otherwise one child contains the
whole parent boundary.

Use the simple planar graph of positive-length adjacencies, joining
child interior points through interior points of shared edges. A pair
shares at most one segment by convexity, so the graph has at most E
edges. Let s children meet the parent boundary, even at isolated points,
and m=7−s lie strictly inside. Each interior child has at least five
distinct neighbors by its five genuine sides.

Traverse the parent boundary, listing the children along arcs and,
at each active node, all intermediate children in local sector order.
This gives a closed walk in the graph on the s boundary children.
Its length h is the sum of boundary seam degrees, so

    s ≤ h ≤ b+D ≤ 6.

The induced boundary graph has at least s−1 edges by connectedness.
When h=s≥3 there are at least s edges from the simple cycle itself.
If s=h=2 the two boundary children alone cover the boundary, impossible
with a strictly interior child. In fact a separating line between them
puts the boundary of each half of the parent inside the corresponding
child (the cut endpoints follow by closure when the cut crosses the
interior). Convexity fills both halves. Hence in all cases the sum
of h and the number of boundary-to-boundary edges is at least 2s.

For m≥3 count the interior degrees using at most 3m−6 edges among
interior vertices by planarity. This gives

    5m ≤ 18−2s+3m−6 = 5m−2.

For m=2 the same count gives 10≤18−10+1=9. Thus m=1, s=h=6,
forcing D=J=H=0 and b=6. All shared edges are whole, all internal
junctions trivalent and all six boundary children have one connected
arc apiece. The center has five distinct neighbors. The adjacency
graph has exactly 12 edges, six on its boundary cycle, five spokes
and one additional edge. The spokes cut the cycle into four successive
single-edge paths and one path of length two. The extra edge must
triangulate the remaining quadrilateral, avoiding a sixth spoke.
This joins the two neighbors of the unconnected boundary child,
called the ear. For any boundary child of degree d, the connected
outer arc has 5−d sides and thus 4−d parent corners. The ear has
two, its two neighbors none, and the other three one each.

## Search for a geometric image

Number the parent corners 0,1,2,3,4 in positive order so the ear
contains 0 and 1. The preceding graph gives the following oriented
face lists with boundary 01bc2d3e4fg. Lowercase boundary letters
are flat splits. The six remaining lowercase letters denote
trivalent internal nodes.

    01brg  fgruz  bcvur  c2dwv  e4fzx  d3exw  uvwxz

The [script](../searches/ear_pair.py) tries every starting native
slot and either hand of either species for each face. Slots are
0 to 4 in increasing order for A and 5 to 9 for B. Without loss
choose the first B encountered to read 56789, by indexing B and
choosing its representative hand. There is no restriction on
repetitions or a requirement to use B. Before this normalization
the raw domain is 20⁷. The tests on real variables are as follows.

* Native angles in units π are strictly between 0 and 1 and sum to
  3 per species. Adjacent angles cannot sum to 1. Positive lengths
  are each less than half the corresponding native perimeter.
* At every completed star require the angle sum 2 internally, 1
  at flat splits and the parent angle at an original corner.
  Matched internal edges have equal lengths. Each completed
  parent side has total child side length strictly greater than
  13/5 times the corresponding native A length.

Prune infeasible prefixes only. No closure or common-factor constraint
is required for these necessary conditions. Solver UNKNOWN aborts.
Replay with locked Python and Z3, no explicit limits, timeout or seed.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/ear_pair.py

Completed. Feasible prefixes after each successive face number
9 / 45 / 242 / 1212 / 3068 / 4 / 0. Thus no full assignment survives.
The [output list](../certificates/ear-pair.json) is empty. Exclusions
rely on the exact solver and encoding without separate proof traces.
An earlier run with a different branching order was interrupted
and is discarded.
