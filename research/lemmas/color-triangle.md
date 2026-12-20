# Two different surviving corners of equilateral triangles

19 December 2026. [Independent review](../reviews/color-triangle.md) passed.

## Statement

Take two convex polygons with three selected native sides each, labeled
0,1,2. In each polygon their directed headings in cyclic order are
120° apart. Thus the polygon lies inside the equilateral triangle of
the three supports. Call a gap *sharp* if the corresponding two
selected sides are consecutive native sides, meeting at 60°. Suppose
each polygon has exactly one sharp gap and these are different label
pairs, say 01 and 02.

Assume a plane tiling exists with selected sides matched whole to
their own labels, species arbitrary. Then the unmarked pair has a
tiling with a nonzero translation. There are no hypotheses about
unselected contacts. In particular corresponding selected lengths can
agree across species, every slot can exchange species and both hands
are available.

The two different gaps matter here. The argument does not require
a bound on the number of unselected sides in either remaining gap.

## The array and the paths

After taking a translation limit, the graph of tile centroids with
edges via selected midpoints has the combinatorics of the dual of the equilateral triangle array.
Here are details. Every component is infinite since the three outgoing
selected unit tangents in counterclockwise traversal sum to zero and
oppose across each match. Indeed a finite component would give a
piecewise affine map taking these increments on selected edges and
zero elsewhere, constant outside the component, with positive signed
area on every component tile. To see this, integrate on the planar
tiling subdivided at native vertices. All boundaries close and the
plane is simply connected. Extend linearly by triangulation using an
interior point in each tile. Each component tile maps its boundary
around a unit equilateral triangle positively, contradicting zero
signed area on a large enclosing boundary by cancellation.

In fact the graph is connected by the [component argument](heading-contact-connectivity.md#connectivity):
use the same unit increments on each component separately. Its
hypotheses hold on both species since the three increments close,
the area is the same positive constant, and the lengths and tile
models range over finite sets. Alternatively the following face
argument only needs infinitude of the components. Each face walk
following the next spoke in cyclic order has consistently advancing
directed side headings in steps of 60° in the auxiliary equilateral
array. To ensure closure, apply the
[finite-square count](three-nonparallel.md#obtaining-a-plane-of-triangles)
to the trivalent graph with the unit increments above. The proof
uses only infinitude of components, bounded geometry and the common
triangle. It gives a translation limit with every walk closing after
six steps. The connectivity argument and the same development then
give a regular triangular array with one polygon per triangle. Each
edge bears a label in common and every triangle is rainbow. The hand
is determined by the order of its labels.

As in [physical reassembly](heading-array-realization.md), every
six-sector face is a disk filled by the corresponding polygon sectors.
Only the cyclic orders and whole matches are needed there, including
for the converse. Any new array using only observed oriented six-sector
lists can be realized, and an oriented translation of that array gives
a translation in the physical plane. In particular the row hypothesis
of that article is unnecessary here. The same disks glue since each
shared pair of sectors is determined by the two indexed tiles on that
edge, and the completeness and development arguments are unchanged.

In a face consider the six endpoints of the selected half-sides from
their matched midpoints toward the gaps. The six gap arcs connecting
these endpoints in order, possibly constant, trace a tree. Indeed
their union is connected by this traversal. A simple cycle cannot
enclose any tile interior since each sector interior is connected
to the face boundary without crossing the arcs. Every open region
inside a cycle would contain a sector interior point, a contradiction.
Subdivide the finite union at all endpoints and corners. Each open
tree edge is traced twice oppositely by different sectors, since it
lies in the interior of the disk.

Each leaf needs at least one constant arc. Otherwise the traversal
reverses immediately either within one simple arc, or between two
consecutive sectors which already share a selected side. The latter
is impossible since two convex tiles with disjoint interiors cannot
share noncollinear segments, and selected sides are maximal. A
singleton tree has all six gaps sharp. Thus **every face needs at
least two sharp gaps**, even without the hypotheses on their number
or labels per tile.

With just one sharp per triangle the mean number per vertex is two,
up to boundary error. Take a further array limit with exactly two
everywhere. Indeed a box of side N has only O(N) exceptional vertices
by counting sharp incidences, so arbitrarily large clean disks exist,
and the alphabet is finite. Each observed list remains valid. The tree
is now a nontrivial path with one sharp gap at each end. The other
four arcs trace its two banks without backtracking. The sharp gaps
cannot be consecutive since then they map to the same point.

## Zero edges

Write S for a triangle's other sharp label (1 or 2), and R for
the remaining nonzero label. Write P for its arc between 0 and R,
Q for the arc between 1 and 2. Both have positive length. Each edge
labeled 0 has exactly one sharp at each endpoint since both incident
triangles have a sharp there or at the other endpoint, and these
cannot coincide. Hence each vertex has exactly two 0 rays. Give a
0 edge sign + if the sharp follows its ray immediately counterclockwise,
and − otherwise. This sign is identical at both ends since the sharps
are in the two different triangles. Given the labels and signs, each
triangle's species is recovered from its sharp label S.

The two 0 rays are opposite or at separation 120°. Call the latter
a turn. At a turn the whole line bisecting the smaller angle consists
of turns pointing the same way. Indeed the adjacent triangles on
the forward bisector edge already use the two 0 rays, leaving three
consecutive nonzero rays at its far endpoint. The remaining three
must contain two nonadjacent 0 rays, forcing the same turn. The two
triangles on the backward edge need their 0 edges opposite the
original vertex, again forcing that turn one step back. All such
lines are parallel since nonparallel lattice lines intersect at a
lattice vertex. Between successive lattice lines parallel to these
seams the 0 edges therefore all have the same lean. Start at one
turn line and propagate, since at every nonturn line the incoming
0 edges continue straight through all vertices. If there are no
turns the 0 edges are all parallel by the same intersection argument.

With turns, number the 0 chains by j increasing along the seam
direction, tracing the chains across seams without changing j. The
nonzero label h_j on a seam edge joining chains j and j+1 does not
depend on the seam. The quadrilateral between them in one strip has
0 on both lateral edges and a common nonzero diagonal, so the two
bases have the same remaining label. Thus a strip of triangles is
specified by its lean, the common h sequence and the sequence of
signs along its 0 edges.

## The two kinds of sign change

At an opposite-ray vertex number rays 0 through 5 in counterclockwise
order with 0 edges on rays 0 and 3. Wedge r follows ray r. Equal signs
give opposite sharps, and banks of the form PQ versus QP (ignoring
direction). Opposite signs give, up to rotation, sharps in wedges
0 and 2. Then Q in wedge 1 faces P,Q,P in wedges 3,4,5. Those two P
arcs come from different species since their R labels are rays 4 and
5. In particular if this ever happens, naming the longer Q species B
and the other A gives the arclength identity

    q_B = p_A + q_A + p_B.

Lowercase letters denote arc lengths. Also **both P arcs are
straight**. Each arc on the three-arc bank lies opposite a subarc
of the single tile on the other bank and hence lies in its common
supporting line with that tile.

At a turn number rays so that rays 0 and 2 are the two 0 edges.
The default placement has sharps in wedges 5 and 2, outside the
smaller angle. It gives PP versus QQ. Both sharps inside are
impossible by consecutiveness. The exception of one inside gives
P versus PQQ, with the single P in the smaller angle. The latter
P must be bent. At each end its native angle plus that of the
other nonsharp arc there plus 60° is 360°, so each of its two
angles exceeds 120°. Indeed exactly these three sectors reach a
path endpoint. A straight P would have angle sum 240° by the
120° turn between selected headings. Thus exceptional turns and
opposite-ray sign changes cannot occur in the same array.

## Repetition with turns

If there are only finitely many turn lines, take an array translation
limit free of turns and use the next section. Otherwise if every turn
is default, infinitely many entire adjacent strips agree after aligning
the chains j. Their signs there are prescribed and their h sequence
is common. A repeated strip gives a periodic array by repeating the
finite stack between the two occurrences. Every six-sector list lies
in two consecutive strips and is retained at the join. The offset
between occurrences is a translation in the lattice since each lean
adds the same displacement on all chains.

It remains to consider exceptional turns. Now signs are unchanged
along every chain between turns. At a turn vertex set x_j=1 for the
exception and 0 for the default. We prove that in the forward
direction of a turn line the next bit is determined by the previous
one, the h sequence and the models. For this paragraph index j in
that forward direction, reversing the sequence if necessary.

Let h be the forward edge label, k the backward label. Use superscripts
on p and q here to denote the species by its **R** label. Write
h' for the other nonzero label and likewise for k. The two Q arcs
in wedges 3 and 4 have total length

    (2−x_{j−1}) q^k + x_{j−1} q^{k'}.

Indeed these triangles have 0 edges on the preceding chain. A sharp
at the preceding vertex in the smaller angle gives S=k, hence R=k'.
For a sharp outside that angle the triangle making the Q arc instead
has its sharp at the far end of its 0 edge, giving R=k.

For the default the required total is 2p^h. For an exception the
single P has R=h. The opposing P has R=k', since it is in wedge
3's or 4's neighboring wedge on the outside of the smaller angle,
and rays 3 and 5 both have label k'. Thus the required total is
p^h−p^{k'}. These two possibilities are distinct by positivity.
This proves the claimed determinism. It allows at most two whole
bit sequences per direction of turn. Indeed if three differed,
one could choose a position before all three pairwise differences,
where two would agree and therefore have identical futures.

On each turn line adjacent strip signs are opposite at a default
and identical at an exception, by the definition of the sign.
Consequently all row sign sequences differ from one fixed sequence
by products of finitely many fixed sign sequences, at most two for
each direction of turn. Such products take only finitely many
values by commutativity and squaring to the identity. Lean also
takes only two values, so again an entire strip repeats.

## Straight chains

Take the 0 edges horizontal and use lattice coordinates i,j with
basis directions 0°,60°. Let z(i,j) be the sign on the edge from
(i,j) to (i+1,j). In strip j the edges of direction 60° all have
one nonzero label h_j and those of direction 120° the other, by
propagation through the triangles. If signs never change along
horizontal chains the array is already periodic.

Otherwise the above length identity holds. At every vertex with
equal signs the two Q arcs must be from the same species, since
q_B−q_A exceeds the absolute difference of any two P lengths.
Encode S of species B by +1 and S of A by −1, using the same
encoding for h. At a vertex (i,j) the Q triangles above and below
have respective species signs

    h_j z(i−1,j+1),     h_{j−1} z(i,j−1).

For example the upper one has horizontal base from (i−1,j+1) to
(i,j+1). For positive z its sharp is on the right, with S=h_j.
The lower one has positive z giving its sharp on the left with
S=h_{j−1}. When z(i,j)=+1 and z(i−1,j)=−1 the upper Q is alone
on its bank and is B, the lower A. Reversing the signs reverses
this assignment. Together with the equal-sign case this yields

    z(i,j)−z(i−1,j) = h_j z(i−1,j+1)−h_{j−1} z(i,j−1).

Choose signs H_0=1 and H_{j+1}=h_j H_j. Then Z(i,j)=H_j z(i,j)
satisfies

    Z(i,j)+Z(i,j−1) = Z(i−1,j)+Z(i−1,j+1).

Thus the left side depends only on i+j. If ever nonzero, both
summands are constant along that diagonal, and propagating in
both directions shows Z(i,j)=f(i+j). If always zero we have
Z(i,j)=(−1)^j f(i). In either case f is a binary sequence.
Replace it by a periodic sequence whose length-five factors all
occur in f. Such a sequence follows by repeating a segment of the
overlap walk of length-four factors between equal states. Each
vertex list uses only z at the four positions in the equation
and the two adjacent h labels. Hence it is retained somewhere
in the original row by a horizontal shift matching the factor.
The resulting array has a horizontal period. Physical reassembly
finishes the proof.

## Boundary

No computational evidence is needed. The tree bound also excludes
a selected array with at most one sharp per tile and a uniformly
present species having none. It leaves the case of the same single
sharp gap on both species and cases involving two or more sharp
gaps per tile. Unrestricted contacts are not claimed to supply
the matching hypothesis.
