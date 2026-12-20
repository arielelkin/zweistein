# Independent hostile review of the 75° case

20 December 2026. **Verdict — valid.** I reviewed [the separate
lemma](../lemmas/heptagon-75.md) and its use in [§8 of the
manuscript](../proofs/zweistein.md).

## Claim, scope and inputs

For every real 0 < x < 1 let s = 1−x, b = 1−s/√3, c = √3−3/2
and r = √(6−3√3). The two closed polygons of §§2–3 with these parameters
force the indicated grouping into one Q and four copies of P in **every**
plane tiling by the shapes. The grouping commutes with translations.
Only coverage and disjoint interiors are assumed. All isometries, arbitrary
side subdivisions and omission of either shape are allowed. I take the
Tile(1,b) existence and aperiodicity result used in §3 as an external
input. The review concerns the whole coincidence line and makes no
priority claim or assessment of the other angle cases.

## Geometry and indexing

Put d = √3/2 and z = db = d−s/2. Walking the parent in §3 gives

    0  (0,0)               1  (−z,−b/2)         2  (1/2−z,−b/2−d)
    3  (5/2−z,−b/2−d)     4  (3−z,−b/2)        5  (3,−b)
    6  (3+z,−b/2)         7  (5/2+z,d−b/2)     8  (3/2+z,d−b/2)
    9  (3/2+z,d+b/2)     10  (3/2,d+b)        11  (1,b)
   12  (0,b).

This is simple throughout the interval. From 0 to 6 the path lies below
the horizontal axis except at 0. The left chain 0–1–2 and the right
chain 3–4–5–6 are separated in horizontal coordinate, and 2–3 lies
strictly lowest. From 7 through 12 to 0 horizontal coordinates are
nonincreasing and heights positive until 0. The connector 6–7 stays
strictly to the right of that upper chain until 7. Its interior lies
above height −b/2, so the only part of the lower chain in that height
range is far to its left. The lowest side points right, giving positive
orientation.

Adding 13, 14, 15 and 16 by the manuscript formulas gives displacements
13→15 and 4→14 both (c,d), 8→16 equal to (−d,3/2−2d) and 16→15
equal to (d−3/2,d−3/2). They all have length r, with respective
headings 75°, 75°, 195° and 225°. This gives the stated lengths and
angles. The turns are positive and total 360° for each piece, proving
convexity as in §2. In the order of P from A through B the four lists are

    P₁   15  0   1   2  13
    P₂    4  5   6   7  14
    P₃    8  9  10  11  16
    P₄   15  0  12  11  16.

Only the last is clockwise. In positive orientations the six internal
seams cancel in pairs. The two boundary subdivisions 2–13–3 and
7–14–8 are strict, so the winding number argument applies also at
all length equalities. A is distinguishable from B despite the equal
angles. The unique R has incident lengths b < 1 and 1, distinguishing
the two paths to A and B. Likewise the unique U of Q has neighbors
D and E. These observations exclude hidden reflections interchanging
the roles of corners on the unmarked pieces.

## Tests of local forcing

In units of 15° the angle values are D,R,Z,U,K,E = 5,6,7,8,10,11
with Z representing A or B and K representing C or F. At a corner
local finiteness follows by packing area in a fixed enlargement of a
disk. The fan there can contain at most one straight sector. The
complete lists by integer addition are

    straight sector present   DZ RR
    full                      DUE RZE RUK ZZK UUU DDRU DDZZ DRRZ RRRR.

In particular U and Z never coincide. If unequal sides leave along a
common ray, the shorter one can only end at D, Z or R. At that endpoint
the other native corner must be Z, D or R respectively. Its side along
the ray starts there, and must fit within the remaining distance if the
far end of the longer side is full. This test permits further subdivision.
It imposes no minimum on the length of an arbitrary contact interval.

**Attempts at F and 8 when b ≠ r.** A right angle at F would have a
side of length b or 1 opposite a side of length r. Both far ends must be
full, so this fails. Each Z gives either its AB side or a side to U.
Toward 8 the second option requires x = r. It then places the U between
B and R at 8, forcing D against the unit side to R. A shorter D side
would end at C or E too soon. The longer one needs another R beyond
the first one with at most s = 1−r available, less than b. Thus AB
covers 16–8. Flipping its ends would put B at 8 with x toward R, too
short since x < b and the x side ends at U. So P₃ is forced. The
adjacent R must use b against b since both ends are U. Its other side
is 8–7, passing through 14. Beside D at 14 there must be Z. Toward 7
it cannot pass U, meet U with Z, or offer r < x since the latter leaves
a side longer than r toward the full E at 4. Thus B uses x, fixing P₂.

**Attempts at 4 and 8 when b = r.** Here 1−r < s < 2/5 and r > 4/5.
In particular 1+s−r < x, equivalent to 2s < r. Against a unit side
with a full far end a Z would end at U too soon or leave room 1−r
for D, too short even for s. At 4 the D in DUE cannot match the
unit side to 3 since its opposite ends are all full. On 4–14 it
cannot use s ending at E or 1+s requiring a Z of length at most
1+s−r. An r side from D at index 13 places C beside D. An r side
from D at index 14 leaves s ending in E facing a U side of length at
least x > s. Thus RZE holds, with R using the unit side toward 3.
Only A using b can face its b side since x is shorter and AB would
place Z beside U. This fixes P₂.

At 8 a D cannot face F since both far ends are full and the possible
equal mates bring C or E to F. Facing 14, the s option would put E
beside D and B, leaving only 15°. Any longer option would have to end
at 7 because 14–7 is now covered by P₂, its far end is U and all
D sides have full far ends. No D side is unit. This excludes DUE.
In RZE a right angle toward F would use b and leave a unit side to U
against Z. In the other order R must span 8–7 since both its sides
exceed s and end in U. Again only A using b fits against b. This
fixes P₃.

**Attempted wrong hands at 16 and 15.** At F the known B of P₃ forces
one more Z. Against the x side to U it must use x, by the same test as
at 14, now with full C on the other ray. This fixes the reflected P₄.
At C the remaining Z has to face b toward 0 and r toward 13. Against
b a shorter x side would stop at U, a longer side would pass U and an
equal AB side would put Z beside U. If r < b and AB faces b, an
intermediate Z needs room for D. When x ≤ r, min(s,r) > b−r. When
x > r, the opposite ray instead runs past 13 to U, so the D at 13
needs room for Z. The remaining distance is at most b−r < r, less
than every Z side in this case. Thus b faces b and P₁ is forced.
The proof never requires a strict comparison of s to r, x or b away
from the expressly restricted subcases.

## Saturation and periods

A single AB side cannot have two whole opposite neighbors without
interior overlap. Thus each assigned P has a unique owner. At K and
E the assigned copies already fill every Z position. In all remaining
stars with Z, namely DZ, DDZZ and DRRZ, the number of D corners equals
the number of Z corners. Each D comes with a distinct assigned B
across a whole seam, so no additional Z is available there either.
This argument is pointwise and applies to sparse defects or fault
lines. It excludes stray P copies as well as an all-P tiling. The K
stars exclude an all-Q tiling. The intrinsic indexing and forced
joins ensure that translations carry groups to groups. Replacing
groups by their unions covers the plane with disjoint parent interiors
since any open overlap would meet two child interiors. Here 0 < b < 1,
so §3 gives existence by dissection and rules out any period of the
recovered tiling.

## Independent finite cross-check and defects

The [independent checker](heptagon-75.py) takes the exact side and angle
tables above. It generates all multisets of two through four angles,
then for Q at 4, 8, 15 and 16 tries all 24² ordered pairs of sectors
following that fixed sector. Each choice includes both hands of each
of the twelve individual corners. No other fan size can include K or E.
The checker tests common rays by the necessary conditions above.
It joins the possible fans at 16 and 8 across their common side when
b ≠ r and considers all Z choices beside D at 14. When b = r it first
forces P₂ at 4 and accounts for its presence along 14–7 at 8.
It then fixes P₄ and P₁ in both cases. Surviving local choices need
not extend. The proof of existence is separate.

All metric tests compare a side with a side or the sum of two sides
from x, s, b, r, 1, 1+s. Each difference is affine in x. Identically
zero differences stay zero. Every other difference has constant sign
between consecutive interior roots of this finite list. Exact Sage AA
arithmetic therefore checks the whole open parameter range by testing
all roots and one midpoint per interval. All 22 interior roots and 23
open intervals passed. Sage 10.9, Python 3.12.16, no solver, seed or
search limit. Replay with assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/heptagon-75.py

The initial standalone link pointed to the fixed example. I verified
the updated link to §§2–3 for the variable construction. During checker
development an assertion exposed a reversed index for the 16→8 ray
in my own code. I corrected it to the outgoing ray of the last sector
before the successful full run. I found no mathematical defect requiring
repair in the proof and no remaining uncertainty in this implication
given the parent theorem.
