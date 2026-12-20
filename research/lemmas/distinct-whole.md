# A repeated length or an unavoidable partial contact

19 December 2026. [Independently reviewed](../reviews/distinct-whole.md). No novelty claim.
Use genuine sides and arbitrary isometries, with no markings.

**Theorem.** If each of two convex polygons has pairwise different
lengths among its own sides and the shapes admit an edge-to-edge
plane tiling, they admit a doubly periodic plane tiling. The two
length sets may intersect arbitrarily.

Consequently any aperiodic pair in the unrestricted problem must
have a repeated length on at least one tile, or require partial
contacts in every plane tiling. This is a necessary disjunction,
not an exclusion of either possibility.

## Reduction to a pentagon

Triangles and quadrilaterals already tile periodically. Otherwise
both side counts are at least five. A whole-edge vertex has degree
at least three. In a square of side R count tiles by centroid and
vertices in the square. Sides and corners incident in a fixed-width
boundary band cost O(R) by area and packing. Summing angles gives
2V = S − 2F + O(R) for V vertices, F tiles and S the sum of side
counts. Since 3V ≤ S + O(R), the mean side count is at most six
in the limit. The two-hexagon case follows from the
[reviewed hexagon theorem](hexagon-six-distinct-unrestricted-periodic-escape-2026-10-15.md).
A species with more than six sides cannot occur with positive
limiting frequency alongside one with at least six. A zero-frequency
limit gives a singleton whole-edge tiling by recentering at arbitrarily
large disks avoiding the sparse species. A hexagon with distinct
lengths cannot have such a tiling: almost all vertices must be
trivalent and a cycle of six side names has no triangle. The same
obstruction works for a pentagon since there are at least F−O(R)
trivalent vertices. Thus when a pentagon occurs alongside a partner
of at least five sides both types are present with positive lower
density, also in whole-edge limits. Compactness here follows by
anchoring a tile and taking a diagonal limit, as a bounded disk has
boundedly many tiles and each whole-side step has finitely many
placements.

Use the [two-pentagon theorem](pentagons-distinct-whole.md)
if both have five sides. Its appeal to a singleton classification
can also be avoided in this application. The whole-edge limits
retain both species as above. Whenever an argument there uses
supplementary consecutive angles to contradict singleton
nontileability, take the indicated periodic singleton directly.
Alternatively keep that theorem's cited classification.

Let P now be a pentagon with side names 0,1,2,3,4 in order and Q
an n-gon with n ≥ 6. Names identify equal lengths in the union.
A selection X consists of two nonconsecutive sides on each polygon,
with each shared name selected on both or neither. Call the other
sides Y.

## All selections at once

At a vertex no consecutive rays are X, hence at least two rays
are Y. Their total number over vertices is S−2F+O(R), by counting
endpoints of Y sides and dividing by two. Thus the excess over
two per vertex is O(R). There are finitely many selections, so
we can take a whole-edge limit with exactly two Y rays at every
vertex for **every** selection. Indeed bounded neighborhoods of
the union of the exceptions cost O(R) for any fixed neighborhood
radius. Every star is now a triple or a quadruple as soon as one
selection exists.

For n ≥ 8 such a selection exists. If at most two names are
shared, select two nonconsecutive private sides on each. With
three or four shared names, choose one private side on P and a
nonconsecutive shared side, possible since at most one other P
side is private. On Q the selected shared side has at least one
nonconsecutive private side available. With five shared names,
some two nonconsecutive on P are nonconsecutive on Q. Otherwise
the five diagonals of the name cycle on P would form a complete
cycle of adjacency on Q, impossible since n>5.

On Q the two Y chains together have n−2 sides, so at least n−6
of these sides lie strictly inside their chain. At each end of
such a side Q supplies a corner between two Y rays. Its neighbor
must have X on both flanks of the matched side, since two native
corners cannot make a full vertex and there are exactly two Y
rays. Another Q would have to use the same indexed side with Y
flanks. Hence P must supply the neighbor. But P has only one
side flanked by X and Q has at least two different lengths
requiring it. This excludes n ≥ 8.

## Six and seven sides

[Exact check](../searches/pentagon_high_partner.py) and
[transcript](../certificates/pentagon-high-partner.txt).
Locked standard Python, no solver, seed or resource cutoff.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_high_partner.py

Choose any subset of Q positions and inject them into the five P
names. Unshared positions have individual private names 5+i with
i the zero-based Q position. Identify rotations and reversals of
either cycle, preserving species. There are 4051 and 9276 injections
before identification, counting also the empty ones. Check that
every representative admits an X selection.

A state is an indexed corner and a sign. Corner i lies between the
previous edge and edge i within its species. Traversing the sectors
at a vertex, + goes from the previous name to i, and − does the
reverse. Number Q positions after P. Generate all circular lists
of three or four states matching their names cyclically, requiring
exactly two Y rays for each selection. A starting ray of minimal
name is sufficient. Identify cyclic shifts and reversal with
negated signs. For consecutive states (i,h),(j,g) the opposite
endpoint requires (j−g,g),(i+h,h), with shifts cyclic in each
species. Delete any star missing such support until stable.
A genuine tiling survives because every star has its actual
neighbors. No metric restrictions are used in this deletion.

| Q sides | Orbits | Empty after deletion | Odd cycle contradiction | Periodic gluing |
| --- | ---: | ---: | ---: | ---: |
| 6 | 48 | 43 | 1 | 4 |
| 7 | 86 | 83 | 0 | 3 |

In the odd case every occurrence of a P corner has exactly one
adjacent P sector and one Q sector. This forces the neighboring
species to alternate around the five sides, impossible.

For each remaining case enumerate inclusion-minimal nonempty
subsets of surviving stars covering all indexed corners and having
opposite support within the subset. Every actual used set contains
one such subset, by finite descent. Thus the angle sums of all
stars in that subset are 2π. There are nine subsets across the
seven cases. For each, the transcript gives a gluing using two P
and two Q copies. Index faces 0,1,2,3 in this order. Read P copies
forward and Q copies with the recorded sign. Glue edges in opposite
traversal to the face whose index is the bitwise exclusive-or
with the recorded entry for that name (1 on private Q names).
Each nonzero mask is an involution without fixed points, respecting
the name labels. The verifier traces the cycles from each outgoing
edge to the next outgoing edge following its mate, checking each
link is in the subset up to the stated symmetries.

These link circles and angle sums give a compact oriented flat
surface. The universal cover of any component gives a periodic
plane tiling by the usual development argument. The finite code
checks the implications for every permitted word. It does not
claim a metric example realizing any particular word.
