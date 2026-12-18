# Multiplying rows with variable diagonal contacts

18 December 2026. **[Adversarially reviewed](../reviews/junction-binary-independent.md)** for the construction, sharpness and template exclusion.

The seven configurations below give a translation-free plane tiling by
four unmarked convex polygons. One hexagon tiles periodically by itself.
The same two-species proposal fails throughout a family of modified
junctions, including arbitrary whole-cell dissections. No obstruction is
claimed for polygons crossing these cells.

![Finite window, four shapes and a periodic escape](../figures/multiplier-junctions.svg)

## A row word visible in the junctions

Put α₀ = 12/11. To move up one row use

    α ↦ 2α     for 1 ≤ α < 3/2,
    α ↦ 2α/3   for 3/2 ≤ α < 3.

This permutes [1,3). To move down, multiply by 3/2 below 2 and
divide by 2 otherwise. The orbit has no repetitions, since the ratio
after r positive steps is 2ʳ/3ˢ with 0 ≤ s ≤ r. All row parameters
are rational. At integer site (i,j), the digit

    d(i,j) = floor((i+1)αⱼ) − floor(iαⱼ)

is 1, 2 or 3. Retain the single bit e(i,j) = 1 if d ≠ 3 and 0 otherwise.
The density of zeros on a row is max(0, αⱼ−2), by telescoping over
intervals of length N, with error at most 1/N. When αⱼ>2 its successor
is below 2, so consecutive rows cannot both contain zeros.

This is a row-multiplier scheme related to the
[earlier carry argument](row-multiplier-density-gate-luna-2026-11-21.md)
and [Kari's Wang tiles](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf).
Here the output need only distinguish digit 3 from the other two. No
external theorem on aperiodicity is used and no priority claim is made.

## Geometry and coverage

At site S = (10i,10j) define points A=S+(−e,e), B=S+(e,−e). Replace an
ordinary four-way junction by the edge AB when e=1. In a lattice cell
read flags in the order SW, SE, NE, NW. Use the counterclockwise polygon

    A_SW, B_SW, A_SE, B_NE, A_NE, B_NW,

suppressing duplicate consecutive points. Its diagonal contacts are
whole edges. A lattice vertex with e=0 stays four-way. The site in the
SE corner of one cell can also be the center of the diagonal that
separates two other cells.

All corners in the following table are relative to the SW lattice site.
Half-turn about (5,5) exchanges the two words on each paired line.

| Flags | Coordinates of the first word |
|---|---|
| 0011, 1100 | (0,0) (10,0) (11,9) (9,11) (1,9) |
| 0111, 1101 | (0,0) (9,1) (11,9) (9,11) (1,9) |
| 1011, 1110 | (−1,1) (1,−1) (10,0) (11,9) (9,11) (1,9) |
| 1111 | (−1,1) (1,−1) (9,1) (11,9) (9,11) (1,9) |

These are all possibilities because at least one of the two rows is
entirely ones. All seven occur in the sample below. The replay checks
strict positive cross products against all other vertices of each side.

Topologically, split the indicated square-grid vertices into pairs
inside disjoint disks. At a split site A meets the western and northern
edges plus AB, and B meets the eastern and southern edges plus AB.
This defines an abstract plane of polygonal disks. Map them to the
displayed polygons with affine edge parameters and extend across each
interior by triangulation. Along any old grid edge both cells use the
same segment with opposite traversal, as do the two cells meeting
along a new diagonal. At a vertex the positive angles sum to a multiple
of 2π by successive matching rays. There are three or four angles,
each strictly less than π, so the sum is 2π. Thus the map is locally
a homeomorphism. It is proper since every image cell is within a fixed
distance of its indexed lattice site. A proper local homeomorphism
onto a connected plane has open and closed image and is a covering
(the fibers are compact discrete sets). Simple connectivity gives one
sheet. This proves existence with no uncovered areas or overlaps.

## Absence of translations in this arrangement

There are infinitely many j>0 with αⱼ>2. Otherwise eventually a parameter
in [1,3/2) doubles into [2,3) and must land at exactly 2, possible at
most once. Remaining forever on the other branch is impossible as it
decreases geometrically.

The four-way vertices of the construction are exactly the zero sites.
Any translation preserving the tiling must take such a vertex to another,
so has vector (10p,10q) for integers p,q. A positive row density of
zero sites determines αⱼ exactly. Preservation of this density implies
q=0 by absence of repeated parameters. For p ≠ 0 all the densities
must be multiples of 1/|p|, impossible since infinitely many distinct
positive densities occur. Thus this tiling has no translational symmetry.

The all-ones hexagon also tiles alone, with periods (10,0) and (0,10),
by the same coverage proof applied to the constant array. The geometry
does not force the multiplier.

## Four is optimal for this binary junction field

Allow any independent lattice vectors U,V in positive orientation.
Translate the origin so the unsplit point has offset zero. Let the
two split offsets be arbitrary vectors A,B. Preserve the incidence,
all seven words and strict convexity in the stated cyclic order.
Write S=U+V and D=B−A. The full hexagon has consecutive edges

    D, U−D, V+D, −D, −U+D, −V−D.

Strict convexity implies det(D,U)>0 and det(D,V)>0, so det(D,S)>0.

Suppose all three hexagon words were congruent. The SE and NW
single-zero variants change one vertex of the full hexagon by −A or
−B. In each case its two adjacent vertices differ by ±S. Equality of
areas requires det(A,S)=det(B,S)=0, impossible. Here the area change
when moving one vertex by Z is half the determinant of Z and the
next vertex minus the previous one, by the shoelace formula.

Suppose all four pentagons were congruent. Compare 1101 with 1100,
changing the NW vertex by −B between S and A. Compare 0111 with 0011,
changing the SE vertex by −A between zero and S+B. Equal areas give

    det(B,S−A)=0,    det(A,S+B)=0.

Both det(B,S) and det(A,S) would equal −det(A,B), again impossible.
The lower bound of two pentagons and two hexagons holds even allowing
reflected congruences, shear of the lattice, and asymmetric split points.

## Repair tested with both diagonal orientations

Retain a fixed lattice but allow each vertex to have state +, − or 0.
State + inserts a contact between the SW and NE cells as before.
State − inserts a contact between SE and NW instead. State 0 stays
unsplit. Each state has fixed offsets relative to the lattice vertex,
one point for 0 and two points for each split state. Thus a cell word
determines the polygon by translation. The test allows arbitrary offsets
subject to this incidence producing strict convex polygons in consistent
orientation, with no collapsed sides or additional flat corners.
At the original cell level the prescribed edges match whole edges.
There is no restriction on other placements or on partial contacts
within a proposed dissection.

For k=2 use the previous multiplier. For k=1 replace the threshold
by 3 and the downward multiplier by 1/3 on [1,6). Both cases use
threshold 3/k and downward multiplier k/3. Write n/m for the chosen
multiplier in lowest terms, a and b for the current and next digits,
and define

    cᵢ = n floor(iαⱼ) − m floor(iαⱼ₊₁).
    n a + cᵢ = m b + cᵢ₊₁.

At (i,j) allow **any function of (n,m,a,b,cᵢ,cᵢ₊₁)** to choose the
junction state. The earlier one-bit construction is a special case.
All such choices fail to force aperiodicity. Only the states occurring
in the following finite window are needed for this implication.

For −40 ≤ i < 40, 0 ≤ j < 70 take the labels just defined, and use
every 2 by 2 block wholly inside that window. For a state word (a,b,c,d)
ordered SW, SE, NE, NW, the following are sufficient periodic escapes.

1. If a≠+, b≠−, c≠+, d≠−, the face is a quadrilateral. Any convex
   quadrilateral tiles periodically by half-turns about edge midpoints.
   Around each vertex the four corners fit in cyclic order, giving
   a plane development, and two successive half-turns give translations.
2. If all four states are the same, repeat the entire word constantly.
3. If both (x,x,y,y) and (y,y,x,x) occur, alternate constant rows x,y.

For the last two escapes every required face is a translate of a
polygon already present. The state at each site specifies the endpoints
of all incident edges independently of its neighbors. The same local
degree and properness argument used for the displayed construction
therefore gives a plane tiling in each case. The period is U along a row.

Any dissection into finitely many whole tiles confined to each such
parent inherits an escape. Pick one actual dissection per parent word
and repeat by the isometries of that escape. This holds even when the
original dissections depended on context and even if their subdivisions
along a seam were different. The resulting partial contacts are allowed.
A repair would have to cross a parent boundary or change another
hypothesis, for example by letting the offsets depend on more than the
junction state.

## Exact computation and replay

| k | distinct labels | distinct blocks | assignments killed by 1 or 2 | remainder killed by 3 |
|---|---:|---:|---:|---:|
| 2 | 17 | 160 | 129,140,153 | 10 |
| 1 | 22 | 142 | 31,381,058,657 | 952 |

The [producer](multiplier_junctions.py) orders labels by decreasing
frequency among distinct block words. It assigns all three signs to
each next label. At the first completed quadrilateral or constant word
it counts all 3^r remaining choices, where r is the number of unassigned
labels. At a leaf it requires a pair of reversed row words. Total counts
are checked against 3^17 and 3^22. No symmetry reduction, random seed
or resource cap is used. The same script checks the seven binary
polygons, all interior edge pairings away from the sample boundary
and the four classes by cyclic squared-distance matrices in both hands.
It verifies the exact SVG output. Use --write to regenerate the figure.

The [separate SMT check](multiplier_junctions_check.py) reconstructs the
row labels without importing the enumerator or reducing fractions.
It omits the determined last carry. A three-valued integer per label
must avoid the quadrilateral test. For each unordered pair of unequal
junction states a Boolean permits only one direction of a constant-row
transition. Constant blocks are forbidden. This is equivalent to
avoiding all three escapes. Z3 reports UNSAT in both windows.
These are finite-domain checks with no timeout, in locked Python 3.12.16
and Z3 4.16.0. No external hostile audit is implied by the second encoding.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/multiplier_junctions.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/multiplier_junctions_check.py
```

Exploratory pose fitting on unrelated free cell angles and auxiliary
mask scans were discarded. No conclusion relies on those probes.
