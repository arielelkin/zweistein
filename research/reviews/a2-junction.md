# Hostile review of the distinct-open-end A2 search

18 December 2026. **Valid for the stated finite model.** The claim reviewed
is the exclusion of the angle pairs counted in
[the search report](../searches/a2-junction.md). Each face has one chord,
each piece is strict at every listed corner, both shapes occur in the
modeled tiling, and opposite sends in an open arc occupy distinct points.
The supplementary exclusions, integer grids, and unequal words for
pentagon pairs are restrictions of the tested families.

I checked the scaffold by walking every native subedge from each junction
to the next. The order-nine source has 89 faces, 281 interior marks of
valence 2, 3 or 4, and 51 tracked faces with 250 oriented arcs. Each path
has exactly the declared neighbor. For every tracked neighbor, the
native coordinates of the arc endpoints agree in reversed order.
Reflection reverses both the vertex cycle and the side cycle, with
the expected one-index offset retained by anchoring the vertex cycle
at its first junction. The two untracked sides of a comparison are
never constrained as though their states had been enumerated.

For an open send, two chord corners leave precisely one receiving
sector. For a junction send at valence three the two other faces are
either uncut or exactly one is cut. Two additional cuts would give
six sectors, each strictly greater than 60 degrees. At valence four
all three other faces are uncut by the same bound. The preliminary
gap sums allow repetitions and do not require common witness motifs
for all occurrences of an angle. This only relaxes the test. The
subsequent possible junction-sector sets likewise relax each
completion by including sectors from either valence. A source
four-junction face requires at least eight outer intervals, and can
have at most six from its junctions and its own sends. A genuine
tiling of the model therefore has some open receiver.

I tried same-bank double sends, either order of crossings on a doubled
arc, and all four hands of the two chord pieces. Two same-bank sends
on one open arc enclose at most two other marks and hence at most
three intervals, below the four required by a pentagon. A doubled arc
of distinct marks admits precisely the two tested orders. The interval
formula follows by counting the junctions, the nonjunction sends,
and the receivers, with total outer boundary length in intervals
equal to the sum of the two outer path lengths. Canonical choice of
the first piece and testing either reversal of its mate cover both
relative hands. Reversing both words gives the other absolute hand.
The directed choice of the first send covers both starting rotations
even when the two outer paths have equal lengths. Three- and four-way
endpoint comparisons use the reversed mate arc and the correct
reversed endpoint order.

For every tree, the propagator starts with a superset of every
geometrically possible tracked assignment. Each deletion requires
failure of a necessary arc or junction condition. The branch lists all
values of one still-ambiguous projection, so the union covers the
prior domains. A leaf is recorded only on an empty compatible sum
product or an empty supported arc domain. The certificate stores
deletion counts, so it is a deterministic replay transcript and
requires reconstruction of the domains to verify the leaves.

The original replay reproduced all 15 rows and all 36 rejection trees
byte-for-byte, using
`mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_junction.py`.

No repair was needed. The review gives no angular completeness outside
the tested grids and does not address equal pentagon angle words,
coincident open sends, flat piece corners, or a plane tiling outside
the stipulated A2 junction graph.
