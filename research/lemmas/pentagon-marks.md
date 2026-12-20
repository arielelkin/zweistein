# Two indexed corners hitting every triangle of length names

19 December 2026. [Independently reviewed](../reviews/pentagon-marks.md).

Use genuine convex pentagons P,Q, with unrestricted hands. Build a
multigraph on all the side lengths of the two pentagons. Each corner
is an edge joining the two lengths flanking it. Suppose there are
at least five distinct lengths in total, and deleting one indexed
corner of P and one of Q leaves a graph with no loops or triangles.
If P,Q admit a whole-edge plane tiling then they admit a doubly
periodic tiling under the unmarked rules.

This includes, for example, five-length pairs with two nonadjacent
sides selected in each pentagon such that no selected side length
equals any unselected one. Mark the unique corner in each species
flanked by unselected sides. Removing those corners leaves a
bipartite graph. No such choice is assumed by the theorem.

## Reduction to isolated triples and quadruples

Use the [six-length theorem](pentagons-six-lengths.md) for all
larger palettes and its [census](pentagon-rail-palette.md) and
[distinct-length argument](pentagons-distinct-whole.md) for the
already treated cases. As there, assume neither singleton tiles,
using the imported monohedral classification. Thus both occur with
positive lower density and there are no adjacent supplementary
angles. The five-length census leaves 313 inputs after removing the
internally distinct case. Of these 154 satisfy the hypothesis.

For every pair of deletions satisfying the hypothesis, call the
deleted corners marked. At a trivalent vertex the three corners
give a closed walk of length three. Such a walk needs a loop or
a triangle, so the vertex contains a marked corner. In a square
of side R, if N tiles are counted by centroid, vertex counts Vₖ
satisfy

    Σ Vₖ = 3N/2 + O(R),     Σ kVₖ = 5N + O(R),
    V₃ = N + Σ_{k>4} (k−4)Vₖ + O(R).

These follow by summing angles and incidences with the usual packing
bound on the boundary band. Since each tile supplies one mark, the
high valences have total count O(R). For every choice of marks,
the number of triples with extra marks and marks in quadruples is
also O(R). Thus in the limit of counts divided by P population,
only triples with exactly one mark and quadruples with none can
have positive weight, simultaneously for every choice.

## Counts at both ends of a match

Index corners as in [the six-length computation](pentagons-six-lengths.md),
with outgoing side i from corner i. Allow all cyclic sign choices
giving matching length names. For a quadruple reject two copies
each of consecutive corners, since their angles would sum to π.
Iteratively remove any link with an adjacent pair lacking its
opposite ray elsewhere. Every positive-weight link persists by
the opposite-ray equality. Loss of all links covering any one
corner contradicts positive lower density.

Give the remaining links nonnegative weights. Use all low link
and ray equations of the six-length test, with no high vertices.
In particular the total contributions of each corner of P and Q
are respectively 1 and m>0. Impose strictly convex angles with
each pentagon sum 3 in units of π, Type 1 and Type 2 exclusions,
and the equal-flank symmetry test there. Each positive link gives
a full angle sum.

In four cases also impose consistency of the edge neighbors
around each pentagon. For each central corner occurrence in a link
read the link so that the central sign is +. If necessary reverse
it and negate every sign. If the preceding neighbor is (j,d) and
the next is (k,e), register at the central corner i the transition

    (j+d,d)  to  (k,e).

The state on a central side is the neighboring corner and sign at
the **start** of that central side in native positive traversal.
Thus at the end of side i−1, the preceding neighbor (j,d) has its
other corner at j+d at that side's start. The next neighbor is
already at the start of side i. This convention normalizes each
central tile independently, either hand permitted. Count transitions
with multiplicity, including repeated central corners in one link.

Each actual tile yields a closed sequence of five such transitions
in index order. There are finitely many, so take a common convergent
subsequence for their frequencies too. A transition of zero limiting
frequency occurs only in cycles of zero limiting frequency. Thus
enumerate all closed five-step sequences from the retained transitions,
one step at each successive corner. Give them nonnegative real weights
and require that their transition counts at each corner equal those
computed from the link weights. The transition constraints are used
only as necessary conditions. The extra test uses 536, 210, 150 and
53 cyclic sequences in the four cases in certificate order.

## Exact check

[Producer](../searches/pentagon_marks.py), [cells](../certificates/pentagon-marks.json).
The producer uses the existing generator and signed link and cell
functions. An input may be excluded by losing a corner in the
initial deletion. Otherwise solve the stated real linear system with
disjunctions in Z3, and block certified conditional periodic cells
as in the six-length computation. Use recursive call budgets 500,
4,000, 4,000 on respective face bounds 4,8,8, using positive links
for the first two trials and all retained angle-compatible links
for the third. On failure, when below 100 links first add the
neighbor counts if not yet used and repeat. The remaining trials
allow 14 faces with 23,000 calls each on these two link sets. These
are witness discovery budgets only. Any unsuccessful case, solver
unknown or reaching 50 cells would fail the run.

The complete run with Python 3.12.16 and Z3 4.16.0, solver defaults
and no timeout, yielded 24 early deletions, 71 further contradictions
without cells and 59 inputs closed using cells. There are 164
conditional cells, with 4,6,8,10,12 faces in 90,47,24,2,1 instances
respectively. The status 'ok' means the final solver check was
unsatisfiable. The matching arrays and shape codes are as in the
six-length computation.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_marks.py

This test does not assert geometric realizability of the recorded
cells, and leaves 159 five-length patterns outside these reductions.
It does not cover smaller palettes or essential partial contacts.
