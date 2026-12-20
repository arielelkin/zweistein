# Two convex pentagons that force a square of twelve

19 December 2026. [Independently reviewed](../reviews/quarter-notch.md).
No priority claim. [Exact check](../searches/quarter_notch.py) and
[drawings](../certificates/quarter-notch.json). The two atlas IDs are
`quarter-notch-square` and `quarter-notch-checkerboard`.

**Theorem.** For the following two unmarked convex pentagons, every
plane tiling, with any isometries and contacts, partitions canonically
into congruent squares of twelve pentagons. The minimum number of
pentagons modulo a rank-two translation lattice is **12** with
unrestricted contacts and **24** if the tiling must be edge to edge.
Both minima are achieved. Each square can be flipped independently
in the unrestricted problem. Thus this pair fails the aperiodicity
condition in the [research problem](../../research-problem.md).

## Coordinates and forced triples

Use these points in the indicated units.

    j       x       y
    0       0       0
    1     225     300
    2     -75     525
    3    -375     300
    4    -600     600
    5    -951     132
    6     -75    -525
    7     225    -300
    8    -250       0
    9    -375    -300

Write vⱼ for point j. Define P by the sequence of point indices
0,1,2,3,8 and Q by 4,3,8,9,5. Number their **corners** 0–4 and
5–9 respectively in these orders, independently of the point numbers.
Side i goes from corner i to its successor within the pentagon.
The ordered side lengths are

    P   375 375 375 325 250
    Q   375 325 325 720 585

so neither pentagon has any nonidentity symmetry. The checker verifies
strict convexity, lengths and these lists of possible angular sums,
with digits denoting corner multisets.

    π      11 19 25 38 99
    2π     002 136 369 447
           1111 1119 1125 1138 1199 1259 1389 1999
           2255 2358 2599 3388 3899 5788 9999

Every angle exceeds π/4. The list therefore requires only multisets
of sizes 2 through 7. Use the dot product and absolute determinant
of the two rays as the real and imaginary parts of a positive
multiple of the unit angle. Multiply successively, counting crossings
between the argument intervals [0,π) and [π,2π). Each step is less
than π, so this counts completed half turns exactly, including an
arrival on either real half-axis. A real product after one or two
crossings gives the respective list. At a tiling vertex one straight
sector at most is possible, so the two lists cover all cases.

Side 4 of each P has both endpoints at full vertices. At a full
vertex all incident tiles have native corners there. The opposite
bank along that side therefore consists of whole native sides,
and 250, the shortest length, forces another side 4. The lists force
the two corners 0 to coincide and the two corners 4 to coincide.
These copies are mirror images. Their two corners 4 require Q at 7.
Both sides of that Q at 7 have length 325, just like the adjacent
P sides, so these contacts are whole.

Conversely every Q belongs to such a triple. The ends 6 and 7 of
side 6 can only occur at full vertices, and 325 is less than twice
the shortest side. Its whole mate at corner 6 must have corner 3,
since neither 1 nor 9 has an incident 325 side. The other end then
has corner 4, as required. This partitions the tiling, even if a
single species was initially permitted. Each cluster consists of P,
its reflection in the horizontal axis and Q, in the coordinates
above up to isometry. Its outer boundary is v₀ through v₇ in order.
The point v₉ is flat on v₅v₆. The three interiors are disjoint,
with exactly the shared sides described above.

## The two corners that could enter the notch

At v₀ the third corner in 002 belongs to another cluster and is
at its v₂ or v₆. The corner fills the whole opening. After normalizing
the receiving cluster, there are just two choices of hand for each
possibility. The exact local test below rules out v₆ in both hands.

For each of those two initial pairs, inspect the vertices of the
placed pentagons, including vertices lying on other sides. At a point
list all occupied sectors in counterclockwise order, including a half
plane at a side interior. Select an uncovered gap of width strictly
between 0 and π. Its clockwise boundary ray must be the start of
the sector of a new cluster, at a **convex corner**. Indeed the
tiling is locally finite by area and diameter. A straight or reflex
sector cannot enter this gap, and the next sector along the ray
must fill a positive angular interval. The available corner indices
are 1,2,4,5,6,7. Try both hands at each. The location, ray and hand
determine the isometry uniquely. Reject a placement only for positive
interior overlap of two constituent convex pentagons. This is decided
by the separating axes perpendicular to their edges, allowing equality
on a separating line.

The [script](../searches/quarter_notch.py) orders rays by half-plane
and determinant, tests a strict gap by positive determinant between
consecutive occupied sectors, and uses the gap with fewest surviving
placements. At depth zero it must exhibit a gap with no placement.
The exhaustive trees refute the two initial pairs at depth at most
three, seven nodes each including their initial nodes. A depth limit
without a local contradiction would fail the check. All rotations
here align vectors of rational norm, inherited from the integer side
lengths, with exact square roots checked in the calculation.

## Why four clusters close

Direct an arrow from the cluster supplying v₂ to the cluster receiving
it at v₀. Every cluster has one predecessor and at most one successor.
Put a supplying cluster in the stated reference position. With
points written as complex numbers, either possible receiving copy
has the placement

    T(z) = v₂ − i z        or        S(z) = v₂ − i conjugate(z).

These are obtained by matching the two bounding rays at v₂. If
an arrow reverses hand, the next cluster along another arrow would
then have placement S followed in local coordinates by T or S,
i.e. S∘T or S∘S. Both overlap the original in positive area,
as checked directly. Thus no arrow followed by another can reverse
hand. Equivalently, on the infinite backwards walk from any cluster,
every arrow except possibly the last preserves hand.

The map T is a quarter turn about v₁. Four successive hand-preserving
arrows return to the same cluster. In the backwards walk the four
arrows just before the last thus return to their starting cluster.
Uniqueness of the successor forces the last arrow to stay on that
four-cycle too. Hence every cluster belongs to a unique four-cycle.
This needs no recurrence, positive-frequency assumption or prescribed
lattice.

The four images under the powers of T fill exactly the square with
corners in clockwise order

    (−951,132)   (57,1476)   (1401,468)   (393,−876).

The check verifies containment, pairwise interior disjointness and
the area identity. There are no interior gaps because the union is
closed. The side length is 1680. All interior seams are whole, and
each side of the square in this traversal consists of the three
native lengths 585,375,720 in that order. The reflected square
reverses this order.

## Sharp translation counts

Every translation preserving a tiling preserves the recovered triples,
arrows and squares. A translation fixing a square is zero. Therefore
a rank-two lattice of periods has twelve pentagon orbits for each
square orbit. Translating one square along its two sides realizes
twelve, using partial contacts.

If there were just one square orbit and all contacts were whole,
every square would be a translate of the reference square up to
one common isometry. Along an entire side, the facing squares
present the reversed cyclic order of the three lengths. Even if a
square corner on the opposite bank interrupts the side, the same
cyclic order continues across it. Each neighboring square occupies
a length-1680 interval on this supporting line, with no gaps or
overlaps of interval interiors along the shared side. Thus no shift
can give three successive whole matches, since the lengths are
distinct and reversal changes the cyclic order. This excludes one
square orbit. Reflecting successively in the sides gives a checkerboard
of the two hands, with whole matches everywhere and two square orbits.
The two periods are the diagonals of the square.

The [drawing data](../certificates/quarter-notch.json) use an orthogonal
coordinate change sending the first side to the positive horizontal
axis and the square into the first quadrant. The script checks internal
matches and all 120 directed sides of the second repeat modulo its
period lattice. Use the locked Python environment with assertions
enabled, no solver, seed or time limit.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/quarter_notch.py

Append `--write` to regenerate the two records. The exploratory searches
for small maps, numerical neighborhood tests and a first attempt that
aligned an outgoing ray instead of the incoming one at v₂ are discarded.
The proof uses only the exact computations above. The angle lists and
the small overlap trees depend on these particular coordinates.
