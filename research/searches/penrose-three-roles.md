# Four Penrose neighborhoods force a periodic alternative

**18 December 2026. Restricted computational obstruction.**
[Independent review passed](../reviews/penrose-spoke-independent.md#extension-to-three-distinguished-ears). This extends the
[fixed-ear result](penrose-spoke-transfer.md) to a choice between
inequivalent unit diagonals on one pentagon.

## Statement

Use the same edge-to-edge unit rhomb source containing the 430-rhomb
patch and the same two-junction complementary triangular and quadrilateral
sectors on each rhomb. The junctions can depend on the entire source.
The output on each seam must be a strictly convex pentagon.
Count the pentagons **with their source diagonal distinguished**, up
to isometry, including reflection. Call the resulting classes roles.

If there are at most three roles in the full plane construction, some
rhomb and its reflection generate a periodic tiling using output shapes.
Thus neither two shapes with one role each nor two with two roles on one
shape and one on the other can force aperiodicity by this construction.
The proof also covers three different shapes with one role each.

A pentagon can have an unused unit diagonal. Only roles actually used
are counted. The conclusion does not cover four or more roles, for
example two on each pentagon. We make no claim about every possible
topology of rhomb reassembly.

## The local periodic alternative

Use the notation of the fixed-ear argument. A label a specifies a role
and a hand. Write a* for its other hand. For a rhomb with state m,
start from a long side and take the labels a,b,c,d counterclockwise.
The long sectors are on sides 0 and 2. At every seam use the orientation
in which the long-side rhomb lies to the left, even when reading from
the other rhomb. The needed or supplied triangle in that frame is
determined exactly by its complex apex Z. Its base runs from 0 to 1.
Reflection sends Z_a to Z_(a*) = 1 − conjugate(Z_a).

A rhomb can be repeated on a checkerboard whenever either

    Z_a = Z_(b*) and Z_c = Z_(d*),     or
    Z_a = Z_(d*) and Z_c = Z_(b*).

Indeed, use the translation grid of this rhomb, with even cells holding
the given subdivision. In each odd cell reflect the subdivision in
one of its two rhomb diagonals. In the fixed grid side order the two
possible reflected lists are

    b*,a*,d*,c*     and     d*,c*,b*,a* .

Either choice exchanges the long and short sides. The triangles seen in
the odd cell must match those for c,d,a,b on the neighboring even cells.
The two tests above are exactly these matches, since equality of two
Z values is preserved by *. Glue the quadrilateral on each long side
to the triangle supplied by the neighboring short side. Equality of Z
guarantees the reconstructed shape is the original pentagon or its
reflection. This is a decomposition of a plane grid, with two rhombs
and four pentagons in a cell for the parity-preserving translations.
It uses only output shapes, even when the roles on a seam differ.
This is a sufficient test for an unwanted periodic tiling.

For contradiction suppose no such rhomb occurs in a putative source
conversion. Discard these local states before the remaining search.
One and two roles are already covered by the fixed-ear argument, so
assume exactly three roles for the enumeration.

## Finite reduction

Use six labels 0 through 5, with a* obtained by toggling the low bit.
Group the six nonzero Z values into blocks according to whether their
ratio is an integral power of w = exp(iπ/5). Each lies strictly below the
real axis. In each block the arguments therefore have the form
arg(B) + sπ/5, for a common value B at the least argument and shifts s
in {0,1,2,3,4}, including 0. In particular every member has the same
radius. Two labels in the block have identical Z precisely when their
reflections belong to the same block. In one direction equality forces
equality of the reflected values. In the other direction the distances
to 0 and to 1 are equal respectively, so the two points in the open
lower half-plane coincide.

Generate all partitions as restricted growth words starting at 0.
Permuting the three roles and independently exchanging hands preserves
the problem. Retain the lexicographically least block word, with block
names normalized by first occurrence, then the least shift word under
the remaining symmetries. Within each block assign distinct shifts to
distinct reflected blocks using every injection into {0,1,2,3,4} whose
image contains 0. These 306 cases include possibly unrealizable
patterns. Extra cases only weaken the exclusion.

Write v = w^m. A long label a has pentagon
(0, Z_a, 1, Q_a, L_a) in diagonal coordinates. The two long pentagons
on a rhomb, here called a dimer, satisfy the four equations derived in
the fixed-ear argument.

    L_a     = w^m Z_d,       L_(a*) = w^(5−m) Z_(b*),
    L_c     = w^m Z_b,       L_(c*) = w^(5−m) Z_(d*).

In particular L_a − conjugate(L_(c*)) = v. This excludes c = a*,
since v has nonzero real part. Encode the value w^k Z_j by
10 block(j) + s(j) + k. Its last digit ranges from 1 through 8.
If the last digit is at most the maximum shift in its block, this value
lies strictly below the axis, whereas every L must be strictly above.
Discard that possibility. Codes are exact for equality because different
blocks cannot be related by a power of w.

Each dimer now assigns one or two roles by fixing the pair of codes
(L_even,L_odd) within each long role. Retain only consistent assignments.
A half-turn exchanges a,c and b,d. Reflection replaces (m,a,b,c,d) by
(5−m,a*,d*,c*,b*). Thus one can first take a ≤ c and m in {1,2},
restoring the other states by these symmetries. A reflected state
was allowed here even if absent from the source.

Choose a dimer for each of m=1,2, rejecting disagreements on common
roles. They cover at least two long roles, since using only one would
require a=c on both and L_a − conjugate(L_(a*)) would have to yield
both acute rhomb angles up to reflection. The replay checks this
condition by assertion over the entire enumerated domain. If one
role remains, it must appear as a long label somewhere, so include
every extension obtained by one more dimer, alone or with a previously
assigned role. This covers every actual conversion using three roles.
Deduplicate complete assignments within each pattern.

For an assignment, reinstate every dimer whose one or two assigned
pairs agree. Include both half-turn and reflection choices. A center
rhomb must possess a single tuple (a,b,c,d) matching all four neighboring
rhombs. Each neighbor may independently choose any allowed tuple of
its own state. The shared label must be identical when read from the
long side. Every actual converted seam can be given one label including
a choice of hand even if the polygon is symmetric. This test permits
the neighbors to ignore all other contacts.

## Four necessary neighborhoods

In the table a row gives the center state followed by the four
neighbor states in counterclockwise order, starting at a long side.
Source indices are zero-based in the previous exact patch. The
first long side is the lower of its two side indices. Both possible
binary phases contain all four rows. Each test is applied cumulatively.

| States | Center in phase 0 | Center in phase 1 | Assignments remaining |
|---|---:|---:|---:|
| Before neighborhoods | | | 498,351 |
| 2 · 2 1 2 4 | 417 | 428 | 2,499 |
| 1 · 2 2 1 3 | 416 | 426 | 14 |
| 1 · 2 2 3 1 | 419 | 429 | 4 |
| 1 · 2 2 3 3 | 410 | 401 | 0 |

The final zero excludes the assumption that **all** source rhombs
avoid the checkerboard alternative. This establishes a periodic
escape without needing a global extension test for the attempted
nonperiodic assignment.

## Reproduction and limits

[Exact Python replay](penrose_three_roles.py) uses the same source
reconstruction and locked environment as the
[fixed-ear computation](penrose-spoke-transfer.md). Both commands
completed with assertions enabled, no solver, random seed or search
limit. The geometry command also checks the previous certificate and
two periodic control motifs.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_spoke_geometry.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_three_roles.py
```

The [literature boundary](penrose-spoke-transfer.md#literature-boundary)
is unchanged. There is no novelty claim.
