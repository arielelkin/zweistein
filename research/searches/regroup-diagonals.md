# Convex unions of Penrose quarter-rhombs

19 December 2026. **Finite computational exclusion, awaiting independent
review.** The proposed construction was to regroup a Penrose source
without preserving any particular site as a tile vertex. This allows
crossing arbitrarily many old contact types in one construction,
swallowing vertices and selecting either or both diagonals independently
on every rhomb. The angular sectors come from the source geometry.

## Scope

Take the 430 complete unit rhombs of the [five-step sun](penrose_spoke_geometry.py)
and divide each into four triangular atoms by its two diagonals. In
a source containing these rhombs, group atoms into convex polygons of
diameter at most 4. Every original atom belongs to exactly one polygon.
Use at most two congruence classes, allowing arbitrary isometries.
There are no restrictions on how often a class occurs or how different
occurrences of one class are assembled. Partial contacts between the
polygons and straight-through source vertices are allowed.

In this domain there is no grouping that could yield an aperiodic pair.
After rejecting shapes with elementary periodic tilings, even covering
the 460 atoms with at least one vertex at radius at most 5 is impossible.
The only property of the surrounding source needed is that no tile
meeting this condition can leave the 430-rhomb patch. Indeed that tile
is contained in the radius-9 disk by the diameter assumption. This disk
is interior to the patch by the [source seam check](penrose_spoke_geometry.py)
and the following estimate. The outer regular decagon has apothem
φ⁵ cos(π/10) greater than 10, with φ=(1+√5)/2. Each unmatched triangle
has its base on that boundary and both legs of length one, so it lies
within distance one of the boundary. The finite cover result also
makes sense independently of any plane extension of this source.

This differs from the [point-mask test](penrose-chord-cloud.md) in both
directions. The positions of genuine corners need not form complete
site classes, but sides must trace chains of atom edges. No assumption
that such a grouping could be decoded is used. It already fails to
exist at this diameter.

## Procedure

The [producer](regroup_diagonals.py) uses the source and arithmetic of
[penrose_chord_cloud.py](penrose_chord_cloud.py). An integer vector
(a,b,c,d) represents ((a+bφ)/16, (c+dφ) sin(π/5)/16). Squared lengths
are stored as pairs (u,v) representing (u+vφ)/1024. Determinant signs
reduce to signs in the real quadratic field after discarding a positive
factor. Every atomic edge direction is a multiple of 18° because the
rhomb diagonals bisect angles. All 20 oriented directions occur. Trace
each directed chain of collinear elementary edges from each vertex up
to length 4, using every possible stopping vertex. This gives 14,160
directed segments.

Enumerate polygon boundaries counterclockwise, starting at their least
vertex in an arbitrary total order. Each next direction must advance
by 1 to 9 steps, with less than 20 steps so far from the initial
direction. At closure require the remaining turn to be 1 to 9 steps
and at least five vertices in total. Check every new vertex against
the diameter bound with every previous vertex. For a nonclosing edge
after the first, the starting vertex must lie strictly to the left.
Each convex union satisfying the bounds gives such a circuit since
its genuine corners are graph vertices. Conversely a closed circuit
whose edge directions make one strictly increasing revolution, with
all turns less than π, is convex. For any one of its directed lines
the heights of successive vertices first increase and then decrease
back to zero by the signs of the sines of their relative headings.
Hence every nonincident vertex is strictly on its left.

For each atom choose a path in the dual graph from its interior to
the exterior, crossing edges in their relative interiors. Breadth-first
parent pointers point toward exposed edges. Record on each primal
edge the bit set of atoms whose path crosses it. This is obtained by
propagating subtree bits in reverse order. The exclusive-or of the
edge masks on a polygon boundary equals its interior atom set by
crossing parity. The exposed edges of this patch lie outside the
radius-9 disk. Only cycles containing a protected atom are needed.

Group by the cyclic list of pairs of squared distances to the next and
second-next vertex, minimized over starts and hands. These data fix
all edge lengths and interior angles by the cosine law and therefore
the convex polygon up to congruence. Reject triangles and quadrilaterals
in advance. Also reject pentagons with an adjacent supplementary pair
(the two flanking edges are parallel), and centrally symmetric hexagons.
For the pentagon, joining a half-turned copy across the shared side
of the supplementary pair yields a centrally symmetric convex hexagon
after flattening both seam ends. These hexagons tile by translations,
as in the [central hexagon argument](penrose-chord-cloud.md). A periodic
singleton is allowed by the problem definition.

Of 87,703 cycles, 1,215 classes occur through the protected atoms.
The elementary omission tests remove 223 pentagon and eight hexagon
classes. Of the 984 remaining classes, 192 have five sides, 457 six,
225 seven, 97 eight, ten nine and three ten. Try every unordered pair
with repetition, discarding a pair if the union of all its placements
misses a protected atom. Ordering classes by decreasing total coverage
allows stopping when the sum of two coverage counts is too small.
The resulting 43,086 pairs enter exact cover. Branch on a remaining
protected atom, trying every placement covering it and disjoint from
all spent atoms, including those outside the protected set. A zero
choice count kills a branch. A single option may be used immediately.
The search closes after 164,850 calls with no cover. This conclusion
includes the possibility that only one of the two shapes occurs near
the origin.

## Replay and limitations

Run from the root with the locked arisearch environment, Python 3.12
and SageMath 10.9. No solver, random choices or timeout. The diameter
4 run completed. The [transcript](../certificates/regroup-diagonals-4.txt)
records counts, without an independent UNSAT certificate.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/regroup_diagonals.py 4

An exploratory diameter 6 run on the same board was interrupted and
discarded. Its smaller protected disk leaves the extension of a local
cover unresolved. Exploratory line-length measurements were also
discarded. There is no reduction of arbitrary diameter to this test.
A changed construction could use noncentral cuts, or first establish a
larger-scale grouping by transporting the source through substitution.
No plane tiling or priority claim follows.
