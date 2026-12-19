# The central normal midpoint case with even reflected total

18 December 2026. Internal proof awaiting independent review. Depends on the [odd case and its definitions](heading-central-odd.md), [middle-base argument](heading-middle-base.md), [midpoint projection](heading-midpoint-projection.md), and [face-list realization](heading-array-realization.md).

Use the same normal midpoint changes u,−u with u nonzero in the triangular array and the same C. The pair admits a tiling with a nonzero translation also for even integral C. Without an opposite-hand seam we already have the one-hand projection result. Otherwise C is in [0,8], and complementing the species suffices to reduce to 0,2 or 4. For C=0 a switch has all six bits zero. Repeating the zero species with alternating row hands gives an array using only that list and its reflections. The face-list lemma gives the period.

## C=4

Complement species on one color of the checkerboard of the formal triangles, and in addition complement species on all rows of one hand. Up to simultaneous complement the upper bits are X,Z,X'=x,1−z,x'. The lower bits Y,W,Y' are 1−y,w,1−y' at equal hands and y,1−w,y' at opposite hands. Thus both original midpoint identities are exactly

    X+X'+Y+Y' = 2(Z+W).

This is all that the middle-base proof requires. Its finite-row conclusion includes an additional color phase bit when recovering the original species. In particular any recentering therein preserves the checkerboard and hand data by compactness.

## C=2

Retain the two equal-hand rules of the odd proof, including the two periodic exceptions eliminated there. At an opposite-hand seam the parity of x+y is constant. Thus either

* y=x throughout and x+x'+z+w=1, or
* y=1−x throughout and z=w=0.

This gives a 13-bit mask with five possible indices for opposite hands. Use d as in the odd proof and put t=x when d=0 and t=x' otherwise.

* At an opposite-hand copying seam the index is 0 for x=x'=0, and 1+t for the mixed pair. Indeed 00 permits both choices of z by reflection interchanging banks, and the mixed cases have z=w=0 with left-right reversal toggling d.
* At an opposite-hand complementing seam the index is 3+(x XOR x'). Interchanging the banks complements both endpoints and left-right reversal toggles d. Both intervening bits vanish.
* Equal-hand indices are those in the odd proof decreased by one, occupying 5 through 12.

As before every decoding is authorized by the listed source configuration up to the allowed reflections. Each of the four rules chosen for an entire seam determines the complete lower triple on every interval. Only its corresponding mask entry is required.

The [replay](../searches/heading-central-even.py) uses the same width graph as the odd proof, with these four rules. Wrapped widths may now be any even number since the switch rule has no alternating e bases. The domain comprises all 13-bit masks with some opposite-hand entry and all 4·2^n vertices at each stated width n. The script uses the locked standard library, no seed or timeout, and whole integers.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/heading-central-even.py

The complete counts after discarding masks admitting wrapped cycles or lacking open cycles were

| test | masks remaining |
| --- | ---: |
| initial | 7936 |
| wrapped 2 | 3392 |
| wrapped 4 | 1095 |
| open 7 | 198 |
| wrapped 6 | 0 |

Together these arguments settle all distinct midpoint changes when combined with the noncentral, balanced, transverse and distinct projection tests. The conclusion depends on the triangular array hypotheses throughout. There is no particular new pair or tiling here.
