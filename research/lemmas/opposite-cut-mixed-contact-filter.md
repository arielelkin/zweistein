# A finite contact filter for intersecting opposite-cut length pools

18 December 2026. The [independent review](../reviews/opposite-cut-mixed-contact-filter.md)
confirmed the filter and corrected overlap example.

Use the two strictly opposite-cut rectangle hexagons of the
[axis-swap theorem](opposite-cut-axis-swap.md), with arbitrary side
lengths. The following finite test can certify nonexistence or a
periodic alternative using exact comparisons. It can leave some pairs
undecided.

First a plane tiling implies arbitrarily large vertex-trivalent
whole-edge patches by the same
[corner-defect limit](opposite-cut-hexagons.md#why-testing-whole-sides-suffices).
Take a recentered limit, using positive inradii and finitely many
congruence classes. In this whole-edge tiling, at most one right
corner occurs at each vertex: two would require a straight third
angle. There are arbitrarily large disks in which every vertex has
exactly one right corner. To see this, count vertices in a disk of
radius R. At most O(R) tiles meet its boundary by the common diameter
bound and inradius packing. If T tiles are entirely in the disk,
the six corner incidences per tile and degree three at vertices give
2T+O(R) vertices. The same tiles contribute two right incidences per
tile, so only O(R) vertices can have no right corner. For every fixed
radius, the union of disks of that radius around the exceptional
vertices inside a growing disk has area O(R), giving arbitrarily
large clean disks after also reserving the boundary margin.

At a vertex label each corner by species, its native vertex, and its
hand. In counterclockwise physical traversal of the tile write its
incident sides as incoming and outgoing. Fix clockwise order of the
three corners about the vertex. The outgoing side of one corner then
shares the incoming side of the next. Enumerate ordered triples with
one right corner and two obtuse corners. Retain the triples when the
three specified side lengths agree across contacts and the two
obtuse exterior angles sum to 90 degrees. Both exterior angles are
strictly between zero and 90 degrees, so their tangents are positive
and the angle test is exactly that their product equals one. This is
a finite domain of at most 24 cubed triples, without symmetry
reduction. There is no need to test incidental intersections of the
polygons away from the vertex.

For each of the three contacts of a retained triple, change each of
the two incident labels to the adjacent native vertex at the other
endpoint of that side, keeping its species and hand. A support
triple must contain these two labels in the reverse clockwise order
on the same indexed sides. Delete a triple if any of its three
contacts has no support, and iterate to stability. This is necessary
in every sufficiently deep patch: after r rounds each triangle of
corners at graph distance at least r from the patch boundary survives
if every initial corner triple in the patch is on the input list.
The bound on the number of rounds is the initial number of triples.

If no triple survives, the polygons cannot tile the plane. If some
survive but none has an axial-slanted contact, arbitrarily large
clean patches have only same-role contacts by taking a sufficiently
deep subpatch after all deletions. The axis-swap theorem then applies
to those patches. Its length separation was used solely to obtain
whole contacts of the same role in the patches. The subsequent
angle, alignment, equality-partition, enumeration and development
arguments require no metric separation between axial and slant
pools. Hence there exists a doubly periodic tiling with at most
eight tiles per period cell whenever the input pair in this case
tiles. Its conditional drawing geometry is given by the origin
increments in the axis-swap theorem.

Surviving mixed contacts are a genuine open branch of this test.
Supporting a contact at its two ends does not certify geometric
closure or the existence of a plane tiling. The argument introduces
no specific new tiling.

## Exact rational replay

The [Python implementation](../searches/opposite-cut-mixed-contact-filter.py)
uses rational squared lengths and exterior-angle tangents. Its output
lists (total, mixed) ordered stars after each strict deletion round,
including the initial counts.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-cut-mixed-contact-filter.py 10 20 2 3 5 4 13 21 5 4 2 3
```

This returns `[(24, 0)]`. The two slant lengths are √13 and √41,
so both are distinct from the integral axial lengths. This command is a
disjoint-pool control.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-cut-mixed-contact-filter.py 8 9 3 4 5 6 10 11 3 4 5 6
```

This returns `[(72, 24), (48, 0)]`. The first tile has axial sides
of length five, and the southwest slant of each tile has length
five. Pruning removes all 24 initial mixed stars. The two
noncentral hexagons admit a repeat with four tiles and basis
(36,−20), (−13,15), given by the index torus (4,1,1) with
labels (0,1,5,4) in the axis-swap conventions. The atlas ID is
`opposite-cut-overlapping-lengths`. Its [exact Cartesian certificate](../certificates/opposite-cut-overlapping-lengths.json)
stores the drawing geometry. Among 1,269 six-sided faces read from
the atlas catalog and the research files ending in -atlas.json,
neither prototype’s normalized pairwise-distance spectrum matched
within 10⁻⁶.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.searches.opposite-cut-overlapping-lengths
```

The replay rebuilds the certificate and checks exact prototype
congruence, equality of total tile area and lattice covolume, and
disjointness of all lattice translates. The cell area is 280.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/opposite-cut-mixed-contact-filter.py 8 9 3 4 3 4 10 11 3 4 5 6
```

This returns `[(528, 360), (264, 96)]` and exercises the branch
with surviving mixed stars. The first tile happens to be centrally
symmetric, so this is a control for the filter and leaves no open
periodicity question for that particular pair.
