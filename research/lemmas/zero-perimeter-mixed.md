# Mixed walks forced by two parallel boundary lines in a limit

18 December 2026. **Draft awaiting independent review.** Analytic.

## Statement

Assume a pair of genuine convex polygons tiles the plane and neither
tiles alone. Use d, U and slot evaluations from
[zero-perimeter assignments](zero-perimeter.md). Assume d ≥ 5.
Call a slot visible if its evaluation on U is nonzero. A mixed walk
visits tiles of both species.

If every slot is visible, in every tiling the number of retained mixed
walks in a square of side R is Ω(R²) for all sufficiently large R,
uniformly in position and the admissible drawing. Here retain exactly
the walks having zero excess for all generic patterns as in that lemma.

In particular, if A is a rank-two pentagon and every B slot is visible,
the two species planes must intersect in a line, and B must have adjacent
slots with opposite nonzero multiples on that line. Thus two rank-two
pentagons cannot occur under these hypotheses. There must be at least
six B sides in the first case, since a nonzero B restriction killing
the common line must have at least four surviving slots.

## Proof

The [periodic area pencil](periodic-area-pencil.md) excludes a periodic
alternative for this pair. Thus by the [strip theorem](unrestricted-one-to-two-periods.md)
no tiling by the pair can have two distinct parallel complete boundary
lines. Indeed the tiles between them would tile a complete closed strip,
since no tile interior crosses either line.

Call a block mixed if native sides of both species occur on it. First
we show that the number of distinct mixed blocks meeting a square of
side R is Ω(R²). Contacts of positive length between unlike species
meet every disk of some fixed radius L. In fact both species meet
every disk of a fixed smaller radius by singleton exclusion and
placement compactness. Enlarge by twice the common diameter bound D,
choose interior points of the two tiles and connect them inside the
enlarged disk by a path missing vertices and crossing sides transversely.
Local finiteness allows this perturbation. Somewhere the species changes.

Suppose along a sequence of squares with R tending to infinity the
number of mixed blocks meeting each is o(R²), allowing the tiling to
vary. Their finite ends also number o(R²), counting rays once and
lines zero times. For each integer j we can choose a square far enough
in the sequence to fit a disk of radius j entirely inside it avoiding
all these ends. Indeed the forbidden centers cost at most πj² per end
plus the inner collar of width j. Translate the chosen centers to zero.

Take three fixed closed disks of radius L centered at (0,0), (10L,0)
and (0,10L). No line meets all three, since each component of its unit
normal would have absolute value at most 1/5. For large j take a mixed
block meeting each disk by the contact assertion. Each chosen block
contains its supporting line throughout the open radius-j disk, as it
has no end there. Pass to a subsequence with a limiting plane tiling
and three limiting lines using placement compactness and compactness
of line parameters meeting the respective fixed disks. Each limiting
line lies in the boundary union by persistence of boundary points on
bounded windows. Any transverse intersection of two limiting lines
would force the approximating lines to cross inside the radius-j disk
eventually, impossible for distinct block interiors by
[block sign variation](block-sign-variation.md). Consequently the lines
are parallel or coincident. At least two are distinct by the three-disk
choice. This contradicts the strip exclusion and proves the count.

Apply the count to the concentric square of side R/2. Of its mixed
blocks only O(R) can reach the outer square boundary, by charging each
to a distinct native side meeting that boundary and using area packing
in its D collar. All remaining blocks are contained in the outer square.
Discard also those within distance D of its boundary, again O(R) by
the same packing in the 2D collar. Every remaining mixed block has
all its incident centroids in the outer square. Visibility ensures its
cyclic graph order contains both species. A change of species supplies
a block gap on a mixed walk, distinct for distinct blocks. Exceptional
walks use only O(R) gaps in total by the zero-perimeter lemma. Each
retained walk has at most 2π divided by the minimum positive tile turn
many block gaps, since block and tile gaps alternate. This proves the
claimed quadratic lower bound. The pentagon conclusions follow from
the mixed-walk obstruction and pairwise independence of rank-two
pentagon slots in the same lemma. In particular a common line forces
both ranks two because the joint dimension is at least three.

## Scope

The geometric mixed-block count needs only relative density of both
species and exclusion of a strip tiling. The passage to walks can fail
when one species has only invisible slots on a mixed block. This proof
does not exclude that case or settle the general bound on d.
