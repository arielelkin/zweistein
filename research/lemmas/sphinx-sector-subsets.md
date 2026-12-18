# A triangular signal system with one face template always admits a periodic alternative

18 December 2026. **Status** — Computer-assisted proof, checked with a second implementation by the same author. [Independent project review](../reviews/sphinx-signals-independent.md) passed. This is a restricted obstruction to a geometric encoding. The two-convex-polygon problem remains open.

## Motivation and statement

[Goodman-Strauss, pp. 2–5](https://arxiv.org/pdf/1608.07168) uses markings on skeleton edges in the Sphinx substitution. They specify the edge's place and orientation on the skeleton, the position of its supertile in the parent and, where needed, a signal terminating at a prescribed vertex. Recovering a fixed number of parent levels from the underlying shapes does not capture all this data. The [periodic approximation argument](sphinx-periodic-approximants.md) addresses that different mechanism.

Here the proposed medium gives every directed edge of a triangular grid an independent label. A label could record a displacement of a physical seam end. Opposite endpoints meeting can mark termination, and a displacement off the line can encode a hand. A patch at each grid vertex, called a hub, may recognize an arbitrary set of six-label combinations. We ask whether just one assembly template for the triangular gaps between hubs can force hierarchical order through these signals. There is **no locality assumption** on the choice of labels from a source hierarchy.

Use the triangular lattice in basis `1, exp(iπ/3)` with successive unit directions

    d = [(1,0), (0,1), (−1,1), (−1,0), (0,−1), (1,−1)].

Let the label set have any involution C. Write `x(v,w)` for the label at the v end of the edge vw. Its other end has its own label `x(w,v)`. All elementary triangles with counterclockwise corners u,v,w must have a word

    x(u,v), x(u,w), x(v,w), x(v,u), x(w,u), x(w,v)

in the orbit of **one** word t under rotations by two positions and reversal followed by C on every letter. At each v read the six outgoing labels in order of d. This word must belong to a set H closed under all cyclic rotations and reversal followed by C. There are no other constraints. The same t and H apply everywhere.

**Theorem.** If the system admits any assignment in the plane, it admits a doubly periodic one with at most 18 lattice vertices per period cell. The bound 18 is sharp for this symbolic system. When H is a single orbit, four vertices suffice. The result asserts the existence of an alternative and imposes no periodicity on an individual given assignment.

## Geometric application

Here is the specific attempted encoding. To each letter a assign a complex number z(a), with `z(Ca) = conjugate(z(a))`. The two endpoints of a lattice edge specify the points

    p(v,w) = v + (w−v) z(x(v,w))
    p(w,v) = w + (v−w) z(x(w,v)).

A vanishing exposed segment occurs precisely when the two offsets add to 1. In a triangle uvw use the six points in boundary order

    p(u,v), p(v,u), p(v,w), p(w,v), p(w,u), p(u,w).

For a hub use the six points p(v,v+d_i) in cyclic order. Require that these lists give positively oriented convex polygons, allowing coincident consecutive points and flat angles removed to obtain genuine sides. In the initial design the triangle has one collapse, leaving a pentagon with two exposed segments, and the hub is a hexagon. For example, in the real-offset version the three chords cut the corners off the grid triangle. The hub fills the six cut corners around the grid vertex. Nonreal offsets move the seams away from grid lines. A hub with one flat angle allows a straight side to straddle the join between wedges.

If each polygon obtained for a permitted word is a copy of one of two convex atoms, the theorem gives a periodic tiling by those atoms whenever the encoding works. The same holds for any finite patches of the atoms filling those polygons. One can use multiple hub words representing the same shape in different positions. If only a single hub orbit is used and there is one atom per cell, a periodic alternative has at most twelve atoms. These conclusions require no condition on *other* assemblies by the unmarked atoms.

More generally, permit polygonal paths connecting the designated points, including bends and zero-length paths. Use translation-equivariant, uniformly bounded choices as follows.

* The path from p(v,w) to p(w,v) depends on the two endpoint labels and on the directed grid edge up to translation. Read it backwards for the opposite traversal.
* The path from p(v,w) to p(v,u) at the hub v for consecutive directions to w,u depends on those two outgoing labels and directions. The triangle touching this wedge traverses the reverse path.
* For every allowed positioned word, there is a finite patch of copies of the output polygons with the prescribed oriented boundary, counted as directed segments with subdivision and cancellation. The copies are counted positively, with counterclockwise boundaries. This includes patches chosen from several possible realizations of one boundary. Fix one patch per positioned word up to translation.

These conditions suffice even when adjoining patches have different contact subdivisions. They hold for the straight-edged polygons above by inspection.

**Proof of the geometric implication.** Use a periodic assignment given by the theorem. Replace its cells by the chosen patches. Opposite paths cancel exactly. To see directly why no overlap or hole is possible, compare with the original unit triangular lattice where all points p(v,w) sit at v, edge paths are straight, and hub paths are constant. For a finite large parallelogram of grid triangles take the triangles inside and the hubs at strictly interior lattice vertices. Both the old and new sums of their oriented boundary chains cancel in the interior. All remaining paths lie within a fixed width of the parallelogram boundary.

For each remaining directed path, join its old endpoints to their respective new endpoints by straight segments. Together with the new path and the reversed old path this gives a closed walk of bounded diameter. These walks sum to the new boundary minus the old one since connector segments cancel at every endpoint. Here endpoints are indexed by directed grid edges v,w even if their actual coordinates coincide. The abstract lists defining the cells are closed at those indexed endpoints before any coincident points are removed. A point far inside the parallelogram is outside the convex hull of each such small walk, so the two boundary sums have equal winding number there. The old sum has winding number one. Off the tile boundaries the new winding number counts exactly the number of copies covering that point. All chosen patches have bounded extent relative to their cells, so for a sufficiently large parallelogram this counts every possible owner in the infinite assembly. Local finiteness and closedness give coverage everywhere, and any overlap of interiors would give one off the boundaries. The construction respects the lattice periods of the assignment. This proves the implication.

The five geometric gates therefore fail together in this model even if neither atom tiles alone and their complementary edges force recognizable legal clusters. A permitted periodic assembly already rules out shape-only aperiodicity. This does **not** preclude forms of the same triangle polygon using inequivalent label words, contacts depending on other labels outside the specified adjacent pair, or assemblies that couple the fillings of several cells. A successful implementation through this lattice needs additional information of one of these kinds or a change of geometry.

## Finite proof of the theorem

A letter absent from both t and C(t) cannot occur. Normalize the involution orbits in order of first use. Orbit i, starting at i=1, has a fixed member 2i or a pair ±(2i+1) with first use positive. At each position one may reuse any introduced member or introduce the next orbit in either form. This gives 6,841 six-letter words. Take the least normalized image under the triangle symmetries. All operations on labels commute with the involution, so the resulting 1,309 representatives suffice, with H transported by the same relabeling.

For a fixed t create a small directed graph. A permitted triangle pose (a,b,c,d,e,f) gives the arc

    (a,d) → (b,e).

Nodes store outward and return labels of a spoke from the hub center. A closed walk of six steps records the triangles around one center, matching both labels on every spoke. Its six successive first components give a possible hub word. Conversely every center of an assignment produces such a walk. Keep the least representative of each hub orbit. Discarding all other orbits from H changes no plane assignment. In 1,066 cases the walk list is empty. The other 243 have at most 13 hub orbits each. Testing every nonempty subset of each list gives 36,599 problems. They are counted after fixing the triangle representative, with no further quotient by its stabilizer.

[Certificate](../certificates/sphinx-sector-subsets.json) entries contain t and the sorted list of hub representatives. A mask uses bit i for the representative at zero-based index i. A positive mask carries an array of hub words on a quotient with periods (w,0),(s,h). Coordinates reduce by

    (x,y) → ((x−s floor(y/h)) mod w, y mod h).

Array order is x varying fastest. Check every hub against the mask. Read the six required labels for each counterclockwise face directly from its three hub words. Each belongs to the permitted orbit, so periodic continuation gives an actual assignment. Any superset of the mask works as well.

For negative masks the separate checker uses one integer variable per directed edge of every triangle incident to some vertex of a closed graph ball. Every such triangle has the six-letter table above, each center in the ball has its hub table, and no hub restriction is imposed outside. Finite infeasibility excludes a plane assignment and every subset of that mask. The producer's radius field is a starting hint only. The checker uses no pruning assumptions, increasing the test radius when needed.

| Independently recomputed check | Count |
|---|---:|
| Positive masks with an explicit array | 303 |
| Negative masks failing at radius 1 | 309 |
| Negative masks failing at radius 2 | 71 |
| Negative masks failing at radius 3 | 32 |
| Negative masks failing at radius 4 | 4 |
| Negative masks failing at radius 5 | 2 |
| Negative masks failing at radius 7 | 2 |
| Subsets with a periodic witness | 33,361 |
| Subsets without a plane assignment | 3,238 |

The checker visits all 36,599 subsets, requiring exactly one of the two conclusions for each. The largest positive array has 18 sites. Of 516 single-orbit problems, 432 are impossible, and the other 84 have arrays of size 1, 2 or 4 (32, 47 and 5 respectively). This proves the upper bounds.

**Sharpness in the signal model.** Take three fixed letters 2,4,6, t = 242646 and H generated by

    242424, 242426, 246426, 246464, 262646.

This is mask 1411. The certificate gives a 3 by 6 array. For every w,h>0 with wh<18 and every 0≤s<w the checker imposes the directed-label constraints directly on that quotient. All 238 instances are infeasible. These forms exhaust sublattices by taking a least horizontal generator and a vector of least positive second coordinate reduced by it. This lower bound does not concern the size of any polygonal period cell.

## Search and reproducibility

The [producer](../searches/sphinx_sector_subsets.py) stores a six-sector star per vertex, with a specific incident triangle pose for each sector. Across direction i the neighboring star must have the same two faces, cyclically reindexed. Repeated support deletion removes a state when one direction has no compatible neighbor. For each quotient or finite ball, enforce neighbor support on remaining domains and branch on every value of a smallest nonsingleton domain. Exhaustion gives a finite contradiction. A witness for mask K handles every superset, so recurse by deleting each member of K in turn to cover all remaining subsets. The producer tries quotient indices 1 through 18 in order, interleaving ball radii 1 at index 2, 2 at index 4, 3 at index 8 and 4 through 7 at index 12. It asserts completion. A failed quotient search alone never eliminates a system.

The [separate verifier](../searches/verify_sphinx_sectors.py) rebuilds the template list by ordinary set partitions followed by signs, tests all six permutations of the triangle vertices, reconstructs all hub walks, reads the positive arrays directly and checks contradictions with OR-Tools CP-SAT. Negative outcomes rely on exact finite search by two different implementations, without retained SAT proof traces. Python 3.12.16 and OR-Tools 9.15.6755, one solver worker, seed zero, no time or solution limits. Both runs completed. The preliminary radial-only and single-hub scripts were discarded as superseded reconnaissance. No claim depends on them.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sphinx_sector_subsets.py --check
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_sphinx_sectors.py
```

## Boundary of the literature check

On 18 December 2026 the Sphinx matching rules were read directly from the [arXiv paper](https://arxiv.org/abs/1608.07168), including its diagrams. Web searches used `tilings of triangular lattice triangular Wang tiles periodicity aperiodic one triangle vertex conditions directed edges term`, `triangular prototile matching rules at vertices cyclic order one triangle aperiodic edge coloring rotations reflections`, and `triangular tiles "periodic" vertex rules decorated triangles Goodman-Strauss Socolar matching triangle monotile records`. A close comparison is [Walton and Whittaker, sections 5.1–5.2](https://doi.org/10.1017/S1474748021000517), whose dual triangular substitution uses several triangle prototypes, edge arrows and charges. The single-template hypothesis is a substantive restriction. No external classification theorem is used and no priority claim is made.
