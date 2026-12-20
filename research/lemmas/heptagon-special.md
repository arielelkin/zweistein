# Exceptional angles 70°, 80° and 82.5° in the pentagon–heptagon dissection

20 December 2026. **[Independently reviewed](../reviews/heptagon-family.md#separate-review-of-the-local-coefficient-lemma).** This local
lemma supplements the [parameter argument](../proofs/zweistein.md).

**Claim.** For the shapes below, allow arbitrary isometries, partial
contacts and omission of either shape. At each tile corner sum the
formal coefficients of t over all tile corners at the point, counting
a straight sector as zero. In any plane tiling every such sum is
nonnegative when t is 70°, 80° or 82.5°.

Use degrees, 0 < x < 1, c = (√3/2) cot t, s = 1−x,
r = √(3/4+c²), b = (1/2+c+x)/√3, and b ≠ 1. In particular
0 < c < 1/2 and √3/2 < r < 1. The cyclic data are

    P       A       U      R      U      B
    angle   30+t    120    90     120    180−t
    length  b       b      1      x      r

    Q       C        D      U      E       D      E       F
    angle   300−2t   t      120    240−t   t      240−t   2t
    length  r        1+s    1      r       s      r       r

Lengths start at the indicated corner. At 80° the E and F angles
coincide. Their letters distinguish their positions on the tile.

## Angle sums and sides on a ray

Every angle exceeds 60°, so at most five corners occur. Among
multisets of two to five corners the only sums of 180° are BD and RR,
both with coefficient zero. The 360° lists at all three angles have
the following common entries of coefficient zero.

    AAC    AER    BBF    DEU    UUU    BBDD    BDRR    RRRR

The extra lists, split by sign of the coefficient, are

    t        negative       positive
    70       BCR            AFU AADR ADDU
    80       BBE BCU CCD    AFR DFU ADDR DDDU
    82.5     CCR            ADF ADDD

One can check this by direct addition or reproduce the complete table
of 1,278 multisets with the [exact check](../searches/heptagon-angles.py)
and its [record](../certificates/heptagon-angles.json).

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/heptagon-angles.py

Call a point full if no tile side contains it in its relative interior.
Thus A, U, C, E and F are always full. Where two sides start on the
same ray, the shorter would end inside the longer. In particular:

1. Sides starting at B, D, R or F cannot be shorter. Their far
   corners are full.
2. Neither side starting at C can be shorter. The far F is full.
   If the far D were inside a longer side on this same ray from C, BD would be required.
   Along the ray separating D and B, the length 1+s from D to U
   would meet x or r from B, both shorter and ending at full points.
3. If a side ends short at B or R and the longer side has a full far
   end, the remaining length equals a single side from D or R,
   respectively. Indeed BD or RR is required at the split, and that
   next side itself ends at a full point. Its length is therefore
   r, s or 1+s after B, and b or 1 after R.

At 70° and 82.5° the negative entries BCR and CCR are impossible.
The unit side at R would face a shorter side at B or C, contrary to
the first two observations.

## The 80° case

We use 2b > x and the strict inequality

    1/2+c > (√3−1)r.

For the latter, substitute c = (√3/2) tan 10° and
r = √3/(2 cos 10°). It reduces to z = 2 cos 50° > 3−√3.
Indeed z > 1 is a root of Z³−3Z+√3, which increases for Z > 1
and takes the value 45−26√3 < 0 at 3−√3. Consequently

    b=x  implies b>r,
    b=r  implies 1/2 < x < r.

For the lower bound use x = √3r−1/2−c > 3/2−1.

**BCU.** B and C must match at length r, so B has length x
towards U, even if x=r. All sides from B and C are shorter than
one and cannot end short, so this U has sides b,b. Against x,
the b side must match exactly. If it ended short at R, the
remainder would be b or 1, but 2b > x and 1 > x. Thus b=x, so
the other b exceeds r and cannot face C.

**CCD.** Both sides of D must match r, forcing the D flanked by
two E corners and s=r. Each E must meet a D at the far end of
the corresponding side from C, since E with F would leave a
40° gap. The sides from the two C corners along their common ray
therefore both lead to F. Again a 40° gap is impossible.

**AFR.** The unit side at R cannot face F, so its b side does,
forcing b=r. Now x<r. Against the unit side, A cannot use b
ending at U. Using r ending at B would leave 1−r for a side from D,
yet s, r and 1+s all exceed 1−r.

**DFU.** Since F gives length r on both rays, the U with sides
1,1+s is excluded. Consider the two U corners on P.

* With sides 1,x, the x side must face F. If x<r, its B would
  leave r−x for a D side, smaller than each of r,s,1+s.
  Hence x=r. Along the other ray the unit side to R faces D,
  which must offer 1+s as its other choices are shorter than one.
  This requires an R side of length s=1−r, less than both 1 and b
  (here b > x/√3 > 1/2).
* With sides b,b, the side against F either matches at b=r or
  ends at R with another b filling the gap, giving 2b=r.
  If 2b=r, the other b goes to A and must equal a D side.
  But b<1/2 implies x<1/2 by the formula for b, so every D side
  exceeds 1/2. If b=r, then x>1/2. D matches F with its r side
  since s<1/2. Its remaining side s or 1+s cannot face b.
  The former ends short, and the latter would require an R side
  of length 1+s−b < b, because 1+s < 3/2 < 2b and b<1.

**BBE.** The exclusions of AFR and DFU imply every F occurs in BBF.
The E next to U has a unit side, too long to face B. The other E
has an r side to F. A B against this side must match it exactly,
so F meets A or U, contradicting BBF.

This excludes all negative entries. The claim concerns local
coefficients only. Removing positive entries in a translated limit
and recovering a parent tiling are separate steps.
