# Let the two hands of a Hat deform separately

19 December 2026. [Independently reviewed](../reviews/rereview-parents.md).
No priority claim. Compare the [fixed four-piece cut](../searches/hat-four-pentagon-deformation-gate.md)
and [six spokes](../searches/hat-six-spoke-inner-hexagon-obstruction-2026-11-21.md).
The source comparison is [here](../literature/two-convex-primary-boundary-2026-10-19.md).

## Parents and result

Use degrees. Start at h₀ = (0,0) and take the following 14 straight steps
in order, multiplying each unit direction by its length.

    base direction   −150 −60 0 0 60 −30 30 120 180 90 150 −120 180 −90
    length              b   1 1 1  1   b  b   1   1  b   b    1   1   b

Add t to each direction marked b in the second row, even when b = 1.
Both groups of vectors close separately. Suppress the flat point between
the two eastward steps to obtain h₀ through h₁₂ in counterclockwise order.
Use b > 0, −90 < t < 90 and require a simple polygon H(t). Thus H(0)
is Tile(1,b). The idea is to let the opposite hand have its own geometry,
using the reflection of H(−t). Reflecting back does not affect a dissection.
The [quarter-notch example](quarter-notch.md) motivates keeping long
boundary chains on a single convex piece and using a short internal side
to force the grouping.

**Theorem.** Suppose 0 < d < 90 and H(d), H(−d) both admit finite
dissections into convex pieces drawn from the same two congruence
classes, with reflections allowed. In each dissection assume that
each of the two arcs

    A = h₀ h₁ h₂ h₃ h₄        B = h₄ h₅ h₆ h₇ h₈

lies on the boundary of one piece for that arc. Then some class admits
a periodic monohedral tiling. The two outer arms of each arc can be
proper subsegments of native sides. All cuts elsewhere are free, including
the other five edges of the parent boundary and every interior junction.
There is no bound on the number of pieces or their side counts.

The theorem is independent of whether the parents force a hierarchy or
even tile. It does not treat d = 0 or a cut splitting one of these four
arcs between pieces.

## Why this angular deformation

As a finite check on the source, retain the first H supertile of
[the exact Hat recurrence](../searches/source-decoration-hat-patch.py),
including a marked midpoint on every double step. Allow two independently
shaped parents for the two hands, with 14 straight steps each.
Require precisely the old equalities at paired steps and the old complete
vertex incidence sums. Lengths are positive and sector angles lie strictly
between 0 and 360, counting flat sectors as 180. After normalizing one
length, any realization must use H(t) and H(−t) up to isometry.

Indeed [the check](../searches/newparent.py) identifies both endpoints of
each marked segment in the quadratic field of √3. On 25 faces there are
35 distinct paired index types giving length differences of rank 26
on 28 variables. The constant vector and the b indicator in both hands
are independent kernel vectors. The 34 distinct complete corner multisets
give a matrix of rank 27 on 28 angles, with one column per marked
position in each hand, counting multiplicity. Relative to the undeformed
angles the null vector in the first hand is

    (0,1,0,0,0,−1,0,1,0,−1,0,1,0,−1)

and in the second hand its negative. These are precisely the changes
per degree in the proposed family. Side lengths and angles in order
determine each parent up to isometry. This verifies necessity only for
these marked incidences. The check is independent of the dissection proof.
Replay in the locked environment with Python 3.12.16 and SymPy 1.14.0.
There is no sampling, solver or cap.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/newparent.py

## Three constraints on sharing a shape

Suppose there is no periodic omission. All pieces have at least five
genuine sides, since triangles and quadrilaterals tile periodically.
Write A₊, B₊ for the arcs of H(d) and A₋, B₋ for those of H(−d).
Set α₊ = 90 + d and α₋ = 90 − d.

First d < 30. In H(−d) the point h₄ must lie strictly left of the
directed line h₀h₁. A point strictly to the right violates the
support condition. At equality the chord h₄h₁ lies on the support
line, so this chord closes the convex boundary chain h₁h₂h₃h₄.
The piece is the quadrilateral with exactly these four corners, which
has the excluded periodic omission. Equivalently, projecting the three
remaining steps onto the left normal gives

    (3/2) cos d − (3√3/2) sin d > 0.

The internal triples of A and B have respective angles (α,120,120)
and (120,α,120) and must be consecutive genuine corners. The actual
lengths between these three corners are respectively (1,2) and (b,1).
Each triple uses exterior turn 210 ∓ d according to the sign of t.
To compare two pieces in one class, identify them by an isometry,
allowing reversal. Thus their triples are intervals of three positions
on a common cycle of genuine corners.

**1. A₋ and B₋ cannot share a shape.** Together they require over 420
degrees of turn before subtracting shared positions. Overlap at just one
position requires this to be an endpoint of both triples, hence a 120
corner, saving only 60. All three positions cannot coincide because
the middle angles differ. Thus they overlap in exactly two positions,
with the central α₋ of B₋ on the initial α₋ of A₋. The h₁h₂ length 1
of A₋ is then either the 1 or the b of B₋. The latter requires b = 1,
in which case the B₋ arm data are symmetric.

In the frame of A₋ this forces its h₀ to be the preceding 120 corner
of B₋, at distance b from h₁. There must be a further boundary segment
of length at least b preceding h₀, arriving at direction 150 − d.
Mark Y on it at distance b from h₀ and X = h₄. In counterclockwise
order the chain from X back to Y has all directions between 60 and
150 − d, by convexity and the turns already used. It cannot decrease
in height. Yet the two heights are

    y(X) = −b sin(30 − d),      y(Y) = −b sin(30 + d) < y(X).

**2. Opposite signs sharing a shape, with at least one B.** The two
triples use 420 degrees before overlaps. They share only 120 corners
since the α angles are distinct and below 120. A B triple has its
120 corners separated by its α corner. Both cannot lie in the other
triple, since the route around the other way between them has at
least three edges. Therefore exactly one 120 corner is shared.
The total turn is exactly 360, so the common shape is a pentagon.
In cyclic order, choosing the sign s of the first α as convenient,

    angles    α_s   120   120   α_{−s}   120
    lengths    l₀    l₁    l₂      l₃     l₄

where lengths are outgoing. Either l₀ = l₃ or l₂ = l₄ would give
the periodic Type 2 pentagon, since the α corners are supplementary.
Here only the known sufficient Type 2 construction is used, as in the
[angle restrictions](pentagons-six-lengths.md).

For B₋ and B₊ the pairs {l₀,l₄} and {l₂,l₃} both equal {1,b}.
Avoiding the periodic equalities requires l₀ = l₂ and l₃ = l₄.
Orient l₁ east. The first three vectors sum east, while the last
two sum in direction 180 + s d, which prevents closure.

For A_s and B_{−s}, begin with A's triple in the displayed order.
Then l₀ = 1, l₁ = 2, l₂ ≥ 1 and l₄ ≥ b. The B triple gives
{l₂,l₃} = {b,1}. Excluding l₃ = 1 forces l₂ = 1 and l₃ = b.
The first three vectors sum to (3,0) and the last two have directions
150 + s d and 210 + s d. Rotating the closure equation by −s d gives

    b = √3 cos d + 3s sin d,     l₄ = √3 cos d − 3s sin d.

Therefore s must be negative.

**3. The only possible assignment.** B₋ can share with none of the
other three arcs, so let its class be Q and the other class P. By
the A₋, B₊ computation, writing u = cos d and v = sin d,

    P angles    α₋ 120 120 α₊ 120
    P lengths    1   2   1  b   z        b = √3u − 3v, z = √3u + 3v.

## The remaining assignment overfills H(−d)

Work entirely in H(−d). At h₀ the copy of P on A₋ extends beyond h₀
along its native side of length z > b. The remaining sector at h₀
is 240 − 180 = 60. Every P corner exceeds 60. Thus Q has some corner
at most 60 in addition to its B₋ triple. Its exterior turn at that
corner is at least 120 and the triple uses 210 + d. It has no second
such corner, and all other angles outside the triple are greater than
150. If the small corner is less than 60 the sector could in principle
contain several copies. In fact it exceeds 30 since the available turn
is only 150 − d. Thus exactly one Q fills the sector with a 60 corner.

The parent angle at h₁₂ is α₊ < 120. It cannot split since all angles
are at least 60. Q has no α₊ corner, so a second P occupies it.
This P has adjacent sides 1 and b. Its arm along h₁₂h₀ of length b
cannot reach h₀, already filled by the first P and Q. In particular
this second copy differs from the first since the first occupies only
a flat sector at h₀ with neither boundary ray along h₀h₁₂. Hence b > 1
and the second P extends past h₁₁ along h₁₂h₁₁ of length 1. A 60
sector remains there too, requiring another Q. These two Q copies
are different since Q has a unique 60 corner.

Neither Q can be the B₋ piece. At h₀ the remaining sector runs from
30 − d to 90 − d, so a convex Q there cannot contain h₄ of negative
height. At h₁₁ the remaining sector runs from 0 to 60, also excluding
h₄. Thus there are at least two P and three Q. For a lower bound on
Q area use the polygon of its B₋ arc closed by the straight chord.
Summing successive cross products and dividing by two yields

    area(P)       = √3 (3u² − 1)
    area(Q)       ≥ √3 (19/4 − 3u²) − 9uv
    area(H(−d))   = √3 (20 − 12u²) − 36uv.

Consequently the required excess of piece area over parent area
is at least √3 (5/4 − 9v²) + 9uv. This is positive since b > 1
implies 0 < v < (√3 − 1)/3 < 1/4. The contradiction proves the theorem.

Exploratory angular-pattern enumeration, polygonal Spectre edge tests
and symbolic scratch work are discarded. The next design would have
to break at least one long arc, change the marked contacts, return to
zero angular drift or cross parent boundaries.
