# Unequal starts in tilings without a whole-edge witness

19 December 2026. [Independent review](../reviews/mismatch-density.md) passed.

Use a fixed finite set of genuine convex polygon species and permit
both hands. A mismatch is a point with a ray along which two tiles
start native sides of different lengths at the same point on opposite
sides of the ray. Both sides start at corners. The point can itself
be a T on some other line.

**Claim.** If the set tiles but has no whole-edge plane tiling, there
is a finite D such that every radius D disk in every tiling contains
a mismatch. Consequently even the count of distinct mismatch points
has positive lower density, uniformly over all witnesses for this
fixed metric.

## Proof

Suppose there are arbitrarily large open disks free of mismatches,
possibly in different tilings. Translate their centers to the origin.
A T is a tile corner on the relative interior of another tile side.

Within such a disk, the straight line through a T in the direction
of the unsplit side continues across the entire disk as a union of
tile boundaries, without any simultaneous breakpoint on the two
banks. Indeed at each successive end of a side on one bank the
other bank continues straight, so there is a next side in the same
direction. A first simultaneous breakpoint would see unequal starts
looking back toward the T, since equal lengths would give an earlier
simultaneous breakpoint or pass through the original T on both
banks. Local finiteness follows by packing. Two different such
chords cannot cross inside the disk. Along each chord every point
is either inside a shared segment or in the relative interior of a
side on one bank, preventing transverse passage.

Pass to a local placement limit by compactness of the tile frames
and uniform local finiteness. It is a plane tiling, since covering of
any fixed compact set passes to the limit by the finite bound on
nearby tiles, and interior overlap would already occur before the
limit. Each T of the limit lies on a complete boundary line obtained
as a limit of the preceding chords. To see this, follow the tile with
the unsplit side through the convergence. Its side cannot have a
whole mate along a subsequence, since this would persist in the
limit by compactness of the mate. A side without a whole mate either
contains a T in its relative interior or has an endpoint inside an
opposite side. Indeed its opposite segments cover the side, and if
there is just one such segment whose side strictly contains it, at
least one endpoint is interior. Thus for all sufficiently large disks
the side lies on one of the chords, possibly determined by a T away
from the chosen point. The limit line cannot intersect the interior
of a tile. The same reasoning applies simultaneously to any two
limit T's. The lines obtained are parallel or identical, since
nonparallel lines would already give a crossing inside large disks.

If there are no T's then all contacts are whole. With just one
such line, reflect the tiled closed half-plane on one side onto
the other. This gives whole mates also along the reflecting line.
With at least two lines take a pair of consecutive ones. This is
possible since only finitely many distinct parallel boundary lines
can meet any bounded disk by local finiteness and the finite
number of sides per tile. The intervening strip has no interior
T and is tiled up to its two boundary lines by whole tiles. Reflect
it successively about the boundary lines of the strips to cover the
plane. This again produces a whole-edge tiling, which proves the
claim. Packing disjoint radius D disks gives the density assertion.

No bound uniform over different shapes or translation period of the
whole-edge tiling is asserted.
