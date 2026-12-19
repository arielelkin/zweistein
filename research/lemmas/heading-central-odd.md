# The central normal midpoint case with odd reflected total

18 December 2026. Draft for independent review. Depends on the [two-active-species array](heading-two-species.md), [midpoint displacement](heading-species-midpoints.md), and [six-tile list realization](heading-array-realization.md).

Use all equal directed headings after alignment. Put each native k midpoint at zero. Let c_i,c_j denote the signed normal coordinates of the i,j midpoints in model zero measured along the same unit normal to the directed k tangent. Assume their changes in model one are purely normal, u and −u with u≠0 respectively. Put

    C = −4(c_i−c_j)/u.

Under the stated triangular array hypotheses a nonintegral or odd C gives a periodic alternative.

## Seam rules

Use upper x,z,x' and lower y,w,y' from left to right with primes denoting the next base and unprimed letters species bits. Opposite-hand seams require

    x+x'+2z + y+y'+2w = C.

Equal-hand seams instead require x+x'+2z=y+y'+2w. These are the normal components of the midpoint identity, since on an opposite-hand seam the two-step displacement in each bank's initial frame adds to zero in that component, and for equal hands the step order reverses. Interchanging i,j leaves C unchanged. Without any opposite-hand seam the [one-hand projection](heading-midpoint-projection.md) settles the case. Thus C is an integer from zero through eight. Complementing the species replaces C by 8−C, so consider 1 or 3 for odd totals.

On every equal-hand seam y=x throughout or y=1−x throughout by parity. In the first case w=z. In the second w=z+x+x'−1. If x=x' on even a single comparison in the second case, then z=1−x, w=x. Repeat just this face list with x constant on all rows, z=1−x between bases, and the same hand throughout. Indeed for any seam the next row in its own lower-base ordering has successive bits w,y', giving the original x,z. This is a periodic array. Likewise the first case with x=x'=z immediately gives a constant array. By the realization lemma we may thus discard both situations. The remaining equal-hand steps copy the intervening bits, while the base bits are copied or complemented uniformly.

On an opposite-hand seam the parity of x+y alternates. Thus every other base has y=x (call its upper bit e), and the rest have y=1−x (call their upper bits o). Each interval has one of each. For C=1 we get e=z=w=0. In that case the whole row transfers by copying or complementing each of four residue classes separately. This also holds on equal-hand seams by the exclusions above. Indeed index triangles consecutively on each row so that the k bases on opposite banks align, with the intervening triangles also aligned. The base parity changes each time we descend. Only finitely many indexed words occur up to shift and hand, so a repeated row gives a period by the [row cut](heading-species-row-shifts.md).

## Fourteen local types when C=3

Now e+z+w=1. Use d=0 when the upper steps are i then j and d=1 in reverse order. The following bits of a 14-bit mask describe the face lists occurring in the source array up to reflection and the orientation of reading an interval. Use zero-based indices.

* On an opposite-hand seam let b=0 if e is the left upper base and b=1 if it is the right. The index is 3(b XOR d) plus 2 if e=1, or plus (z XOR o) if e=0.
* On an equal-hand seam with y=x use 6+z if x differs from x', and 8+x otherwise (then z=1−x).
* On an equal-hand seam with y=1−x use 10+z+2t, where t=x if d=0 and t=x' otherwise (then x differs from x').

Each encoded list may be freely decoded in all the stated orientations. Reflection in the abstract vertical direction interchanges left and right and toggles d. Reflection in the horizontal seam interchanges the banks and negates hands. For opposite hands the latter keeps d and complements o, swapping z,w. Thus for e=1 both choices of o occur, and for e=0 only z XOR o matters. For equal hands a half-turn interchanges the banks and reverses the order while keeping d. This exchanges the two unequal upper endpoints in the copying case. In the complementing case it preserves the endpoints and intervening bit. These operations are on oriented face lists, as permitted by the realization lemma. An opposite-hand seam supplies at least one type in 0–2 and one in 3–5.

## Finite proof and replay

The [exact replay](../searches/heading-central-odd.py) uses the locked arisearch Python standard library, whole integers, no seed or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/heading-central-odd.py

Try all masks having both required opposite-hand groups. For each width n use vertices (word,h,d) with n bits giving consecutive triangles of a single row in fixed horizontal columns, h=0,1 indicating the parity of triangles based on the seam below, and d as above. Opposing base triangles lie in the same column, so h toggles at each descent. There are exactly 4·2^n candidate vertices. A directed transition chooses one of four rules for this seam, the two equal-hand rules and two possible phases of the e bases at an opposite-hand seam. Only the latter two toggle d. For every successive pair of bases, the upper triple determines the lower triple uniquely as above and its mask entry is required. At open ends an intervening bit outside every tested triple can be chosen arbitrarily for the lower word. Wrapped tests include the interval through the end in cyclic indexing and have n divisible by four. Thus open tests retain every actual n-column strip and wrapped tests enforce every local face of a horizontally n-periodic array. There is no quotient by rotation, shift or complement of these words.

Remove vertices with no surviving outgoing edge until stable. Nonempty survival is equivalent to a directed cycle by finiteness. An actual source gives an infinite downward path at every open width. A wrapped cycle conversely gives a periodic array using only source face lists, hence a physical periodic alternative by six-tile realization. Discard masks with wrapped survival or open failure. Complete counts were

| test | masks remaining |
| --- | ---: |
| initial | 12544 |
| wrapped 4 | 2693 |
| open 7 | 632 |
| wrapped 8 | 551 |
| wrapped 12 | 63 |
| open 9 | 0 |

This exhaustion proves the stated conditional alternative. A wrapped mask witness alone would not give actual polygons or a new plane tiling without a geometric realization of the required source lists.
