# Independent review of the right-flank strip and continuous-flow records

18 December 2026.

**Verdict.** Valid for the periodic singleton escape and the exact mixed
sample. Valid for the continuous-flow reduction and retained status
counts, conditional on the persistent inventory and the independent
incidence builder. The retained nonlinear UNSAT decisions are solver
results, with no independent proof certificates.

## Singleton escape

The two right corners are nonadjacent. Their selected outgoing sides
are disjoint, and the prescribed gluing identifies right to right and
nonright to nonright on each seam. To track the topology, orient the
two disks oppositely relative to their native cyclic orders. Both seam
identifications then reverse induced boundary orientation. Their union
is an orientable surface of Euler characteristic zero, with the two
boundary components obtained by following the two unglued paths across
the seams. Each component uses one copy of each path, since the seam
map swaps the two indexed selected sides. Thus the quotient is an
annulus. Using the opposite disk orientation is allowed because
reflected tiles are permitted.

The cyclic distances between the two right vertices are 2 and 3.
Consequently the two unglued paths have one and two native edges.
Each annular boundary has one joint of two right corners with angle
π and one joint of two nonright corners. After the straight joint
is removed, there are two edges of positive lengths and two marked
vertices. Their angles sum to 2π by the pentagon angle sum. This
reasoning allows unequal boundary edge lengths, an annular boundary
corner of angle greater than π, and a straight subdivision point
whose arclength position differs on the two banks. Gluing by
arclength, fixing each edge setwise and swapping its ends, pairs the
two angle roles and gives no cone point. Away from the merged corner
roles, both sides of any identified point have angle π.

The resulting compact connected surface is locally Euclidean
everywhere. Completeness and simple connectivity make its universal
cover the Euclidean plane. Its orientation double cover if necessary
is a compact orientable flat surface. Every deck isometry of that
cover is a translation, since any other orientation-preserving
Euclidean isometry has a fixed point. Cocompactness gives two
independent translation periods. The tile interiors survive the
quotient injectively and their lifts form the claimed tiling.
The same reasoning with native cyclic order reversed proves the
incoming case. The four flank pairs in local side indices are as
listed. This is a sufficient condition for periodic singleton
tilability, applying even when only one species has the equal
flanks. It asserts no converse and no classification of tilings
using both species.

## Exact mixed sample

The independent checker reads the saved atlas coordinates directly as
rationals and checks each indexed distance against the appropriate
native pentagon. It maps the motif to lattice coordinates, bounds all
relevant lattice shifts by the coordinate diameter of the whole
motif, and computes overlap areas by exact polygon clipping. The
absolute basis determinant and the sum of face areas both equal
175/64. A locally finite union of closed polygons is closed. Any
nonempty open complement on the translation torus would have
positive area, so this gives coverage. The lengths distinguish
the species and the geometry certifies a tiling with both present.
The original rational certificate and the fixed-angle flow command
both replayed, the latter returning the recorded rational lengths.

## Continuous flow

Cumulative exterior turns verify both direction lists. In particular
the exterior turn at alpha is π−2b, even though its interior angle
is 2b. In the persistent obtuse regime the chart can be restricted to
π/4 < b < π/2 and exclude b=π/3 if the angles are distinct. The code
allows the entire genuine convex interval 0 < b < π/2, including
these extra cases. Such enlargement preserves the necessity of
UNSAT for exclusions, while SAT certifies only the implemented
relaxation. The comment at the top of the closure routine should
distinguish the interior alpha from its exterior turn.

All dependence of the linear incidence constraints on native lengths
is in the length-only base and the implications triggered by positive
block weights. A metric can replace the linear lengths exactly when
it obeys those constraints on the active support. For an UNSAT
metric support, banning simultaneous activation of its equations
is sound. The optional assumption-core implementation generalizes
this by grouping syntactically normalized equations and banning
simultaneous use of any supplier of each core equation. A linear or
metric unknown immediately leaves the signature open. Iteration
limits and child solver errors likewise count as inconclusive.
A positive mixed block is necessary under the asserted
bounded-distance occurrence of both species: a transverse contact
between distinct species uses those species in the two sides of the
same two-side bank, whose two ends therefore carry both labels.

The retained records are matched by exact signature to the original
rank-two SAT list. Duplicate retained entries agree. Counts are
32, 68 and 24, respectively, summing to 124. Fifteen exact-solver
UNSAT records and 37 sufficient singleton signatures overlap in
six signatures, giving 78 survivors. These comprise 9 relaxed SAT,
64 unknown, 3 iteration limits, and 2 solver errors. This checks the
recorded aggregate, without treating timed solver runs or the
linear incidence source as independently certified by this review.

Replay the independent verifier with assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-glide-strips.py
