# A period obstruction from the side-length space

18 December 2026. **[Adversarially reviewed](../reviews/periodic-area-pencil-independent.md).**

Use finite convex polygons and unrestricted contacts as in the
[strip theorem](unrestricted-one-to-two-periods.md). Let A,B be
two such shapes, neither of which tiles alone. Suppose some tiling
of the plane by them admits a nonzero translation.

Let q be the rational rank of all native side lengths together.
Use the space W of **all** real-valued rational-linear maps on their
rational span satisfying the two vector closure equations

    Σ_i λ(length_i) direction_i = 0

on A and B. Here each direction is a unit vector in counterclockwise
boundary order in its prototype. There are no cycle constraints. Let
d be the dimension over the reals of W. Write Q_A,Q_B for the signed
areas of the two closed lists of edge vectors after this change of
lengths. The [area lemma](area-signature-obstruction.md) defines these
quadratic forms also for possibly negative and zero assigned lengths.

Choose native coordinates with a side of each shape pointing along the
positive x-axis. Let K be the real subfield generated over the rationals
by all components of all native unit directions. W is defined by a
matrix over K in the coordinates given by values on a rational basis
of physical lengths. Use any K-basis of the kernel for the following
statements. In particular this field need not contain the physical
lengths or any sliding offsets.

## Theorem

There are positive integers m,n and K-linear two-component columns
U,V on W such that identically

    m Q_A + n Q_B = det(U,V).                           (1)

Here K-linear means given by matrices over K, extended to the reals.
Consequently d ≤ 4 and q ≤ 8. If d ≥ 5, any plane tiling by the shapes
would already prove aperiodicity. This does not assert existence of
such a tiling.

There are further tests even when d ≤ 4. For some rational r > 0 the
form H = Q_A + r Q_B must satisfy all of the following.

* At every real embedding of K, the positive and negative indices of
  H are each at most two.
* At rank four H is split over K. In particular its symmetric matrix
  in dimension four has determinant a nonzero square in K.
* At rank three its nonsingular part must admit a nonzero zero over K.

The species ratio r can also be restricted by necessary linear frequency
constraints. The theorem supplies a single ratio common to all tests.

## Lattice-compatible increments

By the strip theorem the shapes admit a possibly different tiling with
a rank-two lattice L of periods. Fix this tiling. Use the straight runs
of its boundary union, with each bank partitioned into whole native
sides as in the strip theorem. Every unbounded run is a complete line
parallel to a nonzero lattice vector.

Indeed, if its direction has irrational slope relative to an L-basis,
there are lattice vectors having arbitrarily small nonzero perpendicular
component. This follows by pigeonholing the fractional parts of multiples
of the ratio of the two projected basis coordinates. A ray and its
translate have overlapping projections for arbitrary distances along
the ray. A distinct parallel translate closer than twice the minimum
inradius is impossible. A tile between them, far enough beyond both
initial points, cannot escape the gap by the diameter bound. For a
rational slope, translating an unbounded run back along a parallel
lattice vector fills the entire line.

Choose one run in each L-orbit and a positive coordinate along it.
For a finite run, measure the new scalar coordinates of the native
endpoints on each bank from its initial endpoint, adding λ(length)
at each step. Common endpoints have identical coordinates by additivity,
since both banks count the same physical interval.

For a line let h>0 be the length of the primitive lattice translation
along it. Each bank is invariant, including its set of native endpoints,
under this translation. Choose one native endpoint on each bank and
give it scalar coordinate zero. If any simultaneous endpoint exists,
choose the same one on both banks. Extend by summing λ along whole
sides in both directions. Again the assignments agree wherever both
apply. For every endpoint t of either bank its assigned coordinate
φ satisfies

    φ(t+h) = φ(t) + λ(h).

Indeed starting at **that bank's own endpoint** the lap is an integral
number of whole sides summing to h. Thus h belongs to the domain of λ.
The common drift applies even when the two banks have disjoint endpoints.
One never evaluates λ on a partial side or assumes a fractional cut is
a rational portion of its original side.

Subdivide at all native vertices, each an endpoint on at least one
bank. Give every directed elementary edge the difference of the assigned
coordinates times the positive unit vector along the run. Transport
these increments by all lattice translations to the other runs in the
orbit. The finite-run stabilizer is trivial. On a line the common drift
cancels from differences, so its entire stabilizer preserves all the
assigned increments. This handles transverse translations as well,
because two translations to the same target run differ by a stabilizer.
The coordinate itself need not be periodic.

Rotate the tiling so a first reference tile is in its native orientation
up to a possible reflection across the x-axis. Every tile frame then has
matrix entries in K. Indeed sides in contact have collinear unit directions
and fixing the two sides, signs and hand determines the next frame using
only those directions and their right-angle rotations. The contact graph
is connected by perturbing finite paths to miss vertices. Thus all the
increment coefficients belong to K. Even an endpoint selected freely
as origin has assigned value zero.

## Torus area

Increments sum to the prescribed vectors on whole native sides. As
in the area lemma, closure on each tile gives an integrated potential f
on all vertices, extended by affine interpolation on triangles from tile
centroids. Use the average of native vertex values at each centroid.
The increment field and triangulation are L-equivariant. Thus for an
oriented basis a,b of L there are constant vectors U,V with

    f(x+a)=f(x)+U,           f(x+b)=f(x)+V.

They are linear forms over K in the parameters, being finite sums
along edge paths between a vertex and its translates. The integral of
det Df over a fundamental parallelogram equals det(U,V). For example,
use the signed image area given by the four image boundary paths.
Opposite paths are translates with opposite traversal, leaving precisely
the signed area of the parallelogram spanned by U,V. This computation
also follows by subdividing into affine pieces and cancelling all
internal edges. The cuts along the parallelogram need not follow sides.

Since det Df is periodic, the same integral is the sum of its integrals
over one whole tile per orbit. There are finitely many orbits by packing,
both types occur, and their counts m,n are positive integers. The signed
image area of each tile is Q_A or Q_B including under reflection, as
shown in the area lemma. This proves (1).

## Consequences

The determinant on two-by-two matrices has signature (2,2). The area
lemma gives at least d−2 negative directions on the left of (1). Thus
d ≤ 4. Four scalar closure equations suffice, giving q ≤ d+4 ≤ 8.
Dividing one column by m represents H as a determinant over K, and this
identity persists under every real embedding. At rank four the map
into the four matrix entries is invertible, giving a split form with
square discriminant since the standard determinant matrix has determinant
1/16. At rank three restrict to a nonsingular three-dimensional space.
It maps injectively to the four matrix entries, so its image intersects
the two-dimensional subspace with zero first column in a nonzero vector
over K. This gives the indicated isotropic vector.

The conclusion is only necessary for a periodic alternative. In
particular, applying it with a restricted orientation palette or with
r chosen from a single proposed construction would not exclude all
periods unless the restriction itself had a shape-only proof.
