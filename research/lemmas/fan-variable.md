# Changing the hub, corner and middle edge in pentagon fans

19 December 2026. **Computational evidence with a geometric reduction.
[Independent review](../reviews/fan-variable.md) passed.** Compare [fixed roles](../searches/fan-wang.md),
[the Cairo case](../searches/fan-cairo.md) and the [source boundary](../literature/two-convex-primary-boundary-2026-10-19.md).
No actual metric or priority claim.

## Statement

Take the assembly hypotheses of the fixed-role result, dropping the
requirement that each species has just one role. In detail the coarse
disks have the incidences and orders of the triangular, square or
honeycomb tessellation. Adjacent disks share an entire polygonal side
path. Each disk has one interior hub and one convex polygon per coarse
corner. Its two sides at the hub are whole spokes shared with the
neighboring sectors. Its designated coarse corner lies strictly between
the two spoke endpoints on its outside path and is a native vertex.
The two polygon species have at least five genuine sides each.
All lengths and angles may vary subject to the given assemblies and
congruence, allowing both hands.

As below, all used sectors are pentagons. A role specifies a species,
one native hub vertex and one nonadjacent native coarse corner, up to
symmetry. The **base** is the unique edge with neither endpoint at
either designated vertex. The two unmarked shapes have a periodic
plane tiling if **at most four roles in total** occur in a single
witness assembly. Both species can vary their bases. In particular
this covers fixed bases since each base determines the unordered
pair of its marked vertices.

Thus an aperiodic pair with such an assembly must use at least
five roles in every such assembly. The argument does not require
that the fan decomposition be forced or recognizable.

## Geometry and indexing

Following the fixed-role proof, every internal vertex of a sector arm
gives a positive turn on a counterclockwise disk boundary. It can only
be matched by the spoke endpoint on the other disk. There are at most
as many such turns as coarse sides and each sector contributes at
least one, so equality holds. Each sector is a pentagon and every
coarse side has one positive and one negative turn. One arm per
sector has two edges, the other one. The order of the two arms
propagates around a disk, and crossing a side reverses and negates
the turns, preserving their order. Reflect the plane if needed so
the first turn is positive.

Write a sector counterclockwise as H,R,C,B,T, with hub H, coarse
corner C and base BT. In a disk let i,j be consecutive sectors.
Across the side from Cᵢ to Cⱼ let k,l be consecutive in the
opposite disk's own traversal. Call (i,j,k,l) a joint and identify
it with (k,l,i,j). Both (x,y,z,t) = (i,j,k,l) and (k,l,i,j) give
the equations below, in units of π for angles.

    TₓHₓ = HᵧRᵧ       CₓBₓ = RₜCₜ       BₓTₓ = B_zT_z
    angle(Tₓ) + angle(Rᵧ) + angle(B_z) = 2

Indeed the positive bend B_z matches the negative bend Tₓ = Rᵧ.
The transitions around hubs are x to y. At each coarse corner
read in the direction crossing from CB of one sector to RC of the
next, giving transitions x to t. These define complete cyclic words
since the other endpoint of each word transition is the start of
its successor.

The coarse dual is again an assembly of this form. Group sectors
at C and reflect globally so the new order is C,R,H,T,B. The
new spokes are precisely RC and CB, shared in full. An old joint
has new side path Hᵢ,Tᵢ,Bᵢ,Hₖ since Bᵢ = Tₖ. This is shared by
the disks at Cᵢ and Cₖ. The sectors around C give a disk by their
disjoint angular wedges with full shared spokes. This exchanges the
two marked vertices in each role, preserving the role counts.
It suffices to treat n = 3 and 4 sectors at a hub, with q = 6 and
4 sectors at a coarse corner respectively.

If just one species occurs use the [monohedral result](pentagrid-pentagon-monohedral-filter.md).
If both species have one role use [fixed roles](../searches/fan-wang.md).
The three-role case now uses P twice and Q once, up to naming. The
four-role case uses either two distinct roles in each species or
three roles in P and one in Q.

Label each pentagon so its first role traverses 0,1,2,3,4. A parameter
of zero means no second role. If the second role has the same
direction, exchange which is first if necessary so the second starts
at 1 or 2. This start is the parameter. If reversed, its start can be
any value from 0 to 4, encoded by adding 3. Thus 5 exchanges H and C
while preserving the base. For a fixed base choose representatives of
the roles using that same base, since any internal symmetry preserves
all angle and length equations. The initial inputs for P and Q are

    (1,0), (2,0), (3,0), (4,0), (5,0), (6,0), (7,0), (5,5).

For the two-role case on both species use all other unordered
pairs of positive parameters. The square map is its own dual.
Duality acts on the two-role parameters by fixing 1,2 and sending
t to 10−t for 3 ≤ t ≤ 7. Indeed a role beginning at f in direction
d becomes one beginning at f+2d in direction −d. After renaming so
the first role has start zero and direction +1, a second role with
the same direction changes shift to its negative, equivalent by
exchanging the roles. A reversed second role with start g changes
to a reversed role with start 4−g. Keep the lexicographically
least sorted pair under this action for squares. This gives another
27 triangular and 17 square cases.

For three roles on P use a different code. Encode a role with start
f in direction +1 by f and a role with start f in direction −1 by
5+f. Try every triple of distinct codes. Normalize each of its roles
in turn to code zero by the corresponding dihedral relabeling, sort
the resulting triple and keep the least triple lexicographically.
Explicitly choosing (h,e) as first sends (f,d) to ((f−h)e, de)
with first component taken modulo 5. Every normalized triple starts
with zero. For squares compare also the normalized triple of dual
roles as above and keep the lesser. Q uses only its first role.
This gives 12 triangular and eight square cases.

Every listed role in a given input must occur. There are no frequency
or recurrence assumptions.

## Necessary conditions and finite certificates

Use ten angles and ten outgoing length labels as real variables,
indexing Q by 5 through 9. Use the genuine-angle bounds, angle totals
and exclusions for monohedral Types 1, 2, 4 and 5 in the
[six-length argument](pentagons-six-lengths.md). Positivity of lengths
can be dropped since only equality is used. There is one further
reflection condition. For cyclic indices j,t,l,r,h within a pentagon,
suppose sides jt and hj agree in length and sides tl and rh agree.
Then equality of angles at t and h is equivalent to equality at l
and r. In one direction reflect about the bisector at j. In the
other reflect about the perpendicular bisector of lr, taking t to h.
The remaining point j is fixed since it is equidistant from t and h.

For the additional cases use also the following consequence of
distinctness. In any correspondence of the two cycles preserving
all five lengths, at most one corresponding angle agrees. Indeed
two adjacent angles determine three consecutive sides in position
up to isometry. The remaining two sides complete a triangle on the
other side of the joining diagonal by convexity. Two nonadjacent
angles determine two disjoint pairs of consecutive sides up to
placement, hence both diagonals cutting off those corners. These
diagonals and the remaining side determine the middle triangle.
Place both outer triangles across its respective sides. In either
case the two species would be congruent.

One additional inequality is used only for input 3p29. In an
equilateral convex pentagon the sign of 3 times an angle minus 1
equals the sign of the sum of the two opposite angles minus 1,
with angles still in units of π. In particular neither sign can
vanish here by the Type 1 exclusion. To see the sign identity,
scale all lengths to one, and name consecutive vertices i,j,k,l,m.
Write A for the angle at i, B at k and C at m. Then

    d = |jm| = 2 sin(π A/2)       |jl| = 2 sin(π B/2).
    angle(jml) = C − (1−A)/2.

In triangle jml the cosine rule gives |jl| > 1 just when the
cosine of angle jml is less than d/2, or equivalently when
C − (1−A)/2 > (1−A)/2. This is A+C > 1. On the other hand
|jl| > 1 is B > 1/3. Equality works identically. Rotating proves
the statement.

Use Boolean variables indicating actual occurrence for all hub and
corner words up to cyclic shift and all joints. Require every role
in the hub words. Each present word requires a sum of 2 for the
corresponding H or C angles. Each present joint requires all its
equations above. For each ordered pair of roles and each of the two
kinds of words, require that a transition occurs in some present
word exactly when it occurs in some present joint of that kind.
A plane witness itself supplies these truth values.

The [initial certificate](../certificates/fan-variable.json) and
[additional cases](../certificates/fan-variable-extra.json) have one
entry for each case. The three-digit keys give n followed by the
P and Q parameters. A key npuv uses the literal letter p and
represents the triple 0,u,v on P. Each entry gives two lists. Each entry in either list supplies one additional necessary
condition for a witness with no periodic alternative.

1. A conditional cell is a list of signed faces and a mating involution,
   exactly as in the six-length argument. Reversing each edge under
   gluing, check length equality of the paired sides and a sum of 2
   in each link cycle. If these conditions all hold, development of
   any connected component gives a periodic tiling by the compact
   oriented flat surface argument there. Thus *some* such equality
   must fail. This test permits all hands and does not impose the
   chosen roles on the periodic alternative.
2. An open obstruction is a board size L, a ten-entry list of edge
   labels and a list of sorted angle multisets. Allow any joint or
   word requiring only equalities available from these lists, including
   the two triples of each joint. On the board below some required
   role cannot occur at a specified position. Thus either a present
   word or joint uses an angle multiset outside the list, or some
   present joint equates two sides with different listed labels.
   Only *used* conditions matter. A further equality between unused
   angles or lengths cannot repair the obstruction.

Use L by L lattice cells, numbered from zero in each coordinate.
Square side indices begin east then north, west, south. For triangles
use two faces U,D per lattice cell. U at p meets D at p, p+(1,0),
p+(0,1) across successive sides 0,1,2 respectively. The opposite D
side has the same index. Corner d begins side d on every face.
Keep a word of roles at each face. Check its H sum, and require
each consecutive pair to begin some allowed joint, including on
boundary sides. Across each interior side the two corresponding
pairs must together form an allowed joint. At each complete coarse
vertex check the C sum, following the [board convention](../searches/fan-wang.md).
No wrapping is used for open obstructions. Try each required role
separately at corner 0 of the square or U at both coordinates
floor(L/2). Every occurrence in the plane can be reindexed there
by translation and rotation of the abstract regular map.

## Computation

[Initial producer](../searches/fan-variable.py),
[extension](../searches/fan-variable-extra.py) and
[separate checker](../searches/fan-variable-check.py).
Pinned Python 3.12.16 and Z3 4.16.0, assertions enabled, solver defaults without an explicit seed
or timeout. Run at the repository root.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/fan-variable.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/fan-variable-extra.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/fan-variable-check.py

For each model first try a general cell with at most four pentagons
using the model's present stars and a 500-call budget. Then try
wrapped boards from size one through five, interleaving open boards
starting at two. Each face begins with all compatible words.
Repeatedly delete options lacking a neighbor or an angle sum at a
complete corner, then branch over every option of a smallest
nonsingleton domain. The angle filter computes possible sums of
angles at the other positions, allowing them to vary independently.
A singleton solution on a wrapped board is converted to a cell and
checked by its edge involution. If needed a final general cell search
uses up to twelve pentagons, all available stars and 10,000 calls.
Failure of all searches aborts the case. Each checked cell or open
obstruction rules out the current model. A case is complete only
at solver UNSAT.

The checker reads both certificates without importing either
producer. It enumerates the underlying role sets under all
dihedral relabelings, species exchange and square duality. There
are 47 triangular and 31 square orbits. The initial square list
keeps both representatives in two dual pairs. It reconstructs the joint and word equations, merging
words with the same angle multiset and set of ordered transitions.
This preserves all support conditions. It traces the cell links in
reverse order and reconstructs the open boards from individual
sector variables, following complete cycles at the corners. For
each record it checks that some specified role cannot be placed.
It checks UNSAT of the resulting system for each input separately.
The checker and extension each use up to three worker processes.

| Cases | n | Conditional cells by number of faces | Open obstructions by size |
|---|---|---|---|
| Initial | 3 | 17 of 6, 27 of 24, 22 of 54 | 59 of 2, 7 of 3, 2 of 4 |
| Initial | 4 | 74 of 4, 92 of 16, 37 of 36, 2 of 100 | 122 of 2, 9 of 3 |
| Both species use two roles, excluding initial cases | 3 | 158 of 6, 167 of 24, 58 of 54, 8 of 96 | 490 of 2, 58 of 3, 8 of 4 |
| Both species use two roles, excluding initial cases | 4 | 167 of 4, 178 of 16, 45 of 36, 10 of 64, 64 of 100 | 132 of 2, 42 of 3 |
| Three roles on P, one on Q | 3 | 15 of 6, 14 of 24, 9 of 54 | 36 of 2 |
| Three roles on P, one on Q | 4 | 54 of 4, 46 of 16, 10 of 36, 12 of 100 | 29 of 2, 1 of 3, 1 of 4 |

All 80 cases completed with 1,286 conditional cells and 996 open
obstructions. For instance the two 100-face cells in
the initial search occur in input 420, where one species rotates to
put its hub at the previous designated corner. No minimality is
asserted. Early probes using frequency variables, smaller boards,
additional angle tests and weaker blocking clauses are discarded.
The remaining construction question is whether more roles can avoid
a periodic quotient while enforcing a plane tiling.
