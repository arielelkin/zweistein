# The opposite Hat cannot use the same four-piece design inventory

19 December 2026. [Independently reviewed](../reviews/rereview-parents.md).
Analytic. No priority claim. Use the parents H(±d), angles α± and arcs
A, B defined in [the separate-hand deformation](newparent.md), with
b > 0 and 0 < d < 90. Both parents must be simple.

**Theorem.** Suppose H(d) has a dissection into two copies of a convex
pentagon P and two copies of a convex polygon Q with at least five
genuine sides. Its arcs A and B are each carried intact by a copy of P,
allowing either hand and allowing the outer arms to be proper parts of
native sides. For d ≠ 30 there is **no** dissection of H(−d) into copies of P and Q,
whatever the number of pieces or cuts. For d = 30, P has three successive angles of 120,
so admits the [Type 1 periodic tiling](pentagons-six-lengths.md).
In particular this repair of the
[intact-arcs construction](newparent.md) fails even if every arc in the
opposite hand can be split.

## Candidate designs in H(d)

Assume d ≠ 30. Write u = cos d, v = sin d and r = √3. Compare the consecutive triples
of angles (α₊,120,120) and (120,α₊,120) from A and B in one cyclic list
of five corners. They cannot coincide. If they share just one corner
it is 120 and the turns on all five positions sum to 360 − 2d, too small.
Hence they overlap in two positions, sharing their α₊. In the orientation
of A they yield the pentagon

    angles      α₊ 120 120 α₋ 120
    lengths      1   2   x  y   b         x ≥ 1, y ≥ b.

Indeed the 1 from the first to second angle must match the corresponding
inner arm of B. Matching it to the b arm instead requires b = 1 and
then B has symmetric data. At h₄ the two pieces must be distinct since
a single convex piece cannot follow a reflex boundary. They cannot
both extend their arms through h₄. In the standard placement the arm
of B at h₄ has native length y, forcing x = 1 or y = b. In the reversed
placement at b = 1 that arm has native length 2, forcing x = 1.
The directions of the listed sides are −60, 0, 60, 150 + d, 210 + d.
Solving both components of vector closure gives two designs.

    I     x = 1,      b = ru − 3v,        y = ru + 3v
    II    y = b,      b = 3/(ru − v),     x = 1 + 2bv

These are necessary tests. Existence of either design is not needed.

## Area test on a free dissection of H(−d)

Four pieces are necessary. Each of the four reflex vertices needs an
incident seam. Three convex pieces have at most three pairwise contact
segments. If there is a junction in the interior, all three pieces and
all three segments meet there. This gives at most three boundary
endpoints, since the intersection of two convex pieces is a single
segment or point when nonempty. Without an interior junction the seams
are noncrossing chords and there are at most two of them. To supply four
reflex vertices both chords must join reflex pairs. In either noncrossing
pairing a leaf piece inherits the boundary arc h₈ through h₁₁ or h₁₁
through h₀, giving at most four sides.

Use t = tan(d)/√3. Positivity of b requires 0 < t < 1/3 in I
and 0 < t < 1 in II. Direct signed areas, in units shown,
give the following table. One can sum the cross products of every
earlier step with every later step and divide by two. Compute Q by
subtracting P from half of H(d). The parent areas before normalization
are r b² + 3bu ± 3rbv + 2r.

    design    unit                P          Q               H(−d)
      I       r/(1+3t²)           2−3t²      2−9t+6t²        8−36t+60t²
     II       r/(1−t)²            2+2t−t²    2−t+2t²         8−16t+20t²

In each row P has larger area than Q. In II four Q already exceed
H(−d) by 12t(1−t) units, so II fails. In I with b ≥ 1 we have
t < 1/7 since b = √3 (1−3t)/√(1+3t²) decreases and is below 1 at 1/7.
Then 4Q < H(−d) < 5Q and H(−d) < P + 3Q. The three differences
H(−d) minus the indicated quantities are respectively 36t²,
30t² + 9t − 2 and 9t(5t − 1). Thus this range also fails. This
includes the reversed placement at b = 1.

## The forced Q when I has b < 1

Use e(a) for the unit vector of direction a. Here the two P meet
along a segment ending at h₄. The second P is flat there and shares
length y − b of the two y sides. It extends one unit past h₈ along
its side of length 2. Subtracting the oriented boundaries of the two
copies from the parent boundary gives the following closed walk R.

    vertices V₀,…,V₇    h₀, h₀ + b e(−30 + d), h₈ − (1,0), h₈, h₉, h₁₀, h₁₁, h₁₂
    lengths              b, 1, 1, b, b, 1, 1, b

Its directions are −30 + d, 60, 0, 90 + d and those four plus 180,
in that order. The oriented segments sum to the two Q boundaries,
counting with sign and canceling opposite segments.

First the two Q must share a segment. Otherwise all their genuine corners
except a possible point of contact must occur among the eight vertices
of R, since a sum of unbroken directed segments cannot turn there.
At a lone contact of two genuine corners one still needs a vertex of R.
Otherwise the multiset of incoming directions must equal that of
outgoing directions, requiring two strictly positive turns less than 180
to sum to a multiple of 360. Thus at least nine vertices would be needed.

Consequently their union has a simple boundary. Check that R has no
cancellation along that boundary. Only opposite sides of R can overlap.
The lines of sides 0 and 4 are distinct since det(e(−30+d),V₄) equals

    sin(90−d) + sin(30−d) + b sin(120) > 0.

Those of sides 3 and 7 are distinct since the projection of V₃ on
the right normal of e(90+d) is positive, term by term in its first
three steps. For the other pairs use

    V₆ − V₂ = (X,Y) = (1/2 − rbu/2 − 3bv/2, −r/2 + 3bu/2 − rbv/2).

When Y = 0, X < 0 since Y + rX = −2rbv. Hence horizontal sides
2 and 6 are disjoint. Collinearity of 1 and 5 requires

    0 = Y − rX = 3bu + rbv − r,     b(ru + v) = 1.

Then V₆ − V₂ = −2bv e(60), with 0 < 2bv = 2v/(ru + v) < 1
since 0 < d < 30. Canceling the overlapping parts would leave
two separated quadrilaterals V₀ V₁ V₆ V₇ and V₂ V₃ V₄ V₅.
Indeed V₆ lies strictly between V₁ and V₂ and V₂ strictly between
V₆ and V₅. In the first quadrilateral V₆ has largest x coordinate.
In the second V₂ has smallest x coordinate, since the horizontal
increment to V₄ is 1 − bv > 0. Hence x(V₂) > x(V₆).
This contradicts a simple connected boundary.

Thus R itself follows that simple boundary, having eight genuine turns.
At both V₂ and V₆ the interior angle is 240, so the common segment of
the two Q must be the chord V₂V₆. This leaves the pentagon
V₂ V₃ V₄ V₅ V₆ as Q. Its first angle β lies strictly between 120 and
180 by Y + rX < 0 and strict convexity. Its other angles are
α₋, 120, α₊ and 240 − β. Every angle is strictly above 60.
The strict condition Y > 0 implies

    b(ru − v) > 1,     2 − 12t + 6t² > 0,     t < 1/5.

Also b > 2/3, since otherwise b(ru − v) = b(b + 2v) would be at most
(2/3)(2/3 + 2√3/5) < 1.

## A length-2 side that cannot be covered

We still have H(−d) < P + 3Q by t < 1/5. Thus any dissection must use
only Q. Its minimum angle exceeds 60, so each 120 corner at h₂ and h₃
is unsplit. The unique 120 corner of Q has two arms of length b.
This uses length b from each end of h₂h₃, leaving length 2 − 2b
strictly between 0 and b. Every intervening piece along this straight
side must contribute a whole native side. The only possible Q side
shorter than b is V₆V₂. But its β corner exceeds 120 and cannot
participate in a straight split with the remaining angles above 60.
This contradiction finishes the proof for I and hence the theorem.

Exploratory numeric drawings and symbolic arithmetic are discarded.
The remaining construction question includes a different positive-hand
inventory, different species at A and B, or a split within either arc.

## Extension to any number of sides on the repeated piece

For **0 < d < 30** the theorem holds even if P has any number
n ≥ 5 of genuine sides. Retain the inventory 2P + 2Q and the assignment
of A and B to P. The argument below addresses n ≥ 6.

The two triples must overlap, since together they use 420 − 2d > 360
degrees of turn. Write the angles of the A triple at positions 0,1,2
and orient the side at 0 in direction −60 as before. If the overlap
is just one position, that position is 2, the B triple occupies 2,3,4
and the remaining positions share only 2d of turn. There are two ways
to position B.

* In forward order P's side 2 has length b ≥ 1 and its side 1 has
  length 2 ≥ b. At h₄ the end of A has angle α₊ or a flat sector.
  If b < 2 the B piece is flat there, exceeding the available 270 − d
  in combination. If b = 2 the A piece is flat and B contributes
  120, also too much.
* In reversed order side 2 has length 1, so A contributes α₊ at h₄.
  B contributes either a flat sector or the angle at position 5,
  at least 180 − 2d. Equality is necessary and uses all remaining
  turn. Thus n = 6 with lengths 1,2,1,b,b,w in order, w ≥ b because
  of A's initial arm. The final three directions are 150 − d,
  210 − d, 210 + d. The first three vectors sum east, so vertical
  closure requires w/b = √3 sin d / sin(30 + d) < 1, impossible.

Hence they overlap in two positions, at 0 and 1, placing B at n−1,0,1.
The four positions consume 270 − d of turn. As before a reversed B
requires b = 1. In that case the B piece is flat at h₄ since its
arm there uses side 1 of length 2. Hence A needs a turn of at least
90 + d at h₄, leaving no turn for a second additional position.
This rules out reversed B.

For forward B the two sectors at h₄ belong to the A piece just after
position 2 and the B piece just before position n−1. Each is either
a flat sector or a corner at position 3 or n−2 respectively. Their
turns must sum to at least 90 + d. Since this exhausts the remaining
turn, all additional positions must occur here. There are at least
two of them, so n = 6, both sectors are genuine, and both arms end
exactly at h₄. In the frame of A, position 3 is h₄ and position 4
is h₀ + b e(−30 + d). Their difference vector, from 3 to 4, is

    (√3 bu − 3, √3 bv).

Its direction is strictly between 60 and 150 + d by convexity.
Taking determinants with both bounding rays gives

    √3u − 3v < b < 3/(√3u − v).

The B placement is a half turn of the A placement, since their
corresponding length-1 inner sides have directions −60 and 120.
Positions 3 of A and 4 of B coincide at h₄, so positions 4 of A
and 3 of B coincide too, sharing the whole intervening side. The
remaining walk is exactly R above. Its derivation of the forced
pentagon Q uses only b > 0 and d < 30, before the specialized
substitution for b. Thus Y > 0 still gives b(√3u − v) > 1, every
Q angle exceeds 60 and β > 120. Also b > 2/3. If v < 1/4 then
√3u − 3v > 3/4. Otherwise √3u − v ≤ √3 − 1/4 < 3/2.

Denote areas by the same letters as their polygons. From R and the
parent formulas,

    Q = r b²/4 + 3bu/2 − r/4
    P − Q = (3r/2)(1 − b(u/r − v))
    H(−d) − P − 3Q = (3r/2)(1 − b(u/r + 3v)).

The second expression is positive by the upper bound on b. The third
is negative. Indeed if t = tan(d)/√3 < 1/5 then

    b(u/r + 3v) > (ru − 3v)(u/r + 3v)
                 = (1 − 3t)(1 + 9t)/(1 + 3t²) > 1.

Otherwise u/r + 3v > ru − v and the inequality follows from Y > 0.
Since H(−d) needs at least four pieces, it could use only Q.

If b < 1 the length-2 obstruction above applies unchanged. If b > 1,
the unique 120 corner of Q required at h₂ has an arm too long for
the unit side h₂h₁ ending at a convex corner. Finally if b = 1 then
ru − 3v < 1 implies d exceeds the unique angle d₀ in (0,30) with
r cos d₀ − 3 sin d₀ = 1. We have

    H(−d) − 4Q = 3r(1 − u/r − v) > 0
    H(−d) − 5Q = 3r − (9/2)u − 3rv < 0.

For the first inequality u/r + v increases to 1 at d = 30. For the
second the expression decreases on (0,30) and is already negative
at d₀ by row I of the table. No integer inventory is possible.
