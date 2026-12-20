# The angle coincidence at 75°

**Claim.** In the [five-piece Hat dissection, §§2–3](../proofs/zweistein.md), take
0 < x < 1, s = 1−x, t = 75°, c = √3−3/2,
r = √(c²+3/4) and b = 1−s/√3. Every unrestricted tiling
by the two shapes recovers the prescribed groups. In particular neither
shape tiles alone. With the parent existence and aperiodicity theorem
from the linked note, the pair is aperiodic since 0 < b < 1.

[Independent review passed](../reviews/heptagon-75.md). The proof uses
only the local geometry and the group dissection from the general family.
It requires no search beyond the elementary angle sums below.

## Incidences

Retain the vertex numbers and names of copies from the linked note.
Write Z for either A or B, and K for either C or F. Here is the full
geometry needed for the argument. Each length follows its corner.

    P       A   U   R   U   B
            b   b   1   x   r
    Q       C   D   U   E   D   E   F
            r  1+s  1   r   s   r   r
    index  15  13   3   4  14   8  16

In units of 15° the angles D,R,Z,U,K,E are 5,6,7,8,10,11. Taking
two to four terms in nondecreasing order with sums 12 or 24 gives

    12     DZ   RR
    24     DUE   RZE   RUK   ZZK   UUU   DDRU   DDZZ   DRRZ   RRRR.

The first line applies beside a straight sector. The other applies at a
full point. Local finiteness follows from the uniform diameter and area
bounds. U, K and E are always full. When two sides start on a common
ray, the shorter cannot end at a necessarily full corner. At an interior
Z the next native corner on its bank has to be D, and at an interior
R it has to be R. In particular if a side of length L ends at a full
point, every side facing it from the other bank must stop by that point.
No U can coincide with Z, even with other corners present.

We use x < b < 1 and 4/5 < r < 1, immediate from the parameters. At a Z
the two incident lengths are r and either b or x, with the non-A–B side ending at U.
Here b, x and r name specific sides of P by their positions in the
table, even when two of their lengths agree. In particular the r side
means A–B. Once a directed side in the table and the half-plane of
the copy are known, the copy is fixed, including its hand.

## When b differs from r

At F both r sides lead to full points. The option RUK would require
b or 1 from R, ending at U, to equal r. Hence F has two Z corners.
Consider the pentagon on 16–8. Its side has length r, since every
option either has length r or ends at U. Using its x side when x=r
would put its U at 8. The required D there would then face that
pentagon’s unit side. This cannot happen. The s and r sides of D end
at full corners too soon. Its 1+s side would run past R and require
a second R to continue for at most s to the full U endpoint. But
s = 1−r < b in this case. Thus the pentagon uses its A–B side.

At 8 the remaining corner is R. B cannot occur there since its x side
ending at U is shorter than either side of R. Thus A is at 8, fixing
P₃. The R uses b along P₃’s b side and its unit side along 8–14,
passing through 14 and ending at U at 7. The D at 14 requires Z.

This Z uses x toward 7. A longer side would pass U. An r shorter than x
would leave b or x toward 4, both longer than r and thus passing
the full E there. Equality r=x would put Z beside U at 7. This fixes P₂.

## When b equals r

Here s = √3(1−r) > 1−r, s < 2/5 and x > 3/5.
A Z cannot face a unit side from its start **if the unit side has a full
far end**. The lengths b and x end at full U too soon. The side r ends
at Z and needs a D continuation of length at least s > 1−r.

Start at E at 4. In DUE the D cannot face the unit side to 3,
since s and r end too soon at full corners and 1+s would pass U.
Against the r side to 14, s is too short and 1+s would require a
Z continuation from 14 of length at most 1+s−r < x, also impossible.
An equal r side of D from index 13 places C beside D at 14, which
is forbidden. An equal r side of D from index 14 leaves s ending in
E against the other side of U. Every side incident to U has length at least
x, greater than s. This excludes DUE.

In RZE at 4, R faces the unit side toward 3 by the unit observation.
R uses 1 there, leaving b ending in U toward Z. The Z cannot use x
against b, or r there as this would put Z beside U. It must use b.
Thus A is at 4 and its r side runs to 14, fixing P₂.

At E at 8, DUE would require D toward 14. Indeed none of its sides
can face the r side to F, since an equal side ends in C or E, both
incompatible with F. If D uses s toward 14, it places E beside the
D and B already there, impossible. A longer D side would pass 14 and
have to agree with the entire length s+x = 1, since P₂ follows
from 14 to 7, a full U, and the longer side ends at a full corner.
No D side has length 1.

Thus 8 has RZE. If R faces the r side to F, R must use b there,
leaving a unit side ending at U against Z, impossible. Hence R faces
14 and must use 1, by the same continuation along P₂ to 7.
Its other side b forces A using b as at 4. This fixes P₃.

## Finishing both cases

At F the presence of P₃ forces the other corner to be Z. This Z
faces P₃’s x side to U and Q’s r side to full C. It must use x
against x. Longer sides would pass U. If r=x, using r would put Z
beside U. If r<x, using r would leave b or x too long along Q. Thus P₄ is fixed.

At C the remaining Z faces P₄’s b side to U. Longer sides would
pass U. The x side is too short and r=b would again put Z beside U. Suppose r < b and the
Z uses its r side along b. If x ≤ r, the Z at the end of r requires
a D continuation of length at most b−r. Every D side has length
at least min(s,r), which exceeds b−r since s ≥ 1−r. If x > r,
the other side of Z toward 13 has length x or b, runs past D at
13 and ends at U. That D needs a Z continuing for at most b−r < r,
less than every Z side. Hence b faces b, fixing P₁.

The four assigned pentagons use their A–B sides against four distinct
sides of Q. No pentagon can be assigned twice. At C, F and both E
all Z positions are already filled, by ZZK and RZE. At any remaining point with Z
the angle list has exactly as many D as Z, counting native corners
only. Every D already comes with its own assigned B, from P₁ at 13
or P₂ at 14, and these B corners are distinct. Hence every pentagon
is accounted for. The grouping is translation-equivariant, since
one follows the four indicated Q sides to the unique assigned copies.
