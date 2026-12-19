# Independent audit of the short sign test and formal rank

18 December 2026. **Verdict — valid** for [the finite cutoff, directed
weakening, rank corollary and formal pentagon application](../lemmas/short-sign-cutoff.md).
No computation used. I checked the adaptation to formal symbols, relying
on the prior rank-eight proof and its review for the underlying geometric
and torus arguments.

* Block changes are counted with opposite signs on opposite banks.
The boundary walks alternate tile and block gaps, even for an outer
walk. The Euler inequality therefore bounds the sum of block changes
and walk excess over all tests, since each tile uses at least four
changes per test. A retained star may touch multiple expensive blocks,
but a single test pays from its excess for **all** universally unchanged
block gaps there. For a full triple or a two-corner T this uses the
guaranteed agreeing corner. Other stars require no subtraction. All
interior native corners belong to such closed walks, and each other
walk has as many block as tile gaps. Only O(R) tile gaps can be outside
these walks, irrespective of how long the clipped lines are.
* In the acyclic variant one only charges same-bank adjacencies, and
a star has at most one such adjacency. Splitting at k charged adjacencies
leaves at most k+2 paths of at most a+1 sides each. This yields exactly
the displayed B. A clipped block can split on a bank into arbitrarily
many included strings, but each interruption needs a tile at the
boundary collar, and each tile has boundedly many slots. The sum of
string counts is thus O(R). Any total excess above the long-block
threshold is integral, paying for the number of such blocks as well.
* A possible loss of local structure in the disk limit is avoided by
stabilizing the bounded relative frames of intersecting sides in any
fixed smaller window. Normalizing at a central tile leaves finitely many
placements in that window, since paths can be taken transverse to sides
and avoiding vertices, with bounded tile counts by packing. Periodic
witnesses need no limit. Replicating one offending incidence would
violate the aggregate estimate. Removing duplicate tests is legitimate
since the shorter required set of equalities is a subset of the old one.
* I checked the moment-rank minor modulo two independent symbols. The
first species projects to dimension d modulo the second. When d<3,
selecting a basis of that projection first ensures that the extension
to three intersects the second in exactly 3−d dimensions. At least
three independent second symbols remain modulo this intersection by
the combined dimension bound. Generic positive weights work across
all pairs because the relevant finite product of nonzero polynomials
is nonzero. The same applies to choosing a plane in the joint kernel,
even when the kernel is exactly two-dimensional. Positive physical
lengths exclude zero and nonpositive proportional symbols in the
formal quotient. A suggested alternative for dimensions below five
was vacuous, as noted to the author. Testing **every** independent
pair of each species forces rank five in each as soon as one pair exists.
This does not affect the stated rank-five argument.
* The prior rank-eight reasoning needs variation for assignments on
the formal quotient, so applying it directly to the original tiling
would be insufficient. The preliminary cutoff gives a tiling where
all such assignments balance every block. Mixed blocks in this tiling
have positive lower density by singleton exclusion and their uniform
diameter bound. Rechoosing clean disks preserves bounded block lists
by frame stabilization. In the pentagon, higher-partner and hexagon
proofs, equal labels, one-T sums and two-T swap comparisons have at
most four terms. Each such equality is therefore true in the formal
quotient exactly when true physically. The alternating assignment
used for eight labels only needs block balance, provided already.
The torus constructions are unaffected by any additional physical
dependencies.

The conclusions give no decision for arbitrary lower-rank signatures.
