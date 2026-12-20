# Independent audit of fixed Penrose profiles with variable sectors

19 December 2026.

## Claim and assumptions

I reviewed [the two-profile lemma](../lemmas/penrose-hubs.md). Two genuine
convex pentagon species, used in either hand, admit a periodic alternative
if one plane tiling admits the specified decomposition and source pattern.
The disks have four sectors, one pentagon per sector, full shared spokes at
an interior hub, and one native corner per sector strictly inside its outer
path. Coarse sides are simple shared paths in a quadrangulation. The
specified disks have direct-isometry profiles in the stated orders and
include the eight complete stars. Neither congruence of all disks of one
type nor recognizability is assumed. The fixed-decoration corollary
uses one fixed profile per oriented side index and the seven actual
seam pairs. The alternative tiling need not preserve this structure.

## Attempts to break the reduction

An extra arm vertex, a straight spoke join or alternating choices of arm
order cannot occur. There are four strictly positive internal arm turns
per disk. Each needs a negative turn on the opposite path, which has
only one possible location at its spoke endpoint. All sides therefore
have exactly one positive arm turn and one negative spoke turn. This also
excludes unmatched subdivisions even if the original tiling permitted
partial contacts. The sector ending a side with one edge starts the next
with two. Reversing and negating turns preserves their sign order across
a seam. The connected plane map therefore has a common order. Global
reflection with counterclockwise reindexing interchanges corners 1,3
and 5,7 and sends each side index i to 3−i modulo four within its type.
This preserves the counted star and seam tables and the two profile words
with reflected profiles.

Writing a path as three lengths and two signed turns, in units of π the
turns are 1−A[i,3] and 1−A[i,4]−A[i',1]. Pairing in reverse order with
negated turns gives both equations for a seam. The reverse side's first
length and positive turn recover the original last length and negative
turn. Hence the five tests of profile equality suffice, even for
self-reversing paths. The two components of the seam graph are paths
0,4,7,3 and 5,2,1,6, with the additional edge 5,6 closing the second
into an even cycle. This forces exactly the stated assignments up to
coincidences.

If X=Y the thin disk has opposite reversed paths. If X=−Y the thick disk
does. In either case gluing opposite paths identifies all corners in one
circular link. Summing the four bend equations uses each R,B,T angle
once and gives 8. The hub uses 2, leaving 2 of the total 12 at that
link. Bends are flat by the matching turn equations. The quotient is a
compact oriented flat torus. Its complete simply connected flat cover is
the plane, with free orientation-preserving deck action by translations.
This argument needs no straight-line realization of a fundamental
parallelogram.

For the variation test I tried coincident endpoints, a crossed chord
quadrilateral and angles wrapping through a full turn. Simplicity
separates all four corners. At an even corner the outgoing side and the
reversed incoming side have identical profiles, so rotating their initial
rays to the respective chords preserves the positive angle less than π.
The ordered triangles 013 and 231 are both positively oriented,
so the even apices lie strictly on opposite sides of the odd diagonal.
Each isosceles triangle has positive base b and fixed leg L with
b < 2L. Its apex angle is twice arcsin(b/(2L)), strictly increasing.
At an odd corner the two acute base angles add, giving a chord angle
strictly between 0 and π. Its difference between copies agrees modulo
2π with the change in sector angle, since the profiles fix the offsets.
Both changes are in (−π,π), forcing exact agreement. Thus every genuine
variation has both strict inequalities of each parity, even when the
legs of the two triangles have equal lengths. For thick copies one uses
−X in place of X, with the same two excluded coincidences.

## Finite coverage and independent replay

I checked the Type 1, 2, 4 and 5 exclusions against the Rao rows used by
the [monohedral test](../searches/pentagrid_monohedral_family_filter.py).
They require no hypothesis about six distinct lengths. For the reflection
test, t and h are on the same side of lr by convexity. Equal angles at
l,r and lengths lt,rh therefore exchange t,h under reflection in the
perpendicular bisector of lr. Since t,h are distinct, jt=jh puts j on
that axis. Conversely, equal angles at t,h allow reflection through the
angle bisector at j to exchange l,r using the two length equalities.

The first species can be named P and each species independently labeled
using its first occurrence, even if it is reflected. Reversal reads the
edge ending at a native vertex as that vertex's new outgoing edge. The
first occurrence normalization in the producer allows all choices modulo
these relabelings. None of the imposed equalities require unique roles,
a minimum frequency of either species or a continuation of a finite patch.

I ran the [producer](../searches/penrose-hubs.py) and an
[independent encoding](penrose-hubs.py) with Python 3.12.16, Sage 10.9
and Z3 4.16.0 in the locked environment, assertions enabled, no seed
override or imposed solver budget.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose-hubs.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/penrose-hubs.py

The second script uses the ten seeds scaled in advance and five rounds
of the cited recurrence in the tenth cyclotomic field. It pairs ordered
bases, orients directly by root ratios and detects full stars by exact
angle sum. All 430 rhombi, 815 seams and 386 stars reproduce the two
tables entry by entry. It also encodes all eight sectors with twenty
possible poses each, normalizing the first occurrences in order
0,3,4,7,1,5,2,6. It uses signed profiles explicitly in degrees,
applying the monohedral rows in both orientations. For the uniform
case, stars 44444 and 66666 force 72° at 4,6. Then 226 forces 144°
at 2, 134444 gives 72° at 1 and 3 combined, 13457 gives 216° at
5 and 7 combined, and 057 forces 144° at 0. The remaining two
equations follow. For the varying case the checker compares full
profiles directly. Both scripts completed with **uniform UNSAT and
repeat UNSAT** over their real linear systems with disjunctions.

## Defects, repairs, uncertainty and verdict

No mathematical defect found. No repair required. Both encodings rely
on Z3's exact arithmetic and UNSAT decisions without proof traces. The
monohedral family implications are imported. Varying profiles within
one directed side class lie outside the conclusion. This gives no
solution of the unrestricted pair problem or new concrete plane tiling.

**Verdict for the conditional implication is valid.**
