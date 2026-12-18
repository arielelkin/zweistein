# Two crossing golden stripes on a grid of convex hexagons

**18 December 2026. Construction and restricted obstruction.** The
construction below gives a translation-free plane tiling by finitely
many convex hexagons. Its two classes by total span cannot be two
congruence classes. The obstruction holds for every choice of bounded
flows allowed below. [Independent analytic review](../reviews/golden-stripe-independent.md) passed. This leaves the general
convex-pair problem open.

The earlier [staggered Voronoi example](staggered-fibonacci-voronoi-sol-2026-10-19.md)
has a vertical period. Here two transverse binary signals interact by
a bounded transport equation at every crossing. A change in the relative
density of the signals cannot be sustained, and their common density
is necessarily irrational. We turn the transport values into actual
displacements of seams. This removes every translation of the displayed
tiling but does not prove that the shapes force the transport rules.

## Arithmetic at a crossing

Use integer sites (i,j). A binary mark a_i travels up each column,
b_j along each row. Let Δ₁ and Δ₂ be forward differences in i and j.
On the seam entering a site from the left put F in {0,1,2}, and from
below G in {0,1}. Give the diagonal entering from the southwest a
carry c in {−1,0}. Require only

    c(i+1,j+1) − c(i,j) = b_j − a_i,
    Δ₁F + Δ₂G = a_i b_j + a_i − 1.

For every square of side n in index space, write x,y for the respective
fractions of marked columns and rows. The main diagonal telescopes to
give |x−y| ≤ 1/n. Across the entire square the product term sums to
n²xy exactly. The four boundaries give |xy+x−1| ≤ 3/n. Hence
|x²+x−1| ≤ 4/n, so both fractions converge uniformly to the unique
nonnegative root α = (√5−1)/2. Any nonzero index period (p,q) would
make a periodic when p ≠ 0, or b periodic when q ≠ 0, contradicting
these irrational densities. This covers oblique periods and does not
assume any specific choice of the flows.

Here is an exact simultaneous solution. Set p_i = floor(iα), x_i = iα−p_i,
y_j = jα−p_j, and let a_i = p_(i+1)−p_i, b_j = p_(j+1)−p_j.
Use c(i,j) = floor(x_i−y_j) and h(i,j) = fractional part of −α i y_j.
Define

    F = 2 − x_i (1+b_j) + Δ₂h,
    G = 1 − α y_j − Δ₁h.

The diagonal identity follows because x_i−y_j changes by b_j−a_i.
Modulo one, Δ₂h is x_i(1+b_j), by α² = 1−α, and Δ₁h is −α y_j.
Thus F and G are integers. The bounds 0 ≤ x_i,y_j,h < 1 give the
required ranges. The two mixed differences cancel in the divergence,
leaving −(α−a_i)(1+b_j)−α(α−b_j) as required. For exact integer
drawing, put k(i,j) = floor(α i (j+p_j)). The same solution is

    F = 2 + p_i (1+b_j) − Δ₂k,
    G = 1 − j + Δ₁k.

## Realizing the flow as a plane tiling

Let P_0 = 0 and P_(i+1)−P_i = a_i. Define the vertical and horizontal
support lines for the left and bottom of cell (i,j) by

    X(i,j) = A i − P_i − C j + F(i,j),
    Y(i,j) = B j − D i + G(i,j).

The displayed example has A=B=10, C=D=3. More generally take
C>2, D>1, A>C+5, B>D+2. The cell box spans from X(i,j) to X(i+1,j)
and Y(i,j) to Y(i,j+1), with width W and height H. Cut off the
southwest corner with horizontal and vertical legs

    u(i,j) = X(i,j−1) − X(i,j),
    v(i,j) = Y(i−1,j) − Y(i,j).

Cut off its northeast corner with legs u(i+1,j+1), v(i+1,j+1).
The other two corners remain right angles. All cuts are strict since
0 < u ≤ C+2 < A−3 ≤ W and 0 < v ≤ D+1 < B−1 ≤ H. The southwest
cut lies strictly below the descending diagonal of the box and the
northeast cut strictly above it. Hence every face is a strictly convex
hexagon with exactly two right angles and four obtuse ones.

Adjacent cells share whole edges. For example the bottom edge goes
from X(i,j−1) to X(i+1,j) at height Y(i,j), exactly the upper edge
of (i,j−1). The left edge goes from Y(i−1,j) to Y(i,j+1) at X(i,j).
The southwest cut joins the southeast corner of (i−1,j) to the
northwest corner of (i,j−1), and is also the northeast cut of
(i−1,j−1). These identifications form the hexagonal honeycomb. At
each vertex the slopes of the shared cut match, and the two obtuse
sectors together with the right angle fill a disk.

For completeness, map the abstract honeycomb plane face by face to
these polygons, linearly along the common edges and by triangulation
inside. The preceding local checks give a local homeomorphism. It is
proper. Indeed P_i = α i + o(|i|) by the density bound, all offsets and
cell diameters are bounded, and the linear map with rows (A−α,−C)
and (−D,B) has positive determinant. Thus only finitely many faces
can meet a compact set. A proper local homeomorphism here is onto
(its image is open and closed) and a covering (the fibers are finite
and neighborhoods can be shrunk to exclude any other sheets by
properness). The target plane is simply connected, so the map is
one-to-one. This proves plane coverage with disjoint interiors.

**What the geometry records.** Horizontal and vertical edges distinguish
the four grid neighbors, and the two slanted edges join diagonal
neighbors. Their leg lengths record the transverse differences of F
and G up to C,D. The two spans satisfy

    W = A − a_i + Δ₁F,     H = B + Δ₂G,
    W + H = A + B − 1 + a_i b_j.

Thus the larger total span marks the product of the two bits.
The index directions of the grid are identifiable in a translation
of this tiling because each face has just one left, right, bottom and
top edge. A translation therefore acts on indices by a fixed shift
(p,q). It preserves the product array. Both marks occur, so projecting
the ones onto each axis recovers both binary sequences. Neither can
be periodic, forcing p=q=0. A bounded face has no nonzero stabilizing
translation. This proves absence of any translation in this tiling.

The construction uses no attached marks in the plane. The argument
does not impose a common frame on alternative placements of the same
hexagons. In particular it does not recover the bounded diagonal carry
rule in an arbitrary assembly. Any claim of shape-only forcing would
require such further work.

## Why two total spans cannot be two shapes

Assume at most two congruence classes. The right angles determine the
two perpendicular axes, so the unordered spans are determined by
congruence, even allowing reflection. Both product values occur. Each
must therefore correspond to one shape. Put z = Δ₂G, in {−1,0,1}.
Within a product class, at most two z values are possible. If two
occur they exchange W and H, so they sum to A−B−1 for product zero,
or A−B for product one.

On any row with b=0, averaging the divergence over a long horizontal
interval gives mean z tending to α−1. On a column with a=0 its mean
tends to zero by telescoping. Thus product zero needs either {−1,0}
or {−1,1}. Take an index i with a_i=0 and a_(i+1)=1, present because
the uniform density is strictly between zero and one.

**Case {−1,0}.** Here A=B. Along column i the binary G is nonincreasing,
so it is constant on an upward tail. On that tail the spans are
A−1,B, distinct. The only possible change of pose with those fixed
axes and southwest and northeast cuts is a half-turn. The two vertical
cut legs are

    D + G(i−1,j) − G(i,j),    D + G(i,j+1) − G(i+1,j+1).

Since G(i,j)=G(i,j+1) is a fixed binary value, one leg is always
at least D and the other always at most D, in a fixed order. They
are an unordered fixed pair by congruence, hence each is constant.
Consequently G on column i+1 is constant on an upward tail. Rows
with b=1 there give z=0 in product one. This forces equal spans A=B
throughout product one, hence z=0 there. But on a row with b=1 the
mean z must tend to 2α−1>0, impossible.

**Case {−1,1}.** Now A=B+1. Along column i, G alternates every step.
When z=1 the divergence forces Δ₁F=−2, hence F(i,j)=2 and F(i+1,j)=0.
When z=−1 the two F values agree, say at d_j. At a falling step
(z=−1) the sum of the two horizontal cut legs is 2C+2. At a rising
step it is 2C−2+d_(j−1)−d_(j+1). This latter sum is constant
because at all rises the ordered spans are fixed and distinct.
Boundedness of the d values makes that difference zero.

The spans swap between rises and falls. Thus the sum of the two
vertical cut legs on a rise is 2C+2, and on a fall 2C−2. Each leg
lies between D−1 and D+1. This forces C=D and both vertical legs to
attain the upper endpoint on every rise and the lower on every fall.
In particular G(i+1,j+1)=1−G(i,j+1) for every j. Hence z on column i+1
alternates too. Rows with b=1 have density α>1/2, so they occur in
both parities. Both z=−1 and z=1 occur in product one. Their sum
would have to be A−B=1, a contradiction.

This obstruction uses only the transport bounds, specified box
geometry and stripe densities. Even changing the particular formula
for h cannot make this construction a pair. A different mechanism
would have to change at least one of these premises, for example by
letting a convex atom cross a box seam.

A [separate four-symbol test](../lemmas/golden-hexagon-transfer.md)
allows arbitrary hexagons on this honeycomb, under the different
hypothesis that each local signal determines one cyclic pose. A pair
then admits a periodic omission even without the rectangle geometry.

## Saved sample and equivalence check

The exact [sample generator](golden_stripe_hexagons.py) visits −10 ≤ i,j < 10
in the explicit solution at A=B=10, C=D=3. It checks every local equation,
all strict turns by supporting lines, the six whole-edge pairings and
the total spans. The 231 cells of span 19 and 169 cells of span 20
include **67 congruence classes** in total. The signature minimizes the
complete cyclic matrix of squared pairwise distances over both senses
and all starting corners. These matrices determine the polygon up to
isometry because three noncollinear points determine the position of
every other vertex from distances. This count is for the finite sample.
The entire construction has finite inventory since W,H,u,v and the two
other legs are bounded integers. No full-inventory count is asserted.

The registered ID is `golden-stripe-hexagons`. Every previous verified
atlas record has a nonzero translation, precluding equivalence. The new
[renderer](../../atlas/golden.js) uses the floor formula and draws every
cell in the visible index range. Its camera is clipped to keep indices
within safe integer arithmetic. The sample and drawing use two colors for
the two possible total spans only. No randomness, solver or search cap
enters these checks. The analytic proof does not depend on sampling.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden_stripe_hexagons.py
mise exec -- conda run --no-capture-output -n arisearch node atlas/golden-test.cjs
```

Append `--write` to the Python command to regenerate the experimental
[atlas record](../../atlas/experiments/catalog/golden-stripe-hexagons.json).
The checks use Python 3.12 and Node 26 in the repository environment.

## Prior work and boundary

Web searches on 18 December 2026 included “Sturmian lattices two spacings
forced tiling local rules irrational convex quadrilateral polygons”,
“weak local rules n planar tilings cut project irrational slopes quadratic
Bédaride Fernique periodic approximant codimension one”, and “Fibonacci
aperiodic Wang tiles irrational frequencies golden ratio divergence local
rule cellular automata Jeandel Sturmian metallic means Labbé”.

Kari, Labbé and Mostert's
[An aperiodic set of Wang tiles for every quadratic irrational](https://arxiv.org/abs/2606.24693)
already derives quadratic stripe densities by cancellation and supplies
a general marked construction, notably equation (1.1) and Theorem B.
The two equations here use a diagonal carry and a scalar flow to impose
one instance of that density principle. See also
[Labbé's metallic-mean Wang tiles](https://arxiv.org/abs/2403.03197)
and the [earlier Sturmian lattice resection](sturmian-four-cell-chord-gate-2026-11-21.md).
The present test realizes the flow as physical support displacements,
without cutting up those earlier source cells. No priority claim is made.
