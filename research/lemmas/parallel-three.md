# Three matched sides including a parallel pair

19 December 2026. [Independent review](../reviews/parallel-three.md) passed.
Analytic. No computational evidence or priority claim.

Let a finite family of genuine compact convex polygons of positive area
tile the plane by arbitrary isometries. Index the placements of one
species A occurring within bounded distance of every point. Choose
three distinct sides b,t,p of A with b and t parallel. Suppose every
positive-length contact on each of the three sides meets that same
indexed side of another A. Then the family has a tiling with a
nonzero translation, hence a doubly periodic tiling by the
[one-period theorem](unrestricted-one-to-two-periods.md). All other
contacts are free.

## Ordered chains

Suppose there is no periodic alternative. As in the
[overhang proof](private-triple-heading-overhang.md), take an
invariant probability law on the indexed translation orbit closure.
The bounded-distance and indexed contact hypotheses persist.
By [straight-run purification](straight-run-purification.md) almost
surely every run is finite. Thus every selected match is whole by
the equal-length bank argument in the overhang proof. No heading
hypothesis enters those steps.

Use length units in which the distance between b,t is one. Choose
native axes so their midpoints are (0,0),(d,1) and the midpoint
(a,h) of p is on the right boundary. Thus 0<h<1, and the outward
normal at p has positive horizontal component. In every A join
the b,t midpoints by a segment, and its center to the p midpoint
by a spoke. These segments form disjoint simple proper **chains**
using b,t, linked by **connectors** consisting of pairs of p
spokes. Indeed along a chain the b,t lines remain parallel and
monotone in either traversal. Each tile fills one unit of height
between consecutive lines. In positively oriented axes with these
lines horizontal, call one traversal upward. The chain is a graph
x=f(y) with slopes ±d. A connector joins distinct chains because
its midpoint is strictly between the two levels of each incident
tile. Interiors of segments and spokes lie in tile interiors apart
from their intended meetings, by convexity and the use of distinct
side midpoints. Call the two sides of the chain its banks.

We may assume each nonempty bank of each chain connects to a
single other chain throughout, with connectors unbounded in both
directions. Here an empty bank has no connectors. We justify the
assertion by two counts in the invariant law.

* The number of chain fragments obtained by keeping A tiles with
  centroids in a square of side R, and only the b,t links between
  retained tiles, is O(R+1). Every fragment has an exit in a bounded
  collar of the square and we have uniform area packing. A first
  or last connector of a bank, if any, can thus occur on only
  O(R+1) tiles in the square, with at most four charges per chain.
* Draw also all connectors between retained tiles. Contract each
  fragment to one vertex, keeping the planar cyclic order. This
  gives a loopless finite planar multigraph. In each nontrivial
  connected component separately, the total number of corners of
  faces of length at least three is at most 6V, for V vertices.
  Indeed the sum of face lengths minus twice the number of faces
  is 2V−4 by Euler's formula, face lengths are at least two, and
  k ≤ 3(k−2) for k ≥ 3. Two consecutive connectors on one bank
  in a fragment appear consecutively in cyclic order there, by
  following the boundary of a thin neighborhood of the chain
  segment. If their targets are different chains, the intervening
  corner cannot belong to a digon. Consequently for any fixed m
  there are O(R+1) changes of target chain at successive bank
  connectors at most m tiles apart, with the first in the square.
  For this count enlarge the square by a fixed collar depending
  on m so both connectors and all intervening tiles are retained.

For each count translation invariance gives zero expected charges
in a unit square by averaging over integer translates. These tests
are measurable, since tiles admit Borel enumeration by centroid
and frame, chain membership is tested by finite paths and the
absence of further connectors is a countable test. Taking the
countable union over squares and m proves the assertion. Fix one
such realization.

A chain separates the plane. All connectors between any two
chains occur on a single bank of each, since one chain lies
entirely on one side of the other. Orient the first chain upward
with the second on its right, and the second upward in its own
axes with the first on its left. The connectors then give an
order-preserving bijection between the two nonempty bank lists.
In fact two connectors and the intervening arcs on both chains
make a simple Jordan circuit. The continuation rays have to be
outside since they go to infinity without crossing the circuit.
Thus the bounded side faces the connectors on each chain, as
seen locally at their ends. Traversing the first arc upward
traverses the second downward around this circuit.

## Equal spacings

In these separate oriented coordinate frames let n = +1 on a
tile with b below t and −1 otherwise. It alternates along each
chain by the indexed matches. Write s = +1 if p points to the
right bank and −1 if to the left. The native coordinate map of
a tile has linear part diag(s,n) in its chain's axes, and its
upward step has horizontal displacement snd.

Take two consecutive connectors from the first to the second
chain. Let m be the difference of the tile indices on the first
chain, and n the sign of the starting tile there. In the first
axes the displacement between connector midpoints is

    D(n,m) = (2nd,m)                    for m even,
             (0,m+n(1−2h))              for m odd.

Indeed the m−1 intervening tiles have s = −1 and alternating n.
For n = +1 the first p to upper midpoint step is (d−a,1−h),
and for n = −1 it is (−a,h). The final lower midpoint to p step
is (a,h) or (a−d,1−h) according as the final sign is +1 or −1.
Adding gives the formula. In the second axes the displacement
is J D(n',m') with J = diag(−1,1) and the corresponding primed
data.

At any connector the two indexed placements differ by either a
half-turn about its midpoint or a reflection in p. Write U,V for
the oriented orthogonal frames taking the first and second axes
to physical axes. At the starting connector these two possibilities
give respectively

    V = U,        n' = −n,
    V = Q U J,    n' = n,

where Q is the linear reflection parallel to the physical p.
This follows by comparing the two tile matrices U diag(1,n)
and V diag(−1,n') and their determinants.

If successive matches have different types, then V = U from the
half-turn and m,m' have opposite parity from the signs at the
two ends. Equal vertical displacements would require an odd
integer to equal ±(1−2h), which is impossible. Thus a bank pair
has just one type throughout, and m,m' have equal parity.

For half-turns, equality of vertical displacements gives m = m'
in the even case. In the odd case m−m' is even with absolute
value at most 2|1−2h| < 2, so again m = m'. For reflections,
equality of norms gives m = m' since n' = n and the norm of
D(n,m) increases strictly on each parity for positive m.
Furthermore in the reflection case

    U D(n,m) = V J D(n,m) = Q U D(n,m),

so the displacement is parallel to p. If p is oblique to the
chain vertical, this forces every m even, hence the starting
n is the same at every connector of that bank. The direction
of p is then fixed, and the slope 2nd/m forces d nonzero and
m constant. Thus the chain's bank sequence is periodic. If p
is vertical, V = U by the reflection formula.

## Replication

For each adjacent pair index the two chains by integers upward,
aligning a pair of connected tiles at index zero. Equal spacings
and unboundedness in both directions show that the entire set
of right-bank indices on the first equals the set of left-bank
indices on the second. The s sequences are complements. In
particular, if some chain uses both banks, continue to the
right indefinitely through chains using both banks, with
consistent orientations and index alignment. Each new chain is
on the far side of the previous one by separation, so all are
distinct.

If none of these links is an oblique reflection, all frames U
are equal. There are only two aligned s sequences and two choices
of n at index zero. These data determine every indexed placement
in the chain up to translation by matching consecutive b,t
midpoints. Hence two distinct chains are translates.

If some link is an oblique reflection, all these chains have
periodic s sequences by complementation, with common period
after doubling to include n. Each chain is therefore a periodic
polygonal path within bounded distance of the axis of its
translation, going to opposite ends of that axis. Disjoint paths
of this form have parallel axes, since otherwise one would cross
the other. Only finitely many oriented frames U are possible,
since each sequence determines its nonzero displacement over a
period in its own frame. Again two distinct chains are translates.
Finally if every chain uses only one bank, all s sequences are
constant and the same periodic-path argument applies. There are
infinitely many such chains since finitely many periodic paths
in bounded-width strips cannot give the bounded-distance
hypothesis for A.

Use the two translated chains, including their incident chain
tiles, as cuts. In common chain coordinates they are graphs
x=f(y) and x=g(y), ordered say f<g. The gap is uniformly positive.
Indeed each point on the first chain has a uniformly sized open
disk inside the union of its tiles. This follows by compactness
of a single segment with its two neighboring tiles, with finitely
many relative placements and interior passage at both whole
midpoints. A distinct chain cannot enter this open region.
Translating the region between the graphs repeatedly by the
translation taking the first to the second now covers the plane
with disjoint interiors, since at each height the successive
gaps have the same uniform lower bound. Keep the clipped tiling
and its translates. The cut tiles rejoin exactly as the chain
tiles match by translation, and the cuts meet no other tiles.
This gives a nonzero period, the required contradiction.

The result needs a syndetic indexed species and all three selected
matches in a witness. It neither derives them from side lengths
alone nor requires the original tiling to be periodic.
