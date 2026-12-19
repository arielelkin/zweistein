# Periodic transfer needs only finite block equalities

18 December 2026. Analytic draft awaiting independent review. No novelty
claim or new example. Uses [bank deformation](bank-length-deformation.md),
its [angular extension](finite-angular-signatures.md) and the
[strip theorem](unrestricted-one-to-two-periods.md).

Use finite families of indexed genuine convex polygons and the problem's
unrestricted isometries, contacts and omissions. Split a straight
boundary run at all simultaneous native endpoints on its two banks.
Call each piece a block. For a fixed indexed plane tiling assume the
replacement polygons preserve the full and half native angle sums at
all vertices and the equality of the two totals on every finite block.

**Claim.** If the source tiling contains two distinct parallel line
blocks, the target admits a doubly periodic tiling. Consequently a
doubly periodic source with periodic labels transfers periodic existence
under these hypotheses alone, even if a lap equality on a line block
fails. Labels and plane periods need not be recovered in the target.

Take the whole-tile strip between the lines. A line block has no
simultaneous endpoint. Thus every vertex on one of the boundary lines
is a T with one half-fan, and this fan has angle sum π also in the
target. Any block transverse to a boundary line can meet it only at
an end of the transverse block. Indeed its incident edge must be a ray
between native corners inside that half-fan. Reflect the strip successively
in its boundaries to tile the entire source plane. All seam sides now
match whole reflected sides. At a vertex on a seam two reflected
half-fans form a full star. The interior blocks, including the ones
ending at a seam, are unchanged within each copy. In particular two
blocks that become collinear across a seam still split there at a
simultaneous endpoint. All the new finite block and angle equations
therefore hold for the replacement.

Apply the cited angular extension for general tileability to this
mirrored tiling. In the complete rebuilt surface the seams remain
disjoint geodesic lines locally, since their successive whole sides
remain glued, and each incident fan has angle π. More explicitly each
seam is a concatenation extending infinitely both ways by the positive
minimum side length. It stays separate from every other seam because
the reconstruction keeps distinct full stars distinct and keeps
each seam block separate. In the plane universal cover lift one such
path from each of the two seams. Both lifts are complete straight
lines, disjoint by projection, hence parallel. They bound a whole-tile
strip in the target. The strip theorem gives the conclusion.

In a doubly periodic source every unbounded block is an entire line
without simultaneous endpoints, by the separation and repetition
argument in bank deformation. If present it has a distinct parallel
lattice translate, and the preceding proof applies. Here one can
also mirror just the strip between adjacent parallel line blocks.
Such neighbors exist by local finiteness. There are no interior
unbounded blocks since a crossing of complete lines would force
a simultaneous endpoint. The mirrored strip retains the along-line
period and has a transverse period twice its width. Thus the usual
compact quotient proof applies directly with no lap tests. If the
source already has only finite blocks that proof applies immediately.

The argument leaves unchanged the need for finite block equalities,
which can have arbitrarily large coefficients a priori. One isolated
line block gives no strip by this argument. The result does not give
permission to ignore length conditions on an arbitrary one-period
witness when passing to another two-period witness.
