# The five-piece Hat window

20 December 2026. Finite drawing for [the Hat dissection](../lemmas/switch-hat.md).
The [data](../certificates/switch-drawing.json) use the triangular basis
1 and exp(iπ/3). The 17 points start with the fourteen boundary marks
of Tile(2,√3), including the straight mark 3. Five lists of point
indices give the two pentagons and three hexagons in counterclockwise
order. Each pose has four integers (x,y,k,m). If m is one, first
conjugate the reference shape. Then rotate by k multiples of 60°
counterclockwise and translate by (x,y) in the triangular basis.

Use [the exact H substitution](source-decoration-hat-patch.py)
following the metatiles of Smith, Myers, Kaplan and Goodman-Strauss,
[*An aperiodic monotile*](https://arxiv.org/abs/2303.10798), especially
Sections 2, 5 and 6. Run three levels starting with the H metatile.
Use all the bottom-level hats in their original orientations. Keep
the first corner of the first tile at the origin. Propagate neighboring
translations by identifying the corresponding marked boundary points
after changing edge lengths. This includes the midpoint on the long
edge. Require agreement at all visits and preservation of distinct
marked points. This gives 1156 poses, including 147 reflected hats.
The displayed orientation labels refer to the chosen reference polygon.

The [script](switch-drawing.py) also checks for overlaps. Split each
unit triangle of the triangular lattice by all three medians. A side
of length one or two follows lattice edges. A side of length √3 between
lattice points follows two medians in adjacent triangles. Each small
triangle therefore has its interior on a single side of any piece
boundary that it meets. Test its centroid in the five convex pieces,
using integers scaled by 18. The count inside each piece must equal
six times its doubled area in basis coordinates, so the finite
enumeration omits none. Isometries in the poses preserve this
triangulation. The 5780 pieces cover 471648 distinct small triangles
without overlap. This check is for the window. Infinite existence
and the period argument use the parent theorem and the dissection.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/switch-drawing.py

The checker compares the exact data including the order of all poses.
Pass `--write` to regenerate the same file.
