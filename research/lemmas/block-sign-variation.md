# A sign variation bound for arbitrary contacts

18 December 2026. **[Independently reviewed](../reviews/block-sign-and-eight-independent.md).**

## Statement

Take a plane tiling by finitely many fixed compact convex polygons of positive
area, with genuine sides. Allow all isometries, all partial contacts and
omission of types. Index each tile by one choice of prototype and isometry.

On each native side slot of each prototype give a real value, of either sign
or zero. A straight boundary run is partitioned on each bank by entire
native sides. Split it at every simultaneous breakpoint of the two banks,
calling the pieces blocks. Require on every **finite** block that the two
lists of values on its banks have the same sum. No vector closure is
required. Any rational-linear function on the joint rational span of the
side lengths supplies such values, by applying it to each length.

For a prototype T, delete all zero slots from its cyclic list. Call T active
if any slot survives. For active T write c(T) for the number of sign changes
on the surviving cycle, counting zero changes for a singleton. Let N(T)
count copies by centroid in a square of side R. Then, uniformly in the square
for R ≥ 1,

    Σ_active T  (c(T) − 4) N(T)  ≤  O(R).                         (1)

In fact the inequality also holds for side values chosen separately per
tile, with the sum taken over individual active occurrences. The constant
uses only the fixed shapes.

## A planar graph on the active incidences

Tile diameters have a common bound D and areas a positive lower bound.
This gives local finiteness by packing. A nontrivial connected component
of the intersection of one line with the union of tile boundaries is a
straight run. On any compact subinterval, away from the finitely many
native vertices, the run is covered by sides on each bank, by plane
coverage and disjoint interiors. The entire native side containing such
a point lies in the same run. Two sides on one bank cannot overlap in
positive length. This proves the claimed partitions including at the
finite ends, which must be simultaneous endpoints. A native side belongs
to exactly one block. Block interiors contain only points internal to a
side on at least one bank. Thus distinct block interiors are disjoint,
even at junctions.

Choose all active tiles with centroids in the square. Make one graph
vertex per chosen tile, one per block containing any nonzero side of a
chosen tile, and one edge per such side from its tile to its block. This
is a finite planar bipartite graph. Indeed, join each tile centroid to
an interior point of each selected side, choosing points distinct and
away from tile vertices of the whole tiling. The open spokes lie in tile
interiors. On each block connect the chosen points by the interval from
first to last, a singleton allowed. These finitely many compact intervals
are contained in the block interiors, hence pairwise disjoint, and meet
the spokes only at their intended points. Contract each interval to one
vertex in this plane drawing. At each tile the incident order is the
original cyclic side order in the plane.

Let t,m,e count the tile vertices, block vertices and graph edges. None of
the vertices are isolated. There are at most O(R) exceptional block vertices
where the block is unbounded or some nonzero side of the block was left out.
Indeed every chosen point lies at distance at most D from the square. A
point on any omitted side lies outside the square or within D of its
boundary, since its tile centroid was outside. So each exceptional block
meets the strip of width D on either side of the square boundary. Each
has a native side meeting that strip, and any such side is on a tile
contained in the enlarged strip of width 2D. Packing and the bounded side
counts give the estimate. Long blocks that leave and reenter need no
bound on how many sides they contain.

## Counting the gaps between consecutive graph edges

At a tile vertex label the incident edge by the sign σ of its nonzero value.
At a block vertex separately assign its two banks signs +1 and −1, and
label the incident edge by σ times its bank sign. Around each vertex
in its plane cyclic order count the changes of its local sign. This gives
c(T) at a tile including a reflected copy. Every nonexceptional block
has at least two changes. In fact its signed nonzero values after bank
multiplication sum to zero and include both signs.

A gap means an ordered pair of consecutive edges in counterclockwise order
at a vertex, allowing a repeated edge at degree one. Call a gap unchanged
when its local signs agree. Label every tile gap by the counterclockwise
angle δ from the first side's outward normal to the second's, taking 2π
at degree one. These angles are positive and total 2π at each tile, by
convexity with genuine sides. Label the block gaps zero.

Trace boundary walks by following each directed edge and then taking the
counterclockwise successor of the arriving edge at its end vertex. Each
gap belongs to exactly one walk. If the graph has h connected components,
the number of walks is

    f = e − t − m + 2h.

This is Euler's formula applied separately to each plane component,
including the outer walk in each and both passages over every bridge.

Consider one walk. Write Δ for its sum of tile gap angles and o for its
number of block gaps joining opposite banks. Each edge carries the outward
normal of the corresponding tile side. Along this walk the normal turns
by δ at tile gaps modulo 2π, by π at opposite-bank gaps and by zero at
other block gaps. Thus Δ + oπ is a multiple of 2π. In particular Δ/π is
a positive integer of the same parity as o.

If the gap comparisons all used the original σ's, the number of changes
on the closed walk would be even. Bank multiplication toggles precisely
the o comparisons at opposite-bank gaps. The walk length is even by
bipartiteness, so the number of **unchanged** gaps on the walk also has
the parity of o. Consequently it is at least

    2 − Δ/π.

Indeed only Δ=π requires any unchanged gap, and then the count is odd.
This argument includes repeated vertices, edges and tiles and does not
assume triangular faces or a simply connected patch of tiles.

Sum over walks. The unchanged gaps number at least 2f−2t, since the total
of the angles is 2πt. Subtract from the 2e gaps to bound all changes by

    2e − 2f + 2t = 4t + 2m − 4h.

The block vertices account for at least 2m−O(R) changes. Subtraction gives
(1). The empty graph satisfies it as well.

## Removing the length span of one species

Let A and B be two shapes. Suppose some tiling has B of positive upper
quadratic count along a sequence of squares with side lengths tending to
infinity. This holds in particular when the pair tiles and A cannot tile
alone. In that case arbitrarily large disks without B would yield an A-only
plane tiling by the [placement compactness argument](unrestricted-one-to-two-periods.md).
Thus B meets every disk of some fixed radius. Packing disjoint enlarged
disks to count B centroids gives a uniform positive lower quadratic count.

Write U for the rational span of A lengths and V for the rational span of
both lists. Then

    dim_Q(V/U) ≤ 5.                                              (2)

Otherwise choose six B slots independent modulo U in cyclic order. Choose
a rational-linear function V/U → ℝ taking alternating +1,−1 on these
slots by extending their classes to a basis. Apply it to all lengths.
All A copies disappear from (1), and every B copy has at least six changes,
since each cyclic interval from one prescribed sign to the next opposite
sign contributes at least one. This contradicts (1).

More generally, if dim_Q(V/U)=5, **no** rational-linear functional on this
quotient produces more than four cyclic changes on B. In particular a
relation among six projected slots of rank five must have alternating weak
signs in cyclic order, up to global reversal of all signs. Indeed, after
multiplying the six coefficients by alternating signs, if the resulting
list has both signs, some choice of six strictly positive magnitudes makes
their weighted sum zero. This realizes the forbidden alternating assignment
since the one relation is the only constraint on the six values.

## An additional joint restriction

Suppose A is a pentagon of length rank at least four, B has positive upper
quadratic count as above, and dim_Q(V/U)=5. Then B has length rank exactly
five. Otherwise choose five B slots giving a quotient basis and adjoin a
sixth B slot independent of them before projection. In cyclic order write
the six lengths as L_i. The one quotient relation has coefficients r_i with

    v = Σ r_i L_i ∈ U,      v ≠ 0.

Choose a rational-linear functional on U with four changes around A and
nonzero value at v. To do so prescribe alternating strict signs on four
independent slots in cyclic order and avoid the proper hyperplane of
functionals killing v inside that nonempty open set. Extend to V so that
the six L_i have strictly alternating signs. This is possible because the
only equation on their values is Σ r_i λ(L_i) = λ(v). Choose which of the
two alternating sign lists to use so at least one nonzero term has the
desired sign. Give the other five values sufficiently small magnitudes
and solve for this term. Then (1) is impossible. This proves the joint
restriction even if some other length slots are zero under λ.

## Scope

The argument is analytic. It needs no enumeration, angle cutoff, bound
on block length, minimum elementary contact size, symmetry restriction,
area identity or assumption that the tile densities converge. It gives
necessary conditions, without producing a periodic assembly for the
remaining pairs. It does not imply a bound on the number of numerical
lengths for arbitrary partial contacts. No novelty claim is made.
