# Hostile review of positive length deformation

18 December 2026. **Verdict valid.** The [deformation theorem](../lemmas/bank-length-deformation.md)
concerns a finite family of genuine convex polygons and strictly positive
closed edge lists in the same directions. Its local version preserves
equal bank totals on finite blocks. Transport of a periodic witness
also uses equal totals for one lap of each line without joint endpoints.
A single rational-linear assignment satisfies all of these conditions.
The [slot deletion review](bank-slot-deletion-independent.md) treats a
separate limiting use of this result.

## Attempts to break the gluing

Moving one breakpoint through many on the opposite bank can create
contacts between tiles which never met. An original full vertex still
consists entirely of native corners. Each intervening ray identifies
a pair of these corners by a block end. A T's native corners instead
form one path by such identifications, with only the two outside rays
left. The path is placed at a single coordinate on its own bank. At
that coordinate the other bank supplies one straight sector or a
different path with its own outside rays. No remaining outside ray
is available to identify a third vertex there. This path argument
survives simultaneous coincidences and any finite or infinite
reordering across banks. A direction internal to a path starts a
separate block regardless of how its first sides meet farther out.

I tried arbitrary offsets on a complete line and a T which is itself
the start of another unbounded block. A complete line with disjoint
endpoint sets needs no anchoring condition. The divergent sum of the
positive lengths in either infinite direction covers the line. No
compatibility with the other blocks is required at a path's *outside*
rays. On any finite subinterval there are finitely many endpoints
by the positive minimum length. Any two old neighbors on one block
remain in the same component, since the finite interval between their
new sides is connected by gluings including endpoints. Hence the
complex is connected.

## Topology, completeness and development

There is no tacit uniform lower bound on lengths of new contacts.
Every point has finitely many preimages in the disjoint sum of closed
faces by the link calculation. For a face interior point take a disk
inside the face. At an edge point or vertex take disks of equal
sufficiently small radius in every incident sector. They miss all
nonincident sides and subdivision vertices of those finite faces,
and the sector neighborhoods form an open saturated set. For two
distinct quotient points choose radii small enough that the two
families are disjoint in every common face. This proves Hausdorffness
directly in the quotient topology. The neighborhoods are Euclidean
disks by angle sums. The intrinsic distance induces that topology,
since a path leaving a smaller concentric disk must first travel at
least its radius.

A very short contact can end only at T's, since any ray starting
between two native corners continues for at least the shortest native
length s. Two such contacts of length less than s/2 meeting at one T
would require two opposite bank endpoints less than s apart. This
rules out chains of short edges. The grouped affine vertex functions
therefore agree at the ends of every short triangle base. Their
gradients on those triangles are bounded by the reciprocal of the
minimum center-to-side distance. On the other triangles the determinant
of the two edge vectors has magnitude at least s times that distance
divided by two, and diameters are uniformly bounded. These bounds
apply even across glued edges by subdividing a local segment. A
uniform ball around each point lies in the finite closed star of a
group with value at least one third there. Any Cauchy tail in this
ball has a convergent subsequence in the finite union of compact face
images, hence converges. No uniform bound on the number of near-zero
contacts per unit length in a chart is needed.

Completeness passes to the universal cover by extension of lifted
geodesics. The chart continuation and radial lift argument in the
proof then gives a covering of the plane. Developing the lifts of the
closed polygons gives isometric polygons with disjoint interiors and
full coverage. This argument makes no inference that the rejoined
surface itself is simply connected.

## Periods and limits

In a lattice-periodic source, a ray without a parallel lattice
direction would give two arbitrarily close parallel rays overlapping
for unbounded distance, excluded by inradius and diameter. Rational
direction gives a full line. A complete line with even one simultaneous
endpoint has periodic repetitions of that endpoint. On each remaining
line, start a lap at **each bank's own endpoint**. Common new lap
length gives a well-defined translation in the rejoined interval
even when the two origins are shifted arbitrarily. Transporting one
choice per orbit respects the entire stabilizer. On the finite quotient
one counts endpoint *occurrences*. A nonzero lattice vector cannot
fix a vertex path or face, since a finite block has trivial stabilizer
and translation on a line block shifts its coordinate by a nonzero
multiple of the positive lap length. The resulting compact oriented
flat surface has a plane cover with a cocompact free group of direct
Euclidean isometries. These must be translations of rank two.
Reversal of an injective rational-linear change follows by applying
its inverse with the retained labels. In general a new coincidence
need not survive a change back.

If the length spans split, the relative rescaling is rational-linear.
Failure of arbitrarily large disks coverable by the shrinking species
follows by compactness, including for packings covering just those
disks. Consequently the retained species alone come within distance
εR of every point. Fixing any finite number of far-separated test
points forces at least that many retained tiles in a bounded window
for all small ε. Packing supplies the opposite local bound. This
justifies centroid extraction for all indices, and each point belongs
to a limiting tile by the local bound. The shared-span corollary
therefore holds when neither subfamily tiles alone.

No defect or repair was needed. The review does not certify deformation
to a nonpositive list without a separate limit argument, or an upper
bound on general joint rank.
