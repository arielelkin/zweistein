# Independent review of the opposite-cut row model

18 December 2026. **Verdict: valid. Both the primary search and alternate constraint solver replay completed.**

## Row restriction

Use genuine rectangle cuts and the whole-edge trivalent limit of the reviewed hexagon reduction. Suppressing defects by limits also allows exactly one right corner per star. Each hexagon has two right corners and each trivalent star has at most one. For tiles a bounded distance from a large square, all three full-corner incidences per vertex and all six incidences per face are counted up to a boundary error linear in the side of the square. The same count for right incidences shows that missing-right stars have only linear count. For any fixed radius, their disk neighborhoods cannot cover a sufficiently large square. Center growing clean disks and take a placement limit, preserving whole edges and the corner stars. Three right angles do not fill the star. Two right and one strictly obtuse give less than a full turn. Hence the stars contain exactly one right corner. Its opposite on the same tile is also right. Index a cell by (i,j) with positive edge directions D0=(1,0), D1=(0,1), D2=(-1,1). Corner k sits between edges k−1 and k.

Write a,b,c for indicators of right corner pairs (1,4), (3,0), (5,2). Opposite equilateral dual triangles give a+Xb+Yc=1 and c+Ya+(Y/X)b=1, with X,Y the two translations; every face gives a+b+c=1. Substitution gives (X−1)b=−(Y−1)c=(Y/X)(X−1)b. Integrate along i+j to write b=f(i+j)+g(j), c=−f(i+j)+k(i), a=1−g(j)−k(i). If both summands of any indicator were nonconstant integer functions, their independent arguments would give a range of width at least two, contradicting binarity. At most one among f,g,k varies. Rotating the indexing directions puts the variation between rows j, with c identically zero unless all indicators are constant; constant solutions also rotate into a or b rows. Thus each row has a single right-corner pair, either (1,4) or (0,3).

## Direct check of length and angle equations

In row type 0 the native directed sides are east axial, north axial, northeast cut, west axial, south axial, southwest cut, in that order. The cut names identify the box corners removed. The poses k have half-turn involution k^1, diagonal swap k^2, and species bit k&4. Their bottom axial length is X[k], left length is X[k^2], southwest cut length is Z[k&5], and southwest cut horizontal leg divided by vertical leg is A[k]. The northeast data are the southwest values at k^1. In row type 1, send side e to 3−e; this is a reversal of cyclic order, realized by a reflection. It sends a native corner k to 4−k, so corner 1 and corner 3 swap while corner 5 stays fixed. The native side-opposite operation on labels is ^1 in either row type.

For the triangle (a,b,c) at (0,D0,D1), a,b are the same row type. Its three corners are 1,3,5. If the row type is 0 then a has the right corner, b has exterior angle arctan(1/A[b^1]), and c has exterior angle arctan(A[c]) in either upper row type. The exact test is A[b^1]=A[c], across D2. If the row type is 1 then b has the right corner, a has exterior angle arctan(1/A[a^1]), and c has exterior angle arctan(A[c]). The test is A[a^1]=A[c], across D1. The down triangles are these checks after half-turn reversal. Consequently the slope comparison is required on D1 unless both row types are 0, and on D2 unless both row types are 1. This includes mixed axial/slanted contacts. No rational-angle assumption is necessary. A successful periodic assignment has matching lengths and full links, so the reviewed flat honeycomb development gives an exact tiling. The two independent index periods act by translations: these shifts preserve cyclic edge-slot order, so the developed movements are orientation-preserving, and a rotation fixing a point cannot act as a free index shift of infinite order with locally finite bounded tiles. The two translations are independent because a discrete subgroup of collinear translations has rank at most one, whereas all nonzero index shifts move tiles. Packing gives the required discreteness.

## Enumeration audit to date

Every axial equality pattern is covered by the canonical partition and the 32 native state relabelings. These permutations commute with both low-bit involutions and preserve row type. They act consistently on the slant-length classes and slope classes. Given an axial pattern, the four slant slots take any existing label or the one next fresh label. This includes all axial/slant equalities and preserves all slant-slot identifications. The two slope labels at k and k^2 are reciprocals, so their equality partition is invariant under ^2; enumerating every invariant partition relaxes further restrictions harmlessly.

For the period finder inherited from the earlier eight-state case, shear the index basis by mapping its (1,0) to D0 and its (1,1) to D1. Its two triangle tests then have exactly the vertex order used above. A fixed-point deletion is safe if a deleted edge cannot extend on one of its two sides to a permitted triangle, since any entire tiling retains those triangles at every iteration.

The current final script uses direct edge tests instead of the earlier
triangle-based finder. I checked the wrapped cell indexing against the
index lattice generated by (m,0) and (−r,n), including loops in area-one
quotients. For open patches its boundary test includes exactly the
positive-direction edges with both endpoints in the 5-by-5 square.
The deletion iteration checks the two triangles on every edge and hence
preserves each valid plane assignment throughout. Removing mixed-free
tables is safe by the earlier same-role theorem, since switching row
types across either D1 or D2 would give a mixed contact.

The primary replay completed with 150,574 length extensions and 148,924
having overlapping axial and slant pools. Of these 54,178 had nonempty
length-pruned relations and 2,176 retained a mixed edge. The 1,532
remaining angle-refined inputs with a mixed edge after pruning split
into torus areas 2 (305), 4 (1,092), 6 (86), 8 (40), 12 (1) and failed
5-by-5 open patches (8). Accordingly all plane-tiling pairs in the stated
opposite-cut rectangle family have a periodic alternative with at most
twelve faces per cell. The enumeration overincludes unrealizable metric
patterns and gives no evidence that twelve is sharp. No new concrete
metric or drawing is claimed.

## Alternate replay

The alternate replay reran the shared relation generation and pruning,
substituting an independent minimum-domain branching solver. It
constructs each quotient or patch explicitly, intersects the constraints
for multiple edges between the same cells, and handles self-edges by
filtering the single-cell domain. After propagating both directions of
every constraint to arc consistency, it exhausts branches on a
cell with the smallest remaining nonsingleton domain. It reproduced
every count above, including the eight empty open patches and the
size-twelve torus case.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/opposite-cut-rows-check.py

## Shared uncut angle extension

The extension to opposite cuts of parallelograms with a shared uncut
exterior angle alpha is valid under genuine strict cuts whenever
two marked corners cannot share a trivalent star. For alpha at
least pi/2 this follows from positivity. For alpha below pi/2,
excluding pi−2alpha among all twelve exterior slots suffices:
the third corner of a star with two marks would have exactly that
angle. This also excludes a three-mark star, which would require
alpha=pi/3, so that alpha itself would be the prohibited slot.
The same corner count then purges stars with no marks. At each cut, the two positive
exterior turns sum to beta=pi−alpha, so the two terms in a star with a
marked corner must sum to beta. The row check compares one cut-angle
parameter against the other pose's complementary parameter, exactly
the same equality test. Reflection exchanging the sides of the
supporting parallelogram at a cut vertex exchanges the two parameters,
so the invariance under the diagonal-swap bit still holds. In the
same-role fallback, equal slant and parameter imply equal ordered
cut legs by the sine rule in the removed triangle, whose third
angle is alpha. The old symbolic test then applies, with exact
development by matching edges and full stars. The same-role fallback can also use Z=(L,A) directly since XOR 2
transforms it by (L,A)↦(L,beta−A). The abstract triangle path uses
−D0 then D1, whose sum is D2, so the two axial equations have
exactly the cited X and Y conventions. The finite search therefore
covers the stated below-pi/2 extension without another run. If
double-mark stars are possible, the counting argument allows them
to balance equal numbers of unmarked stars. The reviewed row
reduction then gives no conclusion.
