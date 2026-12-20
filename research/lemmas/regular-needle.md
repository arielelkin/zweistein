# A regular pentagon and any equilateral pentagon

20 December 2026. [Independent review](../reviews/regular-needle.md) passed.
[Exact drawing](../certificates/regular-needle.json), atlas ID
`regular-needle-pair`. No priority claim. Compare the
[source record](../literature/two-convex-primary-boundary-2026-10-19.md).

**Theorem.** Let R be a regular pentagon and Q a genuine convex
equilateral pentagon. Their side lengths can differ. The unmarked
pair tiles the plane if and only if Q tiles alone or the sides have
equal length and Q is the following pentagon, up to scale and
isometry. In degrees let

    cos β = −1/2 − cos 108,     90 < β < 108.

Start at the origin and use five unit vectors of arguments
−108, −β, 0, β, 108 in that order. In all tileable cases there is a
doubly periodic tiling. The witness used for necessity may involve
reflections, partial contacts or just one shape.

## The exceptional partner

The vectors close by the cosine equation. Their arguments in cyclic
order have successive differences strictly between 0 and 180. The
five interior angles are 36, 72+β, 180−β, 180−β, 72+β.
Three regular corners and the 36° tip fill a turn.
A regular corner and the two different remaining angles also fill
a turn. The [drawing check](../searches/regular-needle-drawing.py)
verifies a rectangular repeat with two copies of each shape.

Here are the exact placements in complex notation. Call the vertices
of Q in the given order q₀ through q₄. Start R at q₁ with successive
side arguments 72,144,216,288,0, calling its vertices p₀ through p₄.
Adjoin both half-turn images under z ↦ o−z for o=q₁+q₂. Use as
translations (1+√5)/2 and p₁+p₂−o. The latter is purely positive
imaginary. The checker uses algebraic numbers to verify convexity,
the side pairings with opposite traversals modulo these translations,
and equality of total area with the rectangle area. This suffices
since in the periodic family the covering multiplicity off the edges
is locally constant across each open edge segment by cancellation.
Join any two generic points by a path avoiding the locally finite
vertices and edge intersections. Multiplicity is constant and thus
one by area. Local finiteness and closedness give coverage everywhere.

## Necessary angle data

Assume Q cannot tile alone. Otherwise use the
[periodic singleton theorem](pentagrid-pentagon-monohedral-filter.md).
R cannot tile alone, since no positive number of regular angles
sums to 180 or 360. Number Q's corners cyclically 0 through 4 with
angles aᵢ. Their sum is 540. No two different indices have angles
summing to 180, by the Type 1 and Type 2 constructions for an
[equilateral pentagon](pentagons-six-lengths.md). At least one angle
is irrational in degrees by the [five-direction proof](new-angle-equilateral-rational-obstruction.md).
That proof would otherwise make Q regular or give a periodic singleton.
Two regular pentagons of arbitrary scales cannot tile, by the same
angle test.

For any consecutive indices i,j one has aᵢ+2aⱼ>180 by the isosceles
triangle of the two edges meeting at i. A useful further identity
comes from splitting the unit boundary vectors into the two meeting
at i and the other three. Put y=aᵢ₊₂ and z=aᵢ₊₃. The squared length
of each sum is

    2−2 cos aᵢ = 3−2 cos y−2 cos z+2 cos(y+z)
                = 1−8 sin(y/2) sin(z/2) cos((y+z)/2).

Thus aᵢ>60 exactly when y+z>180. Equality is excluded by the
supplementary pair test. At most one angle is below 60. Two
consecutive such angles violate the isosceles inequality. For two
at 0 and 2, the sums a₂+a₃ and a₄+a₀ are both below 180, contradicting
the polygon sum.

Call the case a₀<60 sharp, choosing the least angle first in all cases.
In the sharp case a₁+a₄>360−a₀, so a₁,a₄>120, and a₂+a₃>180−a₀.
The two outer unit vectors of the three-side sum have resultant
length 2 cos((a₂+a₃)/2)<2 sin(a₀/2). Adding the middle vector gives
length 2 sin(a₀/2). Therefore 4 sin(a₀/2)>1 and a₀>28 since
sin 14° < 14π/180 < 1/4.

## Order in the pentagon

Extend the [obtuse ordering argument](obtuse-three-completion.md#ordering-an-equilateral-pentagon).
For each i set d=aᵢ−aᵢ₊₂ and f=aᵢ₊₃−aᵢ₊₄. Align the mean direction
of sides i and i+1 with zero. The two sides i+2 and i+4 have mean
direction 180+d/2, using arguments increasing through side i+3,
whose direction is 180+(d−f)/2. Thus transverse closure reads

    −2 cos((aᵢ₊₃+aᵢ₊₄)/2) sin(d/2) + sin((d−f)/2) = 0.

If aᵢ₊₁>60 the coefficient of sin(d/2) is positive. Since
|d−f|<360, d and f are both zero or have the same strict sign
with |d|<|f|. In the remaining case i=4 with a₀ sharp the
coefficient is negative of magnitude less than one by the preceding
resultant bound. Also |d|<60, |f|<60 since a₁,a₄>120 and
60<a₂,a₃<120. Hence d,f again agree in sign including zeros, now
with |f|<|d| when nonzero. Reflect to make a₁≤a₄. The five sign
equalities give a₀≤a₃≤a₂≤a₁≤a₄. The checker tests this implication
on all five-tuples of ranks 0 through 4 with repetitions.

## Three exclusions and one retained case

In any cyclic order in either hand write the angles A,B,C,D,E.

1. E=144 and B+C=252 are impossible together. The three consecutive
   unit sides with intervening angles B,C have outer headings
   separated by 108 and the middle heading strictly between. Their
   squared resultant exceeds 1+8 cos²54. The other two give
   2−2 cos 144, strictly smaller since the difference of the bounds
   is (7−3√5)/2 > 0.
2. B=144, A+D=144 and C+E=252 would force A=60. With e(t) the
   unit vector of argument t, the side headings starting at A are
   0,36,216−C,252+A−C,180+A. Move the third and fourth vectors to
   the other side of the closure equation and square magnitudes.
   This gives (1+2 cos 36)(1−2 cos A)=0, impossible.
3. D=84 and A+B=204 exclude A=48 and A=78. Apply the squared
   resultant identity at D. The polynomial for
   1−2 cos A−2 cos B+2 cos 204+2 cos 84 has nonzero remainder modulo
   the 60th cyclotomic polynomial in e(6) for both A values.

When the side lengths agree, exclude the case a₀=36,
a₁+a₂=a₃+a₄=252 from the impossibility check. To identify it, start
side zero at heading −108. Sides two and four have headings 0 and
108. The remaining two have headings strictly between −108 and 0,
and between 0 and 108 respectively. Their sum is negative real and
nonzero by closure. Hence the headings are opposite numbers, and
the real part gives exactly the defining cosine equation.

## Whole and partial contacts

For equal lengths one can choose a whole-edge witness. At a T the
two sides on the straight part of the fan and the edge supporting
it have different endpoint grids. All their lengths are one after
normalization. A maximal straight run therefore extends infinitely
both ways. Indeed a finite endpoint must be a common endpoint of
both banks and unit subdivisions from it agree. The infinite lines
bearing T's are parallel since at a crossing both sides of each
line must have a vertex there. They are locally finite since tiles
are locally finite. Shift the regions between consecutive lines
parallel to them, making both grids agree at each line. Start with
any region and proceed separately in each direction. These independent
translations preserve all internal matches, and the shifted regions
still cover the same strips or half-planes. This removes every T.

Use subsequential limits of vertex counts in growing squares per
copy of Q. Both species have positive lower density by
[uniform occurrence](two-type-uniform-density.md). Area packing
makes the fixed-width boundary errors negligible. With each regular
corner denoted by 5, use all multisets of native labels summing to
360 at full vertices or 180 at T's. Each T carries one additional
flat sector. Assign each multiset a nonnegative frequency. Total
occurrence counts must be one for each Q label and five times
the relative R frequency for label 5. A positive multiset must
satisfy its angle equation. Moreover take a nonzero vector v of
length five summing to zero, extended by v₅=0. Require every positive
multiset to sum to zero on v. Such a vector exists by applying a
rational-linear functional vanishing on 1 but nonzero on some
irrational angle in the span of the angles and 1.

For equal lengths impose the following necessary condition at each
positive full multiset. At any occurrence i take two distinct other
occurrences j,k for the neighbors across its outgoing and incoming
sides. There must be a positive full multiset containing i+1 and
one of j±1, and one containing i−1 and one of k±1, with multiplicity.
Advance Q indices cyclically and leave label 5 unchanged. Indeed
these are the opposite endpoints of the two whole sides. Refine
by the finitely many signed orders and neighboring stars to see
that some choices have positive frequency. There is no assumption
of a coherent hand.

For unequal lengths let F count full vertices containing regular
corners. Each also contains Q corners since the regular angle does
not divide 360. Let H count T's and J those with a regular corner,
which must also have a Q corner. There are at least 2F+J rays
between native sectors of different species. On each such ray the
shorter edge ends strictly inside the longer. This gives a T at
bounded distance, on one of whose two straight rays the contact
began. Each straight ray at a T receives at most one such charge,
since the charge comes from the common start of the actual sides
on its two banks. Therefore

    2F + J ≤ 2H.

This count is in the limit. It needs no bound on a complete bank,
no alignment and no assertion that the reverse implication holds.

## Exact check

[Angular checker](../searches/regular-needle.py). Generate multisets
of size at least three for full sums, two for half sums. Keep those
whose lower estimates add to less than the target. For Q these are
60 at all corners in the nonsharp case and 28,120,60,60,120 in
the sharp case. For R use 108. A regular-only sum cannot hit either
target. The counts before angle testing and outcomes are

    Q case       lengths      full    half   avoiding all escapes
    nonsharp     unequal       372      20   UNSAT
    nonsharp     equal         372       0   UNSAT
    sharp        unequal       343      30   UNSAT
    sharp        equal         343       0   UNSAT

The constraints above exhaust the possibilities under singleton
exclusion and outside the displayed equal-side case. The four
UNSAT results rely on Z3's exact linear arithmetic with Boolean
connectives, without proof traces. Use the repository environment
with assertions enabled and default solver settings. The commands
have no search cap, seed override or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-needle.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-needle-drawing.py

The second script checks the exact algebraic geometry independently
of the angular tests. Only the atlas serialization uses rounded
coordinates. Discovery used exploratory real-valued closure fits and
small cyclic lifts of candidate pairings, neither used in the proof.
An early partial-edge probe omitted half-fans made entirely of Q,
and was discarded. The final check enumerates all such fans.
