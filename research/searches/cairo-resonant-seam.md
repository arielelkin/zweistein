# A rank-nine mixed resonance with an infinite four-letter seam

18 December 2026. **Exact packing. [Independent project review](../reviews/cairo-bank-basis-fresh-2026-12-18.md) passed.**
This pair realizes three mechanisms with the same two polygons.
An entire line supports independently switching banks with unbounded
discrepancy. A side of the octagon can host a one-T block of two
pentagon arms. A different octagon corner supports a fully matched
trivalent star with two isolated 120-degree pentagon corners. The
last two are separate local patches. The
[Cairo proof](../lemmas/bank-basis-cairo.md) excludes every extension
to a plane tiling. This is a failed construction, with no plane tiling
claimed for the atlas.

## Exact geometry

Use positive radicals. Set

    r = √3, t = 2^(1/5), x = 1, w = (11+√5)/10,
    y = 3−rw, z = 2r−2w, L = 2w.

Take the same A as in [the finite two-letter banks](fault-bank-words.md),
with counterclockwise vertices e,a,b,c,d

    (0,0), (1,0), (3/2,r/2), ((3−y)/2,r(1+y)/2), (0,z).

It has successive lengths x,x,y,w,z and angles 90,120,120,90,120.
The four arms at its right angles all have distinct lengths.

Define C,S as the cosine and sine of 7.5 degrees, and f,g as the
cosine and sine of 37.5 degrees. Equivalently

    C² = (4+√6+√2)/8,   S² = (4−√6−√2)/8,
    f² = (4+√6−√2)/8,   g² = (4−√6+√2)/8.

Set

    m = t/1000, n = t²/1000, p = t³/1000,
    l = 2[w(2−g−C) − mS − nf − p/√2],
    h = rl/2 − mC − w(f−S) + ng + p/√2.

B starts at the origin and uses these edge directions and lengths
in counterclockwise order, with degrees in the first row.

    0    90   97.5   127.5   187.5   217.5   225    240
    L    h     m       w       w       n      p      l

The last six unit directions are (−S,C), (−g,f), (−C,−S),
(−f,−g), (−1/√2,−1/√2), (−1/2,−r/2). Thus l closes the
horizontal component and h closes the vertical one. For positivity
one can square the radicals to obtain

    991 < 1000C < 992,   130 < 1000S < 131,
    793 < 1000f < 794,   608 < 1000g < 609.

So 2−g−C exceeds 0.399 and r(2−g−C)−f+S exceeds 0.027.
Also m+n+p < 0.014 and m < 0.002 by t < 2. Hence l > 0 and
h > 0.027w−0.014r−0.002 > 0. The turns are all strictly between
0 and 180 and sum to 360, giving a genuine convex octagon.
Its first two corner angles are 60 and 90. Its projection on the
first edge lies in that edge, since the horizontal coordinate is
nonincreasing after the first step.

## Rank and singleton checks

The A span is the entire field F = ℚ(√3,√5) as a rational vector
space. Indeed x,w give 1,√5 and z,y then give √3,√15.
All direction components belong to K = ℚ(exp(2πi/48),√5), an
extension of ℚ of degree 16 or 32. The number t has degree five
over ℚ by Eisenstein. Thus five divides [K(t):K] by the tower law,
and the degree over K is five. In particular 1,t,t²,t³ are
independent over K.

In a rational relation modulo F on h,l,m,n,p, write α,β,γ for
the coefficients on h,l,p. Comparing t³ coefficients gives

    α(√2−√6)/2 − β√2 + γ = 0.

The three radicals 1,√2,√6 are rationally independent, so
α=β=γ=0. Comparing t and t² kills the remaining two coefficients.
Consequently these five B slots form a basis modulo A. The other
three B slots are exactly 2w,w,w, and the joint rank is nine.

A alone is excluded by the [private-arm argument](../lemmas/partial-contact-cairo-private-arms.md).
For B alone, let N,F',H count tiles, full stars and T stars in a
large square of side R. The angle and incidence sums give
2F'+H=6N+O(R) and 8N ≥ 3F'+2H+O(R) ≥ 9N+O(R),
impossible since N grows quadratically. Thus the hypotheses of
the arbitrary-partner Cairo result hold.

## Infinite seam

On the upper bank choose any bi-infinite word over x,y,w,z.
For each letter place A above the axis with the corresponding
oriented base pointing right, followed by B on its first edge.
Successive bases abut. The A base choices and horizontal overhangs
past the right end are

| Letter | Base | Overhang |
| --- | --- | --- |
| x | e to a | x/2 |
| y | c to b | x/2 |
| w | c to d | z/2 |
| z | e to d | w/2 |

The indicated hand is determined by placing A above its base.
Every A has left angle 90 and right angle 120, so its consecutive
neighbors occupy complementary sectors in the upper half-plane.
Convexity separates each consecutive pair. The left right angle
prevents any overhang to the left. At the right endpoint the next
side has inclination 60, followed by a side of inclination at
least 120. Projection along the base therefore gives precisely the
displayed overhang. Since every overhang is less than L and each
B projects into its base, nonconsecutive tiles are also separated.

Reflect a second such bank across the axis. Choose the starting
point of cell 0 at 0 above and at t below. All upper breakpoints
are in F and all lower ones are in t+F. The banks have no common
endpoint, regardless of the two words. At every joint the two tiles
on that bank cover a half-neighborhood by complementarity, while
the other bank has a side interior there. Thus the entire axis is
one infinite block of a packing, covered on both sides locally.
The outer boundaries are left exposed.

For a specific nonperiodic choice, use x above except at indices i
with |i|=2^j for j ≥ 0, where y,w,z cycle in order by j. Below
use y except at |i|=3^j, where x,w,z cycle. The exceptional indices
are infinite with arbitrarily long gaps, excluding any nonzero
index period. The L sides are strictly longer than every A base,
so a translational period along the seam would induce an index
period. At horizontal position R tending to infinity the number
of upper x bases completed is R/(L+x)+O(log R), since only
O(log R) cells deviate from the constant word. Below it is
O(log R). The coefficient of x in the difference of the two most
recent endpoint positions, in the independent basis x,y,w,z,t,
therefore diverges, while the physical difference stays bounded
by the maximum base length.

## Two other exact contacts

Number the octagon vertices 0 through 7 by outgoing edges. Let H
denote A translated by −d and rotated through −30 degrees. This
puts d at the origin and c at (w,0), with A below the axis.

* Pair the base of B against H and its reflection in the vertical
  line through (w,0). Both A copies meet at their 90-degree c
  corners with a whole y spoke, each projecting only to its own
  side of that line by convexity. This is a one-T block on L=2w.
* Translate B by minus vertex 4. Its two rays there point at 307.5
  and 187.5 degrees. Reflect H in the horizontal axis and rotate
  the result by 307.5 degrees. Rotate a second H by 187.5 degrees
  without reflection. Their w sides fill the two w sides at B's
  vertex 4 and their z sides match along the remaining ray at 67.5
  degrees. The three 120-degree sectors have disjoint interiors
  and fill a neighborhood. The two far w endpoints have an A
  right angle against a B angle of 150 each. This is the star
  requiring 7/3 in the [credit calculation](../lemmas/bank-basis-cairo.md#star-payments).

These are local contacts only. They are not asserted to coexist
with each other or with the infinite seam.

## Replay

[Exact check](cairo_resonant_seam.py) and
[rounded inspection data](../certificates/cairo-resonant-seam.json).
The finite calculation uses all four directed A bases beginning at
a right corner, the specified B orientation, two contact triples,
and cells −10 through 10 on each bank of the specified infinite
example. It checks radical bounds, positivity, projections and the
specified arm alignments, then reproduces 84 sample tile poses plus
the two triples. Separation and the infinite assertions use the
proof above. No classification of all other contacts is attempted.
SageMath 10.9 and Python 3.12.16 use real algebraic arithmetic for
the comparisons. Rounding enters only for display. No solver,
randomness, resource cutoff or symmetry quotient. Replay completed.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/cairo_resonant_seam.py

Append `--write` to recreate the inspection data. No priority claim.
