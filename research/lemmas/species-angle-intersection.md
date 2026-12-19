# A shared angle below π from a finite foreign patch

18 December 2026. Analytic draft for independent review. No search or
external theorem. Use units of π and genuine corners only.

Let G(T) be the additive subgroup of the reals generated over the
integers by 1 and the interior angles of T. Let S(T) consist of all
nonempty sums of angles of T with repetitions strictly below 1. This
is a finite set since the least angle is positive.

**Theorem.** In any finite dissection of a convex polygon A by similar
copies of A and B in which B occurs, at least three distinct points
have total B sector in S(B) ∩ G(A). This holds even with arbitrary
scales, reflections, point contacts and partial edges. It also holds
for a plane tiling by finitely many B copies (at least one) and
locally finite A copies. Thus any two-way similarity substitution
requires both S(B) ∩ G(A) and S(A) ∩ G(B) nonempty, regardless of
the image sizes. In particular G(A) ∩ G(B) = ℤ precludes it.

**Proof.** Take the convex hull of all B copies. It is a polygon of
positive area, with at least three vertices, each belonging to at
least one B copy. At each such vertex, all incident B sectors are
inside the hull angle, hence none can be straight and their sum
lies strictly between 0 and 1. They need not be consecutive. The
total available sector at this point is 2, 1 or a native A angle.
Subtracting the A sectors, including straight incidences, proves
the claim. In the plane the available sector is always 2.

There is also a finite test avoiding integer group membership.
Replace G(A) in this conclusion by the numbers in (0,1) of the form
t minus a sum of zero or more native A angles, where t is 1, 2 or
a native A angle. A straight A incidence can simply reduce 2 to 1.
For the plane case there are no native A choices of t. These tests
exclude finite foreign patches only, with no restriction on the
size of either species in an arbitrary infinite tiling.

For instance if the groups intersect in (1/2)ℤ and all angles exceed
1/4, two-way substitution requires both polygons to have right
corners. More generally if one species has k sides and k−1 of its
angles together with 1 are linearly independent over the rationals,
and the groups intersect only in rational numbers, no two-way
substitution is possible. Indeed a rational sum of that species'
angles requires equal multiplicities of all k indexed slots by
eliminating the last via the total k−2, and is thus an integer.

The theorem applies to positive incidence matrices as well as a
larger class. It does not impose a substitution on a general tiling.

## The whole-plane obstruction

**Stronger theorem.** Suppose every sum of native angles of the two
species, with repetitions, totaling 1 or 2 and involving both species,
has each species contributing exactly 1. In particular there are no
such mixed sums totaling 1. If the pair tiles the plane by isometries,
one species tiles the plane alone. This applies whenever
G(A) ∩ G(B) = ℤ, since the partial totals belong to both groups.
It is enough even to assume the corresponding geometric condition
that every point incident with both species has total sector 1 of
each, counting straight incidences. The numerical test implies this
condition by subtracting a possible straight incidence first.

**Proof.** Suppose neither species tiles alone. There is a fixed L
such that every open radius L disk in every tiling meets the interiors
of both species. Otherwise, translating larger and larger disks to
the origin gives a singleton tiling by compactness. Explicitly, in any
fixed disk the number of meeting copies is bounded by the area of
the disk enlarged by the maximum diameter divided by the minimum
tile area. Order tiles by distance of their chosen interior centers
to the origin, break ties arbitrarily and pass to a diagonal
subsequence with convergent placements at each index, using compactness
of the orthogonal group. The centers at each fixed index are bounded
since enough tiles are needed to cover a large fixed disk. All copies
meeting any fixed disk have uniformly bounded indices. Hence coverage
passes to the limit, and any interior overlap would persist, impossible.
The same proof works for a sequence of partial singleton packings
covering disks of radii tending to infinity. Thus no strip of positive
width can be tiled by one species either, by stacking.

Take the interface of the two species, retaining all segments separating
different species. The tiling is locally finite by the same area bound.
At a mixed point the two colors alternate in a cyclic list of maximal
sector runs. Two changes mean a straight continuation by the sector
condition. Otherwise there are at least four changes, and **every**
run has angle strictly less than 1. Call such a point a branch.

Clip this graph to a square of side R in generic position, adding
the square frame. Avoid vertices on the frame, edges along it and
intersections at frame corners. Suppress straight valence-two vertices
except the frame corners. A loop with no retained vertices cannot
occur, as it would have to be straight throughout. Write V for the
number of branches inside, b for frame vertices including corners,
E for edges and F for faces inside the square. Then b = O(R+1)
by counting bounded-size tiles meeting the frame, each having bounded
side count. All corners of all inner face sectors are strictly convex,
including on the frame. We only need faces of degree at most four,
counting all edge incidences with multiplicity. Each such face
is a triangle or convex quadrilateral. Indeed each boundary walk
has at least three edges since the straight embedded graph is
simple and has no immediate reversals (minimum degree two).
Thus only one walk is possible, with no repeated vertex before
closing, as splitting at a repeated vertex gives two closed walks
each of length at least three. There are no isolated vertices.
The face is bounded and the angles at its corners are convex.

A face disjoint from the frame is filled by whole copies of just
one species, since tile interiors cannot cross the interface and
colors are locally constant away from it. Three or four corners
would give a singleton plane tiling by repeating the filled triangle
or quadrilateral. For a triangle double across a side by half-turn
to form a parallelogram. For a convex quadrilateral take the lattice
generated by its two diagonal vectors. Translate the quadrilateral
and its half-turn about one side midpoint by this lattice. The
half-turn mates along all four sides are present since twice the
differences of consecutive side midpoints are signed diagonals.
Each side thus has a mate on the other side. The locally finite
covering multiplicity away from edges is constant by crossing
segments transversely away from vertices, since each crossing adds
as many as it removes. Its average is one since the absolute diagonal
determinant is twice the area. This proves tiling by closure.

At most O(b) faces meet the frame by counting frame sectors. Hence

    5F − O(b) ≤ 2E,    E ≥ 2V + b,    E ≤ V + b + F − 1.

The middle bound counts degrees. The last uses Euler allowing
disconnected graphs. Thus F ≥ V+1 and 3F ≤ 2V + O(b), forcing
V = O(R+1). There must be arbitrarily large branch-free disks,
since for each fixed radius the O(R+1) disks around branches
cannot cover the interior of a large square after trimming that
radius from the frame.

Translate these branch-free disks to the origin and take a placement
limit. Within each disk the interface is a locally finite set of
disjoint straight chords. The limit interface consists of disjoint
complete lines. To see the delicate inclusion, take any point on
a positive length interface segment of the limit, in its relative
interior away from tile vertices. Points on the two sides in nearby
opposite tile interiors retain their colors under convergence.
Hence an approximating chord passes arbitrarily close to the given
point. Pass to a subsequence so its supporting line converges. No
point of that line lies inside a limit tile, since interior membership
persists. Moreover each point on the line belongs to both species
by taking points on the approximating chords and using bounded tile
indices and closedness. Thus the entire line lies in the interface.
Every mixed point is on an interface segment, including endpoints
by the sector description. More precisely, the obtained lines through
regular points follow their segments locally and therefore include
the endpoints as well. Two nonparallel lines obtained this way
would have approximating chords crossing in a bounded disk, impossible
(use common subsequences by choosing the two approximations
simultaneously, with their limiting directions forced by the regular
points). Local finiteness passes from the limit tiling itself.

The uniform radius L property rules out zero or one line. Two
consecutive parallel lines bound a strip filled by whole copies of
one species, the final contradiction.

**Scope and dependencies.** The proof of singleton tileability uses
only elementary geometry and planar counting. To infer a periodic
escape for all convex pairs also import the monohedral results as in
[the partner bound](uniform-partner-bound.md), including the external
pentagon classification. No bound on substitution size or hypothesis
of a substitution is needed for the plane statement. The finite
dissection result above does not need the plane argument.

## Residual test for groups with a larger intersection

The proof in fact excludes arbitrarily large disks in a given tiling
with no unequal mixed point, assuming neither singleton tiles.
Here the interface argument can be applied **inside** such disks,
using inscribed squares. All estimates are uniform. The placement
limit at the end needs no sector hypothesis outside these squares.
In particular a fixed positive density of unequal mixed points
is necessary, by putting disjoint fixed-radius disks inside large
squares.

One can test this requirement even when the groups overlap. List
all nonempty multisets of native indexed corners whose sum is 2,
or 1 with an extra straight incidence labeled by species. Count
a star once at each geometric point where some tile has a corner.
Label a multiset unequal if both species occur including any
straight incidence and one contributes less than 1. Require
nonnegative weights on the list, total weight one, such that

* for each species the weighted multiplicities are the same for
  every native corner slot of that species, ignoring straight
  incidences in these multiplicities, and
* the total weight on unequal entries is positive.

Necessity follows by taking a subsequential limit of normalized
counts in growing squares. Tile counts grow quadratically by
the area bounds, as do star counts by bounded valence. Only
O(R+1) tiles at the frame can affect equality of slot counts.
The disk argument ensures strict positivity survives the limit.
Failure of this finite linear test thus suffices for singleton
tileability whenever a tiling exists. Passing leaves both local
realization and global extension open. A stronger necessary test
could retain the cyclic order and match the endpoints of seams,
but would need to account for all possible side subdivisions.
