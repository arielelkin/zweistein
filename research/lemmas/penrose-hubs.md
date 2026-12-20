# Pentagonal sectors with Penrose edge profiles

19 December 2026. **Exact computational result with a geometric reduction.
[Independent review](../reviews/penrose-hubs.md) passed.** Compare [fixed roles](../searches/fan-wang.md),
[variable roles](fan-variable.md) and the [literature boundary](../literature/two-convex-primary-boundary-2026-10-19.md).
The construction attempt used two directed edge profiles to transmit the
two types of Penrose arrow. The obstruction below allows the inside of
each rhomb to change with its surroundings.

## Conditional result

Suppose two unmarked convex pentagons admit a plane tiling grouped into
disks. Each disk has four coarse corners and one interior hub. One
pentagon occupies each sector, with two whole sides at the hub glued
as spokes to the adjacent sectors. Its designated coarse corner is a
native vertex strictly between the two spoke endpoints along the
outside path. Disks meet as in a quadrangulation, sharing entire
polygonal side paths between the coarse corners. Each pentagon can
independently change species, native hub and corner, and hand.

Assume the coarse map contains the two types of four-sided disks
and the complete stars specified below. Label them thin and thick.
Read their corners counterclockwise as 0123 and 4567 respectively.
Side i starts at corner i. A profile is a directed polygonal path
up to direct isometry, recorded by successive lengths and signed turns.
Write −X for the same path traversed backwards. Suppose two fixed
profiles X,Y give the side sequences

    thin    X   Y  −Y  −X
    thick  −X   Y  −Y   X .

There is no requirement that these four profiles be distinct or that
the chords form actual rhombi. Only the disks in the specified pattern
need the profiles. Then **the unmarked pentagons admit a periodic plane
tiling**, possibly using just one species. Thus no decoding argument is
needed to rule out this construction. This includes any fixed decoration
of each of the two oriented source rhombi by four sectors, as explained
below. No matching conditions are imposed on the periodic alternative.

## Source and incidence

The [430-rhomb patch](../searches/penrose-spoke-transfer.md) supplies
these contacts. In the [subdivision notation](../searches/penrose-center-voronoi-quadrilateral-2026-10-19.py)
the two constituent triangles share the ordered base B,C. Start at B
and walk counterclockwise. Use the first four indices for color 0,
the second four for color 1. Sorted corner multisets of complete stars
and unordered pairs of incident side indices have the following counts.

    star   057  13457  226  2666  1133444  66666  134444  44444
    count  155     80   60    35       25     16      10      5

    side   37   04   56   25   16   47   12
    count 160  160  155   95   95   90   60

Only one witness per listed star is needed. When there is one decoration
per type, each side index already has a fixed profile. The seven pairs
force the two displayed profile words, by taking X at index 0 and Y
at index 1 and propagating reversal. Hence this case needs no prior
assumption about encoding arrows. As a check, if the coarse angles
are constant by index, the stars give angles 4/5 at 0,2 and 2/5 at 4,6
in units of π, with sums 2/5 at 1,3 and 6/5 at 5,7. The test imposes
the original star equations.

## Sectors and mates

By the [fan argument](../searches/fan-wang.md), each side path has
three edges. Indeed each pentagon contributes one positive turn in
the interior of an arm on the disk boundary, and a positive turn can
only match the opposite disk's spoke endpoint. Thus each side has
exactly one positive turn and one negative turn. The two-edge arm
must be first on every side or last on every side, since within a
sector the arm lengths in edges are 1 and 2, and reversal of a mating
path reverses and negates its turns. Reflect globally to put the
two-edge arm first. If necessary reindex by reversing the cyclic order
with 0 and 4 fixed. This preserves the star and seam tables and the
profile pattern up to renaming the reflected reversed profiles.

Write the counterclockwise vertices of a sector as H,R,C,B,T, in
that order, H the hub and C the coarse corner. Use A for its angles
in units of π and E for outgoing lengths in this order, indices 0 to 4.
Let i' denote the next sector of the same disk. Each disk has

    E[i,4] = E[i',0] ,      sum_i A[i,0] = 2 .

For sides i and k with mutually reverse profiles, impose for both
(x,z) = (i,k) and (k,i)

    E[x,2] = E[z',1] ,      E[x,3] = E[z,3] ,
    A[x,4] + A[x',1] + A[z,3] = 2 .

These are exactly the profile equations. The positive turn at B of z
matches the negative turn at the shared spoke endpoint of x and x'.
The formulas also hold when the two sides are never brought into
contact, provided their profiles are reverses.

If X=Y use the thin disk. If X=−Y use the thick disk. In either
case opposite sides are reverses. Glue them as on a one-face square
torus. Its bends are flat by the matching path profiles, and the
four coarse corners together give one full turn. Indeed the four
pentagon angle sums total 12, the hub uses 2, and the remaining
non-corner angles use 8 by summing the mating equations. This is a
compact oriented flat torus, so developing its universal cover gives
a periodic tiling, as in the [fixed-role argument](../searches/fan-wang.md).
This construction uses the original sectors with no reflection
restrictions. We can henceforth assume X differs from both Y and −Y.

## How two disks of one type can differ

Join consecutive coarse corners by straight chords for this argument
only. They have nonzero length by simplicity of the boundary. At either
even index, the two side paths directed out from that corner have
identical profiles. The angle offset from the initial segment to the
chord is therefore the same on both arms. Thus the counterclockwise
angle from the outgoing chord to the ray towards the preceding corner
is exactly the sector angle at C, strictly between 0 and π.

Both triangles with the odd vertices as common base and an even
vertex as apex are isosceles. Their apices lie on opposite sides
of that base by the preceding angle orientation. Their equal legs
have lengths fixed by the profiles. Increasing the base increases
both apex angles strictly. At each odd vertex the chord angle is
π minus half the sum of those two apex angles, and decreases strictly.
The original sector angle at each odd vertex differs from that chord
angle by a constant modulo a full turn, given by the fixed offsets
on the two side paths. Between copies of the same type both angle
differences lie strictly between −π and π, so they agree exactly.

Consequently any two disks of one type with different lists of coarse
angles can be ordered so that **both even angles increase and both
odd angles decrease**. This leaves two finite tests.

1. For a varying type take two such copies indexed 0123 and 4567.
   Here the latter is a second copy of the first type. Require every
   side 0,4 to reverse every side 3,7 and every side 1,5 to reverse
   every side 2,6. Require the strict inequalities just derived.
   Side 0 differs from each of 1,2. To compare it to k in {1,2}
   compare the first and middle lengths and the positive bend, then
   the first length and positive bend of its reverse 3 against those
   of 3−k. Those five data determine the entire profile.
2. Otherwise choose any one copy of each type. Although the internal
   sectors can vary, these copies carry all required profiles and
   all coarse angles by index. Require the seven seam pairs and
   eight star sums from the table. There is no height, radius or
   coordinate condition on the surrogate disks.

## Exact computation

For each pentagon take five real angles with sum 3 and entries
strictly between 0 and 1, and five real side labels. Length positivity
and coordinate closure can be dropped because only equality matters
in this relaxation. Use the periodic monohedral exclusions for Types
1, 2, 4 and 5 in [the six-length argument](pentagons-six-lengths.md),
with the same [Rao family conventions](pentagrid-pentagon-monohedral-filter.md).
Also use the elementary reflection implication from [variable roles](fan-variable.md).
For five successive vertices j,t,l,r,h, if jt=hj and tl=rh as lengths,
equality of angles t and h is equivalent to equality of angles l and r.
Reflection about the bisector at j gives one direction. For the other,
reflection across the perpendicular bisector of lr exchanges t and h
and fixes their equidistant point j.

At each of the eight positions allow all twenty choices of the two
species, five starts and two directions. Reading positions in order
0,4,3,7,2,6,1,5, call the first species P. Index the native vertices
of each species in the order of its first appearance as H,R,C,B,T.
For a reflected occurrence starting at f the side label at position
j is the outgoing native label at f−j−1 modulo 5. Species that are
unused in a test need no special handling. Run the
[script](../searches/penrose-hubs.py) from the repository root with
assertions enabled in the locked environment.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose-hubs.py

Python 3.12.16, Sage for the source census, Z3 4.16.0 with defaults,
no seed or solver limit, exact linear real arithmetic with disjunctions.
The two tests use direct solver UNSAT, without a separate proof trace.
The replay output is

    430 rhombi, 815 seams, 386 complete stars
    uniform unsat
    repeat unsat

Thus either some periodic alternative above applies, or the required
disk equations are inconsistent. Preliminary solver variants, including
interrupted runs without pose normalization, are discarded. No concrete
new plane tiling or priority claim follows. A materially different
attempt could permit several noncongruent profiles for the same
directed arrow, chosen with the surrounding patch. The chord lengths
and turn offsets would then vary, so the two-copy comparison would
not apply.
