# Reflex-chord obstruction to recutting crossing-stripe cells

18 December 2026. **Analytic dimer and tree lower bound, exact finite trimer test. Independent review requested.**

Consider the actual box-cut hexagons of [crossing golden stripes](golden-stripe-hexagons.md), including the [half-phase flow](golden-half-phase-transfer.md) in the same box geometry. All tile angles lie in [π/2,π). At each vertex at most one angle is π/2. For a finite connected group with a tree for its whole-side adjacency graph, ask whether its fixed polygonal support can be filled by as few convex polygons as the source uses, changing seams in the process. Allow real coordinates, arbitrary polygon side counts, and non-edge-to-edge contacts in the new partition.

## The endpoint bound

A vertex of the source honeycomb has exactly three incident cells, pairwise whole-side adjacent. Thus the tree hypothesis forbids a vertex with three selected cells. Adding leaves recursively glues one convex disk along one entire edge, since touching any other included cell at a vertex would already make another whole-side adjacency. The union is a simple polygonal disk. The two endpoints of every glued edge are distinct reflex corners of its boundary, because the two retained angles sum to more than π. At every other union boundary vertex there is a single convex tile angle. For n source cells the boundary therefore has R=2(n−1) reflex corners.

For any finite partition of a polygonal disk into q convex polygons, take the internal seam graph with crossings and junctions split into vertices, and suppress redundant degree-two collinear interior vertices. Let v be its number of interior vertices, b its number of boundary vertices incident to a seam, and e its number of internal edges. Euler counting after adjoining the outer polygon boundary yields e=q−1+v. Every interior vertex has degree at least three, since two noncollinear edges alone make a reflex piece. Every boundary vertex counted by b has degree at least one in the seam graph. Thus 2e≥3v+b. Every reflex corner of the original boundary must be incident to a seam because one convex polygon cannot occupy its entire boundary sector. Hence

    R ≤ b ≤ 2(q−1)−v.

In particular q≥n for a tree group. When q=n the seam graph has no interior vertices and exactly one edge incident to each reflex corner, with no other boundary endpoints. The only possible seams are therefore disjoint straight chords pairing the reflex corners. This handles partial-contact partitions and permits collinear points along the boundary of the new pieces.

For a dimer there is only one possible chord, namely its original seam. The bound also excludes replacing the dimer by a single convex tile. For a trimer there are four cyclically ordered endpoints and just two noncrossing pairings. Their alternating pairing is impossible in a topological disk. One of the two remaining pairings is the source. The other gives two polygons bounded by a chord and the boundary arc between consecutive paired endpoints, and one remaining polygon bounded by both chords and the other two arcs. Every valid convex partition of this type requires all three lists to give positive-area polygons with all vertices on the weak inner side of every oriented edge.

## Finite trimer replay

The [exact replay](golden_seam_trimers.py) takes the central cell of each path of three cells in −32≤i,j≤32 and all nine unordered pairs of its neighbors that are not neighbors of one another. Leaves can extend one index beyond the window. It uses A=B=10, C=D=3, and the original and half-phase formulas for F,G. It cancels the shared oriented edges, asserts a single 14-edge boundary cycle and four reflex corners, and selects the noncrossing pairing other than the original. Its integer determinant tests reject every alternative, 38,025 for each phase. No floating point arithmetic, timeout, or heuristic geometry enters the test. Checking only necessary convexity consumes no assumption about whether the candidate chords are visible within the union.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/golden_seam_trimers.py
```

The dimer result holds throughout either infinite source and for any valid flow in the box-cut construction. The trimer result has the stated finite domain. Larger groups, especially groups with cycles, can change the number and incidence of reflex corners and remain outside the finite test. The general reflex-corner obstruction to convex partitions also occurs in the repository’s [Ammann contact patch work](contact-structure-ammann-double-corner-gate.md). The tree-group count and the two phase tests concern this crossing-stripe source. No distinct plane tiling is produced.
