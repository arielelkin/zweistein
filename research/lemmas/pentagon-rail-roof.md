# Two periodic cells from consecutive roof contacts

19 December 2026. [Independently reviewed](../reviews/pentagon-rail-distinct.md). Analytic, with
no particular metric example. Use the [drift notation](pentagon-rail-drift.md).
The native boundary between the X sides is the base on one bank and
the two-edge roof on the other. The bases of A,B are a,b. The roofs
have lengths b,c and a,c respectively. Side x_i touches c, side y_i
touches the non-c roof edge. The roof angles in order from x to y
are C_i,T_i,G_i. Base corners at x and y are D_i,E_i.

Suppose

    T_A + C_B + G_A = 2π,      x_B = y_A.

**Either one of the following additional conditions suffices for
a periodic tiling**, with no other metric assumptions than the given
genuine convex pentagons and listed equalities.

1. T_B + C_A + D_A = 2π.
2. T_B + C_A + G_B = 2π and x_A = y_B.

The conditions are symmetric upon renaming the two shapes and bases.
They allow arbitrary coincidences among X lengths. The diagrams
below are combinatorial instructions. Roof up or down specifies
the bank carrying the roof, and left or right specifies the x side.

## First cell

Use rows repeating after four positions. Each next row above shifts
one tile right. The skew period identifies the rows.

| Position | Species | Roof | x |
| --- | --- | --- | --- |
| 0 | A | down | right |
| 1 | A | up | left |
| 2 | B | up | left |
| 3 | B | down | right |

The four X joins have lengths x_A, y_A=x_B, y_B, x_B=y_A.
On the seam above this row the lower and upper banks read

    a | c b | c a | b
    a c | b c | a | b

respectively. The first four interior vertices from left to right
give the triples with tips B,A,A,B, precisely the assumed angle
equations. At the two other vertices the angles are G_B,E_B,D_B,E_A
in some order. They sum to 2π by subtracting the two assumed
triples from the two pentagon sums. This realizes the motion found
in the drift proof even without the length inequalities there.

## Second cell

Use alternating A,B in every row. In even rows all roofs point up
and x is on the left. In odd rows all roofs point down and x is
on the right. The X matches are exactly the crossed equalities.
At a roof seam the lower bank is a repetition of

    c b | c a |

and the upper bank has each b paired with the following c as an A
roof, each a with the following c as a B roof. Thus the tips have
exactly the two specified triples. At a base seam match bases of
the same species, with x ends opposite. The stars contain all four
base angles, summing to 2π by subtraction. Use periods of two tiles
and two rows, aligning indices at the base seams and allowing the
one-edge offset at the roof seams.

In both descriptions the abstract strip can be drawn with each Y
edge an equal subdivision of its horizontal period interval, connecting corresponding tile
breaks in the two banks of a row in order. This gives disks with
circular vertex links on the quotient torus. Equip the disks with
the actual tile metrics. All edges agree, with opposite traversal
and total angle 2π at each vertex. The resulting compact flat
oriented surface develops on its universal cover to a plane tiling
with lattice periods, as in the [drift proof](pentagon-rail-drift.md).
