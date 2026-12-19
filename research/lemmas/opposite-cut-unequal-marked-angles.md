# Species constraint for unequal uncut angles in an opposite-cut row

18 December 2026. **Internal deduction awaiting independent review.**
Analytic. No classification or new example.

Use the notation of [the row theorem](opposite-cut-rows.md), but
let the two prototiles have different uncut exterior angles alpha_0
and alpha_1, each at least pi/2. Put beta_q=pi−alpha_q. Let u be the
species indicator on indexed cells. The marked-corner limit still
holds: all exterior angles are strictly positive, so each trivalent
star has at most one mark. Two marks per hexagon give one per star
after a limit about increasingly large clean disks. The binary
indicator argument then gives the same two allowed row types.

On a slant–slant edge let p,q be its incident cells and r,s its two
tip cells in the adjacent dual triangles. Both corners of either
incident cell on the edge are unmarked and have total exterior
angle beta of that cell's species. The two tip corners are marked.
Adding the two trivalent angle equations gives

    alpha(u(r))+alpha(u(s)) = alpha(u(p))+alpha(u(q)).

As the marked angles are different, u(r)+u(s)=u(p)+u(q). In two
consecutive type-a rows, the slant–slant edges in direction D2
impose

    u(i,j)+u(i−1,j+1)=u(i−1,j)+u(i,j+1).

It follows that u(i,j+1)−u(i,j) is constant across the row. If either
row is nonconstant, the constant is zero and their species words
agree. For two type-b rows the slant is along D1 and the analogous
equation says u(i,j+1)−u(i+1,j) is constant across the row, so their
species words agree up to the unit shift if either is nonconstant.
In a tiling with uniform row type the species field thus depends
only on the row number or only on the common word coordinate.

In a mixed pair of rows the slant–slant argument is unavailable.
Instead let (a,b,c) denote cells at (0,D0,D1). In row type a the
marked corner belongs to cell a, the unmarked lower corner to b,
and the upper corner to c. If A is the exterior angle at native
corner 5 in the eight-pose array and * is the half-turn bit, the
star equation reads

    A[c] − A[b*] = alpha(u(b)) − alpha(u(a)).

For row type b, interchange a and b. Down triangles give the
half-turn reversals of these equations. In particular a mixed
edge's length and the two incident poses alone no longer enforce
its star equation. A finite triangle filter can still enumerate
these affine angle signatures, but a period proof or complete
finite decision for this wider family is open. The species
constraint alone leaves arbitrary binary words in a strip.
