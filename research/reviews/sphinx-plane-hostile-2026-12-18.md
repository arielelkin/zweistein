# Hostile review of the Sphinx plane examples

18 December 2026. **Verdict: valid.** The two nested arrangements in
[the proof](../lemmas/sphinx-triangle-trapezoid-plane.md) tile the entire
plane and each has trivial translation group. Both singleton convex
prototiles admit doubly periodic plane tilings.

The four-child packing and the convex cut were reconstructed from
polygon vertices. The independent program uses horizontal ray crossings
at the centroids of elementary lattice triangles. The polygon boundaries
follow elementary lattice edges, so agreement of the
open triangle sets proves disjointness and coverage after closure.
Iteration of the inverse similarity scales a disk about the fixed
point by two each time. The order-`n` subdivisions restrict to the same
order-`n-1` subdivision on child 2, which justifies taking the nested
union. This also accounts for the order-4 drawing coordinates.

The origin fixed by the native frame is the common vertex of the
unique sides of lengths 3 and 2. The earlier wording used the long
side and reflex vertex, whose distances to the two endpoints of the
long side are both `sqrt(3)`. The source proof now uses the lengths.
Fixing these sides and their common vertex fixes both remaining
endpoints, so every Sphinx pose is intrinsic. For the split version
individual triangles have symmetries. The audit therefore compares
only positioned shapes when enumerating parses.

A period sends a point that is a vertex of a tile to another vertex,
so is a triangular lattice vector. At each scale the anchor of a
parent differs from the anchor of any common ancestor by a lattice
vector divisible by twice that scale unit. Nesting then gives the
global coset. The independent program computed the group of 12
orientations via the two matrix columns and recovered the source and
refinement state sets. The only phase stabilizer is zero in both.
Removing common child polygons and comparing elementary triangle
incidences gave all 24 source clashes and 240 refinement clashes.
Thus no alternate phase can arise from a period and no alternate
parent in the same phase can coexist with the constructed one.
At each renormalized level the source proof repeats and gives
divisibility by the next power of two. In the refinement the orientation
and anchor of the first parent restore its four Sphinxes, so the first
recognition step is sufficient.

The singleton cells were compared directly to their lattice boxes,
including the half-turn translations and both period vectors.
The review concerns these exact tilings and their periods. Literature
priority was outside the audit.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_december_source_examples.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/verify_sphinx_plane_examples.py --check
```
