# Exact affine domain for clean golden filler coronas

18 December 2026. Finite reduction, with no exhaustive search result.
The [reviewed carrier list](../reviews/golden-filler-short-carriers.md)
reduces the number of banks to check and bounds each native side by
one interior division. This supplies a direct way to search local
patches uniformly over all positive real side lengths.

## Coordinates and branch constraints

Fix j in {1,2,3}, the cyclic distance from Q's 2 to its 3 up to
reversal. Use side variables p0 through p4 and q0 through q6.
Fix p0=1 and impose positivity and the two closure equations for each
polygon. In the planar basis (1,w) where w=exp(iπ/5), all directed
edge vectors have coordinate entries in Q(√5) times their native
length. Compute powers of w by the recurrence
v(k+2)=φv(k+1)−v(k), where φ=(1+√5)/2.
P uses successive even powers, and Q successive powers from 0
through 7 omitting j. Strict positivity, closure, and the prescribed
positive turns of total 360° give convex tiles.

Align the first tile with these axes. Every neighbor reached by a
carrier or incident star has an orthogonal part among the rotations by
multiples of π/5 and their compositions with reflection. Enumerate
directed identities of each native slot in a proposed carrier, keeping
its 2 at every internal Q junction. Its endpoint placement is affine
in the side variables, since each length offset is the difference of
prefixes. Both bank totals must agree and their internal junctions
must have the specified strict order. Enforce the angle-4 endpoint
restriction on P-hosted partial carriers before generating poses.
Each assignment then gives a finite list of affine vertices. All
anchoring calculations use only Q(√5).

## Generating one exact corona

For each native side of a root tile, generate whole seams and the three
partial rows of the reviewed list. Fix its side slot, bank position and
direction, then choose the slots and hands of the opposite-bank tiles.
Retain opposite tiles that meet the root in positive length and keep
the chosen interval divisions as constraints. Corresponding poses
are fixed by the edge endpoints on the common line. The one-side
choice already covers the entire native side, so a first search does
not need to choose independent neighbors over a continuum of offsets.
Reject choices in which two carriers disagree on a shared tile pose
or selected contact. On every such branch require simultaneous
solutions to the retained length and prefix constraints.

At each root corner, inspect the incident sectors of the already
placed tiles. Fill remaining sectors with compatible clean stars,
using 334, 244, alternating 2233 or F23 with its allowed species.
Each added tile's rotation is pinned by the bounding ray of its
sector, and its translation by the star point and chosen native
vertex. An F23 host at a root corner must already occur in the
side list, since it shares a positive-length interval with the root.
The same is true of the two opposite-bank tiles at an interior
division on the root. Filling the corners and side choices makes
the root cost test exact.

For each pair of placed tiles, allow equality of their complete
geometric poses or require disjoint interiors. For the latter, use
the separating axis test on the normals of the two edge sets.
For each candidate axis, a weak separation inequality is required
for every pair of projected vertices in the chosen order.
The projections are affine forms over Q(√5), since the normal
direction is fixed. A pose identification due to a symmetry at
special side lengths can be checked by a cyclic or reversed
bijection of vertices with affine coordinate equalities.
A separate star consistency check uses coordinate equalities and
ordered sector intervals. Every predicate in the finite branch
therefore reduces to a Boolean combination of affine equalities
and inequalities. Feasibility over the reals can be decided by
splitting the finite disjunctions and doing exact linear feasibility
with coefficients in the positive embedding of Q(√5).

## Search order and limits

Start with closures and the selected carrier equalities, maintaining
an incremental affine row basis. Prune inconsistent branches before
checking geometry and use strict inequalities only after cheap
positivity and slot checks. Choose an uncovered side with the fewest
surviving branches, prioritize already placed tiles and avoid enumerating
a global hyperplane arrangement independently of the placements.
Disjoint polygon tests can be cached on the pair of relative poses
and the active metric region. Distinct signs at a boundary of a
metric region require distinct branches.

The same construction can extend a finite side-adjacency patch by
enumerating coronas of its boundary tiles, rejecting overlaps and
interior star violations. The domain for each fixed depth is finite
over the entire family since choices branch finitely and placements
are affine expressions. A surviving branch is a necessary local
condition for an actual tiling. The reduction does not bound the
depth needed to exclude all transient coronas. A global witness
would still need exact extension, for example a repeating strip
with compatible boundary placements or a closed torus verified
by interior disjointness and area.
