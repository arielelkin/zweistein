# Hostile review of the dimer inflation sweep

18 December 2026. **Valid on the stated negative search domain.** This reviews
[the claim and domain](../searches/dimer-inflation.md) and
[the producer](../searches/dimer_inflation.py). The reviewed conclusion concerns
recurrent nonconvex A–B common-endpoint dimers, in the retained pentagon and
pentagon/hexagon lattice catalogue, with whole-tile enlarged outlines at one
of the three tested scales. It does not concern general two-tile hierarchies.

## Contact orientation and stars

Write `i*` for the other slot of a corner and `f(i)` for the slot at the other
end of the designated edge. The catalogue's `far` is an involution. An arc
`i→j` reads a first corner ending on arm `i` and a second beginning on arm
`j*`. Mirroring the actual configuration gives `j*→i*`. If the shared arms
have equal length, at the other endpoint the second tile comes first in the
positive angular order. The required arc there is `f(j*)→f(i)*`.

If the first arm is shorter, its sector starts on the backward ray at the
far endpoint, so the half-chain starts at `f(i)*`. If the second arm is
shorter, its sector ends on that ray and reversing the reading makes the
required start `f(j*)*`. These starts agree with the code. A third tile may
start along the longer edge past this endpoint, but the full sector on the
opposite side belongs to the tile with the longer arm. The remainder is a
half-chain. A full star and a half-chain are the only possibilities for the
angular sectors at a point which is a native corner of some tile. The
looser initial near-angle test also admits half-chains because, whenever a
half-chain occurs, 6 itself is a sum of the native angles in that chain.

The `paths` weight excludes its initial slot and includes its final slot.
The recurrence tests a full star with `paths[i][12]` containing `i`. The
counterclockwise and reversed half-chain extensions have weights whose sum
is the unexplained part of 6. The test only asks that both extensions exist,
which deliberately keeps some infeasible contacts. Closing the constraints
cannot remove an actual star since each condition has an actual witness in
the same plane tiling or its reflection. The exterior of an artificial
straight parent boundary need not be represented in the bounded DFS. Where
a candidate follows a placed corner on the same ray, the arc is between two
actual native corners, so the surviving graph still applies.

At the last corner of a boundary half-chain `j`, continuation past the side
ends at `f(j)` and the corresponding next start is `f(j)*`. The boundary
walk begins at a native endpoint inside the long straight segment. Both
boundary intervals at such a joint belong to whole tiles, so a walk at
least to the next parent endpoint is realized. Bounded step lengths imply
that sufficiently long parent segments yield arbitrarily long walks. The
live-state bound and finite half-plane search can be imposed on an actual
large parent so no contact needs to persist in a limit. The rejection of
`no-star` before the boundary check uses existence of a plane tiling using
both shapes, necessary for the recorded unit dimer.

## Gap completeness and containment

In a proper gap a next child along the start ray cannot use a point in the
relative interior of a side, since that would consume at least 180 degrees.
A corner placement is then specified by its species, native corner, hand
and starting ray. The `images` entry of slot `i` starts with arm `i*` as
required and places subsequent corner images in the correct traversal
order. The overlap screen uses all unoriented normals of both convex
polygons. Equality of projection endpoints permits boundary-only contact.
At a tracked point every side mask test includes the projection intervals
on all axes, hence first tests containment in the convex tile. A new point
on an existing tile interior is geometrically impossible after the overlap
screen.

Along the start ray of an unbounded wedge, a finite placed boundary run
ends at a tracked tile endpoint. The exterior and last tile consume
strictly more than 180 degrees, while the forward boundary remains free,
so a proper gap exists there. In a bounded parent, any positive-area
uncovered component has a strictly convex corner on its outer boundary.
This point is a parent or child vertex. Nonparallel side interiors of two
nonoverlapping tiles cannot cross, nor can a child side interior cross the
interior of an exposed parent boundary segment transversely while the child
is contained. Thus the outer boundary cannot generate untracked proper
corners by crossing. The exact filled-sector test plus this proper-gap
argument excludes a premature cover. With positive-area children, the
finite tree either exhausts its branches, finds a cover, or records a bound
hit as inconclusive. The retained bounded-domain table has no final bound
hit.

For a child meeting both open halves, its intersections with the closed
halves are convex. Their extreme points are retained child vertices and
seam crossings. Both such sections therefore fit exactly when those points
fit. The intersection of the seam ranges is `[0,min(a,b)]`. The code's
`max` for the cut endpoint uses projection index 3, which is **negative**
twice the Cartesian x-coordinate. For an edge of heading `d` crossing the
seam, projection `d mod 6` on the seam is a strictly decreasing linear
function of x; it decreases for either orientation of that edge. Checking
that this constant projection is between the projections of the cut and
origin places the crossing in the common seam. For children wholly in one
closed half it suffices to test that half. This includes children with a
side on the seam extending past the shorter parent half.

## Arithmetic and limits

The projection comparison bounds cover even a 64-deep placed path, at most
six edges per translation, two compared points, and the scaled parent
coordinates. No product of unbounded projection values is used as a length.
The sign product in the seam test is only a comparison of the two integer
signs. The scale √3 is computed by summing the rotations by ±30 degrees.

The initial screening of candidate prototiles is an explicit catalogue
restriction. The negative result does not rely on that filter classifying
all monohedral tiles. The boundary graph and finite expanding-gap argument
make no assertion about polygons which lack arbitrarily large exact copies
with straight edges, and do not test parent seams without a common native
endpoint. The period balance check only addresses a one-orientation pure
translation tiling by the dimer. This review audits the search reasoning
and code, without an independent reimplementation of the full enumeration.
The existing Sage clipping checker replayed all nine saved partial packings
and the four chair control stages successfully.
