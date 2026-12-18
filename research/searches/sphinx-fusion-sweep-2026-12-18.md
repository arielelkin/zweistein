# Convex fusions of Sphinx substitution patches

**Status:** Completed finite computation. Every screened pair has a
monohedral periodic escape. The sweep also gives a separately verified
[nonperiodic plane example](../lemmas/sphinx-triangle-trapezoid-plane.md)
and two periodic singleton tilings using its shapes.

The question is whether a fixed level of a substitution with nonperiodic
order can be covered in two shape classes by convex fusions of whole
source pieces, and which of those two-shape covers survive the
monohedral-escape test. The source is the four-child Sphinx substitution
in the basis `(1,0), (1/2,sqrt(3)/2)`. Its explicit coordinates,
construction and aperiodicity of the selected plane realization are in
the linked proof. Bare Sphinxes admit periodic tilings. The sweep
examines the specific substitution patches.

## Finite domain

A source patch is one full order-`n` supertile. The whole-Sphinx sweep
uses orders 3 through 6 and fusions of at most 64 Sphinxes. Three separate
split sweeps use orders 3 through 5 and fusions of at most 16 resulting
pieces. In the native coordinates of each Sphinx, the split segments run
from its reflex vertex `(1,1)` to one of the following boundary points.

| Split | Endpoint | Native pieces |
|---|---|---|
| x | (1,0) | Two congruent trapezoids of area 3 |
| y | (0,1) | Trapezoid of area 5 and equilateral triangle of area 1 |
| s | (2,0) | Equilateral triangle of area 4 and rhombus of area 2 |

Areas count unit triangular lattice cells. Each cut travels with the full
orientation of the source Sphinx, including reflections. The exact
piece polygons are retained in the certificate. Every selected fusion
uses complete source pieces from inside the finite supertile.

Two cores are obtained by removing the first two or four layers of unit
triangles incident to the outside, using edge adjacency between unit
triangles to define the layers. A source piece is in the core if at
least one of its triangles remains. Its whole footprint must be covered.
Carriers can touch the edge of the supertile and can cover any part of
the omitted layers, provided their other source pieces remain disjoint.
There are no repeating or matching conditions at the supertile boundary.

## Enumeration and screens

Each possible boundary edge of a convex carrier is supported by a line
of constant `x`, `y`, or `x+y`, since the constituent piece edges
have these directions. The intersection of the six corresponding
closed half-planes is the unique tight directional hull of the input
pieces. Its bounds are integers. Each atomic triangle lies entirely
inside it or has disjoint interior from it. Its contents can therefore
be found exactly by integer coordinate iteration.

The order-2 dissection is first rebuilt by exact cover of its 24 unit
triangles. The script considers all twelve orientations at every lattice
anchor in the containing coordinate range and obtains a unique cover.

Starting with one piece, collect all owners of atomic triangles in its
directional hull. An atom outside the source domain or a piece count
above the cap excludes this set and all convex extensions. If new
owners expand the hull, repeat. A stabilized hull is exactly the
convex union of its collected owners. Starting from each such union,
try adding each neighboring piece, and close again. Reusing an
already-visited six-bound state leaves the future closure and all
rejection reasons unchanged.

To see completeness, fix any convex target in the stated patch and cap.
The least directional hull of any subset of its pieces lies inside the
target, so every owner added during closure is in the target. The
target's pieces are connected under unit-edge adjacency. Join interior
points by a path inside the target that avoids all source vertices and
crosses sides transversely to obtain this connectivity. Therefore any
proper closed subset of the target can be extended by adding a target
neighbor and closing again. Induction reaches the target.

The replay identifies placed carriers by the sorted indices of their
source pieces. It identifies congruence by the lexicographically least
polygon vertex set over the twelve triangular-lattice dihedral
orientations, removing translation each time. This covers all congruences
since the direction of any positive-length edge must map to another of
the three lattice directions with either sign. Computational decisions
about source atoms, geometric closure, congruence and incidence use
integers.

For every required source piece, list the classes of its available
carriers. A two-class pair must meet each such list. Before solving
covers, discard pairs with a triangular or quadrilateral member, or a
centrally symmetric hexagonal member. Any triangle tiles periodically by
doubling to a parallelogram across the midpoint of a side. For a convex
quadrilateral, half-turn doubling along sides gives the standard
periodic quadrilateral tiling. A convex centrally symmetric hexagon is
a translational parallelohedron. Each of these tilings takes advantage
of the problem's permission to omit one of the shapes.

The unrestricted finite-cover control for each order-3 source uses one
Boolean per carrier placement allowed by the given pair. It enforces
one placement per core piece, at most one per exterior piece and at
least one placement of each class. One class may occur solely in the
exterior. The solver uses one worker, seed zero, and a deterministic
time cap of 2.0 per call. The unscreened solver checks are diagnostics.
All rejections by the cheap singleton screen have direct geometric
justifications. The script's further torus stage tests period vectors
`(w,0),(0,h)`, with `w,h` in {4,6,8,10,12} and `h <= w`, and exactly
one cover for each atomic triangle modulo those lattice translations.
There were no inputs to that stage after the cheap screen. No small
torus search is needed to justify any rejection in this run.

## Completed results

| Source | Orders | Convex placements by order | Classes by order | Pair/core records before period screen |
|---|---|---|---|---|
| Whole | 3, 4, 5, 6 | 21, 84, 336, 1,344 | 3, 3, 3, 3 | 0, 0, 0, 0 |
| x cut | 3, 4, 5 | 333, 1,414, 5,803 | 18, 24, 24 | 74, 96, 96 |
| y cut | 3, 4, 5 | 303, 1,260, 5,138 | 18, 19, 21 | 2, 2, 2 |
| s cut | 3, 4, 5 | 560, 2,441, 10,245 | 27, 37, 41 | 18, 18, 18 |

The 29,282 placements refer to separate finite domains and may repeat
across orders. Each whole-Sphinx placement is a quadrilateral, of 2, 8
or 32 source Sphinxes. Across increasing whole-patch orders, the
deeper core has 5, 26, 117 and 490 pieces in zero convex carriers. Thus
whole-Sphinx convex covers already fail on the stated cores for any
number of classes within this cap.

The split sweeps have 326 pair/core records after the necessary
individual-piece test. All contain a class with a geometric singleton
escape. The order-3 unscreened oracle classified 18 feasible and 18
infeasible pairs on the x two-layer core, and 24 feasible and 14
infeasible pairs on its four-layer core. The y cores each have one
feasible pair. The s cores each have five feasible and four infeasible
pairs. The retained order-3 witnesses list the actual placement clusters.
The constraints checked here allow split-point changes neither across
source contexts nor across substitution levels. No conclusion is made
about larger clusters or other cuts.

## Evidence and replay

From the repository root, run

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_fusion_sweep.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_sphinx_plane_examples.py --check
```

The [finite sweep certificate](../certificates/sphinx-fusion-sweep-2026-12-18.json)
has each completed domain, source size, outcome counts, all order-3
source and carrier polygons, a carrier count for every source piece,
and all order-3 SAT assignments and uncovered core positions. The
separate [plane certificate](../certificates/sphinx-plane-examples-2026-12-18.json)
has the nest, both recognizable structures, both singleton periods
and an exact order-4 drawing. For geometry intended to go in the
atlas, see the IDs and scope in the proof. The sweep was run with
Python 3.12.16 and OR-Tools 9.15.6755. Without `--check`, the sweep
atomically checkpoints after every complete patch domain. The full
stated domain finished.

## Prior-work boundary

On 18 December 2026, repository text searches for Sphinx, hexiamond
and whole-tile fusion found existing Sphinx literature mentions and
other source-fusion probes. No matching Sphinx construction or sweep
appeared in the discovery log or the atlas catalog. Triangular lattice
entries located in the catalog used weighted hexagons. Neither of the
two nested plane examples in the proof appeared in that search. This
inventory did not compare every shape in the catalog mechanically.

Web searches included "sphinx tiling substitution rule exact coordinates
4 reptile Sphinx tiling triangular grid aperiodic substitution primary
paper", "sphinx hexiamond vertices coordinates 0 0 3 0 pentagon sphinx
tile grid sphinx shape", and "Sphinx substitution unique decomposition
recognisability Goodman Strauss aperiodic lattice sphinx 4-adic Lee Moody
theorem". Closest sources were
[Lee and Moody, §5](https://arxiv.org/abs/math/0002019) on model sets for the
source, [Goodman-Strauss](https://arxiv.org/abs/1608.07168) on colored
enforcement, and [Schaller et al.](https://journals.aps.org/prresearch/abstract/10.1103/PhysRevResearch.6.013227)
on exact enumeration of Sphinx-frame tilings. The bounded fusion
experiment does not claim a new Sphinx substitution or priority for
the simple (y)-cut plane arrangement.
