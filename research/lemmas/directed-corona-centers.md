# A fixed-point test for directed corona transitions

18 December 2026. **Internal proof awaiting independent review.**
This extends the [prescribed-neighbor strip proof](three-forced-neighbors.md)
to transitions between states. There is no restriction on the other
transitions or on the connectivity of the graph of certain contacts.
Only a periodic alternative is concluded. No novelty claim.

## Statement

Take any plane tiling by finitely many compact convex polygons with
interior, allowing reflections, partial contacts and omissions. Give
each tile one indexed isometry f from its model and one state s in a
finite set specifying its model. States can for example be complete
coronas up to indexed isometry. A finite directed graph on states lists
implications. Each edge s→t bears an isometry g. At **every** f of
state s the indexed tile fg of state t must occur. Assume that the two
closed tiles touch, possibly only at a point. More generally, in the
model frame for each edge allow a prescribed polygonal arc from the
source centroid to the target centroid with a fixed finite list of
placed tiles occurring at every such realization, such that every tile
whose interior meets the arc belongs to the list. The arc may follow
seams with unknown neighbors. For touching tiles join their centroids
through any fixed contact point and use the two tiles themselves.

Consider one strongly connected component H of the graph. Use only its
internal edges. Solve the following simultaneous affine linear system
with one planar point per state.

    c_s = g(c_t)       for every edge s→t in H.

If the system is inconsistent and some state of H occurs within
bounded distance of every point of the plane, the original unmarked
polygons admit a tiling with a nonzero translation. By
[one to two periods](unrestricted-one-to-two-periods.md) they then
admit a doubly periodic tiling. Neither tiling has to preserve the
states or implications.

In particular, in any nonempty compact translation-invariant space
of indexed, finite-state tilings satisfying the implications, either
there is an unmarked periodic alternative or there is a witness
omitting all inconsistent components. In fact one can work in a
minimal nonempty compact invariant subspace. This extra compactness
hypothesis concerns the auxiliary space only. The first claim requires
just the one witness and the bounded-distance condition.

## Why the test detects a prescribed translation

Take a base state b with bounded gaps in the component. Let S be all
products along closed directed walks based at b, including identity,
composing maps as in fg. Each indexed b placement f supplies all fS.
Each bounded region contains only finitely many such placements by
packing and uniqueness of the indexing. A common fixed point c for S
would solve the system. For each s choose any return path s→b with
product R and put c_s=R(c). This is independent of the path, since
prepending any fixed path b→s with product L gives LR(c)=c.
Prepending a single edge to a return path now gives every equation.
Conversely a solution fixes c_b under S.

If S contains no nonzero translation then it contains no true glide
reflection by squaring. Every rotation in S has finite order by local
finiteness of its positive orbit of indexed placements, even if the
centroid is its center. Thus all elements have finite order and S is
a group. Its direct subgroup is abelian since commutators of direct
plane isometries are translations. If a nonidentity rotation occurs,
all direct elements fix its center by commutation. This subgroup is
finite by local finiteness. Otherwise the direct subgroup is trivial.
The entire group has index over the direct subgroup at most two,
so is finite and fixes its averaged orbit. Contradiction. Consequently
a positive directed walk from b back to b realizes translation by
some v≠0. The arc lists concatenate to a fixed polygonal walk from
the model centroid to its translate by v.

## Producing a periodic cut

Right composition with this translation injects b placements into
b placements with centroid displacement of norm |v|. In a square
of side R at most O(R+1) placements lack a preimage, by counting
images of placements in that square and bounding those escaping by
packing in the boundary collar. Thus there are arbitrarily large
disks without missing preimages, by deleting neighborhoods of any
fixed radius then taking R large. Recenter and take a limit by
diagonal extraction of indexed placements in bounded regions.
Bounded diameters, positive minimum area and compact orthogonal
parts ensure local finiteness, coverage and disjoint interiors in
the limit. Bounded gaps persist. Each limiting b placement has
both its image and preimage, and the prescribed walk and finite
tile list persist. Indeed the prescribed positions converge and
any other tile meeting the walk with its interior would do so in
the approximants. Consequently every b placement carries the full
two-sided repetition of the walk with a v-periodic list of tiles.

In the cylinder modulo v the walk has winding one. Subdivide the
projected segments at intersections and endpoints, including endpoints
of coincident subintervals, identifying overlapping subedges. This
is a finite embedded graph since only finitely many translates of
the original finite segments meet them. The closed edge walk splits
at repeated vertices into simple cycles and possible backtracks.
Winding adds, so some simple cycle is essential. On a cylinder it
winds once up to sign by the Jordan curve theorem in the punctured
plane. Its lift is a simple proper polygonal line, periodic by v,
within bounded distance of its axis and separating opposite distant
half-planes. Every tile meeting this line with its interior is still
prescribed, with finitely many poses modulo v. This argument needs
no perturbation through a point contact.

Use the same model line at every b placement. There are only finitely
many orthogonal parts among these placements. To see this, fix one
line. A nonparallel line intersects it since its tails tend into
opposite distant half-planes. At a meeting in a tile interior the
tile is prescribed in both lists. A common physical tile fixes the
relative orthogonal part up to finitely many choices, allowing model
symmetries. At a boundary meeting take a short outgoing segment
of each line. If it enters a tile interior that incident tile has
prescribed orientation relative to its line's model frame. Otherwise
the segment follows a native side and its known model direction fixes
the frame up to finitely many choices relative to that incident tile.
All incident tiles have only finitely many possible relative orientations,
since their sectors surround the point, have angles from a finite
list including π, and their number is bounded by the positive minimum
angle. This proves finiteness also at vertex-only crossings and along
coincident seams. For parallel lines there are at most four orthogonal
parts relative to the fixed axis.

Bounded gaps imply that these lines come within bounded distance of
every point. Thus some fixed orthogonal part occurs with unbounded
transverse offsets. Take two copies with that part in parallel strips
separated by more than twice the maximum diameter. They differ by
a translation w with nonzero transverse component. Repeat the closed
region between the lines by w, carrying along its clipped tiles.
The translated lines are ordered, escape on both sides and partition
the plane into these regions with disjoint interiors. No tile meets
both cuts. Every tile whose interior meets a cut reassembles exactly,
since those lists match by w, including all pieces in case of multiple
crossings. Every remaining tile has connected interior avoiding the
cuts and is thus retained whole in one region. Mere boundary contacts
do not require matching neighbor identities. Taking closures gives the
claimed unmarked periodic tiling.

## Use in state pruning

A minimal nonempty compact invariant subspace exists by the nested
compact intersection property and Zorn's lemma. Each state present
in it occurs with bounded gaps in each member. Otherwise recentering
larger and larger empty disks gives a member omitting the state,
and its orbit closure still omits it, contradicting minimality.
Here the topology retains the finite state label and indexed pose
under local convergence. In particular with bounded blocks one may
take the orbit closure with stored labels, without needing to
rediagnose the labels after a limit. Fixed edge implications and
prescribed arcs persist as in the proof above.

Hence to test a hypothetical pair with no periodic alternative,
choose a minimal witness space. Delete inconsistent components,
recompute forced transitions whenever all remaining realizations
of a source state prescribe the same target state and pose, and
repeat. The same minimal witness survives each sound deletion.
This is a finite test for fixed finite lists of possible transitions.
Consistency alone does not give a tiling. In particular the test
need not see any implication when each state has competing successor
states or poses. The result gives no general bound on the size of
coronas required and no decision procedure for the original problem.
