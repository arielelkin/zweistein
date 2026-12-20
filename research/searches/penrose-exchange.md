# Changing the contacts of a Penrose rhombus

19 December 2026. **Draft for independent review.** No novelty claim.
Unlike [vertex expansion](penrose-vertex-expand.md), this permits
deleting original contacts. The source is the [five-step sun](penrose_spoke_geometry.py).
Colors in the argument describe the construction, with no markings
permitted in the final problem.

## A shortage of faces

Keep one output tile per rhomb, one congruence class per rhomb type,
and count a retained contact as one whole side on each tile. Other
whole sides are new. Allow arbitrary choices of which old contacts
to remove, but no more than one per rhomb. Require the number retained
to be constant within each species, as would hold if recognizable by
a fixed subset of its native lengths. Assume no two new sides of a
tile are consecutive. Whenever all three old contacts at an original
trivalent vertex are retained, require them to meet at an output vertex.
This holds for local expansions by trees because an untouched triangular
link has no diagonal. Assume the source patch recurs with positive
lower density in the output, in the sense that disjoint copies use
a positive lower fraction of the output tiles in growing squares,
counting copies entirely contained there.
Assume a whole-edge plane realization by genuine convex polygons,
both with at least five sides.

**Then no original contacts can have been deleted.** The conclusion
does not by itself address realizations retaining all original contacts.

If thin tiles alone lose one contact each, the thin rhomb 6 has only
thick neighbors. If thick tiles alone lose one contact each, the
five thick rhombs 2,45,21,88,50 form a cycle with no other thick
neighbors. Their deleted contacts would have to pair up this odd set.
Both possibilities are impossible.

Suppose every tile loses one old contact. Each now has exactly three
old sides. There are 215 complete trivalent source vertices involving
only 420 rhombs, with no seam appearing twice among those vertices.
Removing at most one contact per rhomb thus spoils at most 210 of
them. At least five vertices per patch must keep all three contacts.

At every output vertex at least two incident rays are old, since
there are at least three rays and no consecutive new rays. For a square
of side R, let F count tiles by centroid, V count vertices inside, and
S count all native corners of the F tiles. Summing interior angles
gives 2V = S − 2F + O(R) in units of π. Incidences of old rays with
vertices total 3F + O(R) by double counting edge ends. Hence

    0 ≤ sum over vertices of (old rays − 2) = 5F − S + O(R) ≤ O(R).

All boundary errors use fixed diameters, positive areas and bounded
valence. If k untouched links are at one vertex, their seams are distinct
by disjointness of copies and the no-repeat check within copies. This
gives at least 3k old rays and excess at least k there. Their positive lower density contradicts the estimate,
even when some of the outputs have more than five sides. This also
gives an obstruction unrelated to a Penrose source for any whole-edge
model with three such old sides on each tile.

[Direct check](penrose_exchange_parity.py) using the existing source
numbering and complete links, no solver. Replay from the repository root

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_exchange_parity.py

## Allowing variable counts and adjacent new sides

Here the domain is finite. In the dual cyclic links, at each trivalent
vertex suppress the unique contact between two rhombs of the same
kind if this kind is selected. Test thin only, thick only and both.
A suppressed side opens the triangle into the link across that side,
inserting its third face between the two neighbors. No two triples
in the checked patch share an edge. In every resulting polygon insert
any subset of noncrossing diagonals, possibly restoring that contact.
The new degree at each interior rhomb must equal its prescribed side
count. No restriction on lengths, angles or the hands is used.

[Incidence](penrose_exchange.py) takes only complete links and skips
a link if a potentially suppressed monochrome side has an unknown
opposite link. Selected triples are consumed even when their other
endpoint is missing. In each retained merged link decrement the
original degree four at both ends of each suppressed contact. Impose
a degree equation only if the number of retained link occurrences
equals that adjusted degree. Each counted occurrence represents one
old corner plus one per suppressed contact fusing another corner
into it, so this test accounts for all four old
corners. Test one Boolean per diagonal with crossing pairs forbidden.
[Uniform rule](penrose_exchange_rule.py) additionally prescribes one
dissection for each cyclic species word up to dihedral transformations,
allowing an independent symmetry at each occurrence. Also test the
stronger restriction of invariance under all word symmetries.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_exchange.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_exchange_rule.py

Locked Python and OR-Tools CP-SAT with one worker, default seed and
limit ten deterministic units per case. On the corrected boundary
model the degree-only passes are as follows, in thin, thick order.

| Suppressed kind | Fully tested rhombs | Feasible side counts |
| --- | ---: | --- |
| thin | 330 | (5,5), (5,6) |
| thick | 270 | (5,5), (5,6), (6,5) |
| both | 260 | (5,5), (5,6), (6,5) |

The other inputs among (5,5), (5,6), (6,5), (7,5), (6,6) returned
INFEASIBLE. All 30 uniform tests returned INFEASIBLE. Solver evidence
only, no independent solver traces. Earlier runs with frozen boundary
contacts and a parity test on individual unmerged stars are discarded.
An incidence solution need not give any geometric patch. A new search
could distinguish the same merged word by its surroundings, with
variable numbers of retained contacts. No physical tile pair is proposed.
