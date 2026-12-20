# Dualizing the rotating triangle patch after exchanging diagonals

19 December 2026. **Finite obstruction, internally checked.**
[Independent review](../reviews/rotating-dual.md) passed. This tests the question in the
[literature record](../literature/two-convex-primary-boundary-2026-10-19.md)
using the rotating source from the [fusion sweep](../searches/pinwheel-sweep.md)
and an abstract dual as in the [Penrose test](flip-dual.md). No priority claim.

## Construction and result

Take the depth-four patch of the rotating triangle substitution. Retain the
T junctions as vertices. Remove each hypotenuse shared by two triangles.
The resulting cells are rectangles or kites with zero, one or two extra
boundary vertices at T junctions. Keep all cell boundaries, then choose
any noncrossing subset of diagonals in each cell. Work combinatorially, so
a diagonal between the neighbors of a straight vertex is permitted. It is
drawn as an arc inside the cell.

Apply just one uniformity hypothesis. For the rectangles with **exactly one**
T junction, choose the same dissection up to isometries of the cell with its
T vertex. Independently impose the same condition on the kites with exactly
one T junction. At each occurrence any symmetry may be chosen. All cells
with zero or two T junctions remain completely independent.

Use one dual polygon per complete source vertex, one side per incident
edge, and a meeting of the dual polygons at each face of the dissection.
We retain only the cyclic incidence orders, with no center or edge directions
prescribed. For the metric claim require a whole-edge realization with
the specified meetings, permitting both hands of each polygon.

* If the complete degrees are at least five and take at most two values,
  those values are **five and six**. Both occur.
* The one-T rectangle must have one diagonal from the T vertex to a
  vertex of the opposite long side. The one-T kite must have two
  diagonals, one of which **skips the T vertex**, joining its neighbors.
  Thus genuine straight-line dissections in the original coordinates
  cannot work. Even abstractly, imposing uniformity also on the two-T
  kites makes the degree test fail.
* In the remaining abstract case the numbers of corners used at meetings
  of four or more tiles vary by at least two among copies of **each**
  polygon. In particular at least two indexed corners of each shape must
  be usable both at triple meetings and at meetings of higher valence.
* A realization by an aperiodic pair must have **an acute angle** on
  at least one of the polygons. This conclusion needs no matching
  restriction on the lengths.

The restriction to degrees at least five loses no aperiodic pair. Every
triangle and quadrilateral tiles periodically by itself. A triangle doubles
to a parallelogram, and half-turn copies about the four edge midpoints
of a convex quadrilateral complete a periodic tiling.

The hypotheses matter. The [finite witnesses](../certificates/rotating-dual.txt)
give the following two degree assignments. The second drops the one-T
uniformity condition while requiring genuine full triangulations.

| Test | Pentagons | Hexagons | Heptagons | Triangular faces | Quadrilateral faces |
|---|---:|---:|---:|---:|---:|
| Uniform one-T cells, abstract | 265 | 107 | 0 | 545 | 150 |
| Independent choices, straight | 197 | 0 | 175 | 845 | 0 |

Counts of polygons use only complete fans. Counts of faces include the
whole paired region. Neither witness establishes a metric realization
or an infinite tiling.

## Reconstructing the finite test

Use the [exact patch generator](../searches/pinwheel_closure.py) with
`pieces(4,'native',True)`. This uses the (2,1) to (4,0) diagonal in the
central rectangle of the dissection of the triangle with vertices
(0,0), (5,0), (4,2). The generator maps this dissection to the triangle
(0,0), (2,0), (0,1) and repeats by the similarities determined by the
right corner and the two distinct leg lengths. The result has 625 triangles.
Split each edge at the incident endpoints using exact rational coordinates.
Pair across the hypotenuses of squared length 5 in units where a short
leg has length one. Ignore triangles without a partner. There are 300
pairs. The complete fans are found by traversing the successive boundaries
at a vertex until they close. There are 226 fans of three cells and 146 of
four. Ignoring open fans keeps the test necessary in any extension
preserving this patch and these pairings.

For reproducible indexing, take the lexicographically least list of
squared pair distances times five over cyclic orders in either direction.
The pairs are taken in order 01, 02, ..., 12, 13, .... In increasing
order the six resulting types are

| Index | Shape | T vertices | Count |
|---|---|---:|---:|
| 0 | kite | 2 | 36 |
| 1 | rectangle | 2 | 8 |
| 2 | rectangle | 1 | 95 |
| 3 | kite | 1 | 62 |
| 4 | kite | 0 | 34 |
| 5 | rectangle | 0 | 65 |

For the two constrained classes, the signatures are
`5 10 10 5 5 25 20 20 25 5` and `5 10 13 5 5 16 20 5 25 20`,
respectively. Vertex 0 is the T vertex in both. Each cell has m = 4,
5 or 6 boundary vertices. List every subset of at most m − 3 diagonals
with no interleaving endpoints. Split the cycle along those diagonals.
A corner contributes one unit to its final degree for each resulting face
containing it. In a closed fan the sum gives its dual polygon's side count.

For uniformity use the lexicographically least vector of these contributions
over all orders attaining the signature. A common vector is necessary
for a common dissection up to congruence. Keep all dissections with that
vector, even if they might be inequivalent. Types 2 and 3 give seven and
eleven choices. For each of the 77 pairs test the following separately.

1. All complete degrees are at least six.
2. All complete degrees are in {5,n} for each n = 5 through 16.
   There are at most four incident cells and at most four contributions
   per cell. The n = 5 test also covers any unused larger degree.

Use one domain of available dissection rows per cell. At a complete fan
form the Cartesian product of the available contributions from its incident
cells. Retain only tuples satisfying the degree test. Delete each row whose
contribution has no support in the retained tuples, repeating at affected
fans. An actual solution survives every deletion. The
[direct checker](../searches/rotating-dual-check.py) obtains empty tables
in all cases except n = 6 with vectors

    type 2    2 1 1 2 1
    type 3    1 3 1 2 2

The first is diagonal 03 up to symmetry. The second gives 13 and 14,
with 14 the chord across vertex 0. For the extra uniformity test, iterate
over all canonical vectors of type 0 using the surviving case. Every choice
fails.

For variability use two contributions at each incidence, the degree
contribution and the number of incident faces larger than triangles.
For either d = 5 or d = 6 independently, require that all degree-d
vertices have their second total in [a,a+w] for w = 0,1,2 and every
integer a from 0 to d − w. No interval of width zero or one survives.
For width two only [0,2] survives propagation. The latter is a necessary
test, with no feasibility assertion. The range bound proves the indexed
corner statement by subtracting the sums of the indicators of higher
valence on two copies.

## Angle obstruction

Suppose all interior angles are at least 90°. Only triples and quadruples
can meet. All quadruple corners are right, and at most one right corner
occurs at a triple since a native angle is strictly less than 180°.
Variability forces at least two right corners per species. Adjacent right
corners on a pentagon give a [periodic singleton](pentagrid-pentagon-angular-reduction.md#the-adjacent-supplementary-escape).
Thus for an aperiodic pair the pentagon's right-angle indicators read
10100 up to symmetry. The hexagon has two or three rights by its angle
sum of 720° and strict convexity at native corners.

For each of the six binary hexagon words up to rotation and reversal,
use one variable per complete source fan. Its rows are either polygon's
word, read cyclically in either direction and cut into nonempty consecutive
pieces, one per incident cell in counterclockwise order. The lengths of
these pieces are the degree contributions. For a cell with all vertices
complete and any available dissection, a piece at its corner must give
one letter per incident face in order from the outgoing to the incoming
cell edge through the interior. Exclude faces of size above four and
impose the right-angle constraints above on each face. Ignore cells
with incomplete vertices. Delete any fan row whose piece has no supporting
completion in the cell, repeating as before. The checker uses depth-first
search over the other pieces to find a support, trying every allowed
dissection. Only 001011 survives for the hexagon.

Its three remaining angles total 450°. Any two at different native indices
therefore sum to more than 270°. At least two of the three exceed 135°,
since the third is strictly below 180°. Label the smallest by 3 (break ties
arbitrarily) and the other two by 2. At a triple a 2 cannot meet a 3 or
another 2, even if the two copies use the same index, since a repeated 2
also sums to more than 270°. A repeated 3 remains unrestricted. Repeating
the support check with these extra exclusions gives a contradiction for
each of 321211, 231211 and 221311. This exhausts the nonacute case.

## Replay and limits

Run with assertions enabled in the locked environment, Python 3.12.16.
The first command verifies both witnesses and all exclusions without
a solver. The second regenerates the witnesses using OR-Tools CP-SAT
9.15.6755, one worker and seed zero. It imposes the degree equations
with a table of allowed dissection indices and contributions per cell.
For the straight triangulations each triangular face must have positive
signed area. Each line in the certificate gives n and a hexadecimal
byte per cell in generation order. The byte indexes the noncrossing
subsets sorted first by size, then by lexicographic diagonal list,
numbering vertices counterclockwise from the least coordinate pair.
Both computations completed with no time limit.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/rotating-dual-check.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/rotating-dual-find.py

Earlier CP-SAT probes at other depths, partial angle tests, timed jobs and
a terminated larger table encoding are discarded reconnaissance. No
conclusion uses those runs. A remaining direction is to allow the one-T
diagonals to depend on adjacent cells, as the straight pentagon–heptagon
witness requires. The acute pentagon–hexagon case is also open. Neither
the rotations of the original triangles nor the finite incidence tests
force rotations in all tilings by any two unmarked shapes.
