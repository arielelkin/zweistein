# Pentagons across Penrose seams

**2026-12-18 · Restricted exact obstruction.** Author cross-check complete.
[Independent review passed](../reviews/penrose-spoke-independent.md). This tests one proposed transfer of a hierarchy.
The experiment does not decide the unrestricted convex-pair problem.

## Hypotheses and result

Start with an edge-to-edge tiling by unit rhombs with acute angles 36° and 72°,
containing the 430-rhomb source patch below. In each rhomb put two
interior junctions, join them, and join each to the two endpoints of a
different one of two opposite sides. The resulting sectors along the
four edges must be triangles and quadrilaterals alternately. Require
opposite sector types across every shared edge. Erase that edge to fuse
the triangle and quadrilateral into a strictly convex pentagon.
The junction coordinates can depend on the full context.

Suppose at most two pentagon shapes result up to isometry, each with a
fixed choice of triangular ear up to its symmetries. In other words the
original unit diagonal, with its triangular side specified, has just one
role per pentagon class. This holds in particular if there is only one
unit diagonal per class.

**Conclusion.** Every triangular sector is the same isosceles triangle.
Each of the two resulting pentagons tiles the plane by itself with a
four-face periodic cell. Therefore these shapes cannot force aperiodicity.

The test allows reflected copies throughout. It assumes the source
and the recomposition scheme only for a proposed construction. The
periodic counterexamples satisfy the unrestricted rules. The
[previous inset test](penrose-branch-edge-fusion-2026-11-21.md)
used type-dependent offsets along the two selected rhomb directions.
Here we solve for the necessary spokes from shape congruence, allowing
arbitrary junctions. The fixed ear is an explicit limitation.

## Why twelve contacts are required

Traverse each rhomb counterclockwise. A long edge is incident to a
quadrilateral inside that rhomb, a short edge to a triangle. At each
vertex, alternating roles and complementary roles across edges give a
consistent binary color according as the outgoing edge is long or short.
Colors alternate along edges. On the connected source there are just
two such phases.

Put `w = exp(iπ/5)`. A rhomb has state m if its angle at the start of
each long edge is 36m degrees. At a shared edge record the states (m,n)
of its long-side and short-side rhombs in that order. The angle of the
second rhomb at the same endpoint is 36n degrees, since this is the end
of its short edge. In the first phase the exact counts are

| m versus n | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| 1 | 15 | 60 | 35 | 0 |
| 2 | 60 | 115 | 0 | 60 |
| 3 | 35 | 0 | 130 | 100 |
| 4 | 0 | 60 | 100 | 45 |

The other phase takes (m,n) to (5−n,5−m). Both require all 12 ordered
pairs with m+n different from 5. This is a finite source fact, with no
assumption about the language of arbitrary rhomb tilings.

[Exact geometry replay](penrose_spoke_geometry.py) uses the
[five-deflation construction](penrose-center-voronoi-quadrilateral-2026-10-19.py)
from the retained [recurrence](../sources/penrose-preshing-author-2026-10-19.py).
It checks the paired rhombs and leftover boundary triangles by exact
orientation, cancellation of every internal edge and exposed boundary
length via oriented area against the decagon. Indeed the remaining
oriented boundary is a nonnegative integral cycle supported on that
decagon. Its area fixes its multiplicity at one. Summing winding
numbers gives coverage once away from edges. It also checks the
bipartition. The [certificate](../certificates/penrose-spoke-transfer.json)
lists both counts and a witness (rhomb i side j, rhomb k side l) for
every required ordered pair. Indices use the counterclockwise vertex
orders in the replay. The full source tiling hypothesis ensures that
even rhombs near the patch rim carry all four edge labels.

## Solving backward from a pentagon shape

Label each **oriented** pentagon by a in {0,1,2,3}, with its reflection
a* obtained by toggling the low bit. Use two labels even for a
reflection-symmetric shape. Duplicate a class if necessary.
Orient its unit diagonal from 0 to 1 with its long sector above. Its
counterclockwise vertices are

    0, Z_a, 1, Q_a, L_a .

The apex Z_a lies below the real axis. Reflection gives
`Z_(a*) = 1 − conjugate(Z_a)` and
`L_(a*) = 1 − conjugate(Q_a)`.
Thus the fixed ear determines Z and L per label.

In a rhomb with vertices 0, 1, 1+v, v, where v = w^m, let a,b,c,d
be the edge labels in that order, starting long. Each label is read
in its pentagon's long orientation, even on a short edge. For example
the short side from v to 0 uses the diagonal from 0 to v in d. The
junction at that side equals both L_a and v Z_d. At the other junction
Q_a = 1+v(1−Z_b). Consequently, defining M[a,d] to be m when
L_a = w^m Z_d for m in {1,2,3,4}, and zero otherwise, we require

    M[a,d] = M[c,b] = m,
    M[a*,b*] = M[c*,d*] = 5−m.

The second equation follows by conjugation using −conjugate(v) = w^(5−m).
The opposite long edge uses the same calculation after a half-turn.

## Exhaustive finite test

A row can have two nonzero entries only when the corresponding Z values
have the same radius and differ by w^k, −3 ≤ k ≤ 3. For each triangle
its two radii are its side lengths from the endpoints of the unit base.
Equal lengths mean the triangle is isosceles and both Z values coincide.
Two different radii in common between the two triangles imply the same
triangle by side-side-side, with a possible exchange of labels. Equality
of just one actual Z value also forces identical triangles, since the
other value follows by reflection. These give the following possibilities,
after ordering the shapes and choosing which hand is first.

* No effective radius match across classes, with zero, one or two
  isosceles triangles. A shared radius with an incompatible argument
  difference cannot occur together in one row and needs no extra case.
* Identical triangles, scalene or isosceles.
* One common radius with distinct apex vectors satisfying Z_2 = w^(−k) Z_0,
  k in {−3,−2,−1,1,2,3}. The first triangle can be isosceles. Two
  isosceles triangles with a shared radius would coincide.

For each of these 17 patterns choose a row by setting L to any w^m Z_j
and entering all induced equalities. A row absent in the actual tiling
can be filled arbitrarily this way, as adding matches preserves all
necessary witnesses. A used label needs both rows since the two ends of
its long edge use opposite hands.

[Enumeration](penrose_spoke_transfer.py) takes four rows independently.
It keeps matrices supporting all four m, then all four complete rhomb
states under the equations, then each required contact. A contact (m,n)
only needs some state m rhomb and some state n rhomb with a common
label on the first's long edge and the second's short edge. A half-turn
exchanges the two long and two short positions of a rhomb. The test
does not demand global consistency between the separate contact
witnesses, so the necessary filter is safe for exclusion.

The totals, counting patterns separately, are 392,328 matrices, 70,672
supporting the angles, 1,472 supporting all four rhomb states, and 8
supporting the contacts. **All eight require the same isosceles
triangle.** The [author cross-check](penrose_spoke_crosscheck.py)
reconstructs the candidate rows from equalities and directly enumerates
the four edge labels for each rhomb. No numerical comparison enters the
test.

## Periodic escape for every surviving metric

Write Z for the common apex, so Z = 1 − conjugate(Z). Every long edge
has a pentagon

    0, Z, 1, 1+v(1−Z), vZ.

Changing m to 5−m gives its reflection. Both long sectors in a rhomb
are related by a half-turn. The two rhomb types yield different pentagon
areas, half the areas of the corresponding rhombs, since the two
triangles removed from a rhomb are replaced by two congruent triangles.

For either single rhomb type, take the grid generated by 1,v and
alternate the long direction on the two parity classes of grid cells.
The same isosceles triangular sectors fit each rhomb by congruence to
the source cut, including after reflection. At every seam a triangle
and a quadrilateral reproduce one of the pentagons above. This gives
a periodic plane tiling using that pentagon alone. A basis is 1+v, v−1.
Its cell contains two rhombs and four resulting pentagons. No claim
about minimality of this cell is required.

## Drawable example and reproducibility

Take Z = 1/2 − (w−w^−1)/20. The height is h = sin(36°)/10.
The two triangular apices in a rhomb are inward offsets by h of
opposite side midpoints. They lie strictly inside, since each distance
to an adjacent support line starts at sin(36m°)/2 > h. The triangles
are disjoint since 2h < sin(36m°). The two remaining sectors are
bounded by the segment joining these junctions and the four spokes.
The exact strict convexity checks on the two fused pentagons also
show these remaining sectors are convex, by clipping at the unit edge.

In phase zero the 815 interior seams produce 315 and 500 pentagons of
the two kinds. Exact cancellation leaves 155 exposed sides. The origin
is a patch vertex. Its least distance to an exposed side is positive,
so the disk out to that radius is covered. Dividing by the larger
pentagon diameter gives 6.72834 approximately. Among 720 pentagons with
neighbors on all five sides, there are 130 distinct neighborhoods up
to translation, with largest multiplicity 15. These measurements describe
a constructed finite patch. Periodic escapes already decide the pair.

The atlas IDs are `penrose-spoke-36-pentagon-alone` and
`penrose-spoke-72-pentagon-alone`. The two four-face motifs use
the same construction on a one-type grid. Exact checks pair directed
sides modulo their lattice and compare area with the lattice determinant.
A diagnostic comparison of all normalized five-vertex distance spectra
with prior atlas polygons returned no match within 1e−5.
The atlas projections are rounded to ten decimals for display.

Use the repository's locked Linux environment, with assertions enabled.
All three commands completed without a search limit, randomness or a solver.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_spoke_transfer.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_spoke_geometry.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose_spoke_crosscheck.py
```

Adding `--write` to the geometry command regenerates the certificate
and both atlas JSON files. The default compares against retained data.

## Literature boundary

Web and arXiv search on 2026-12-18 used “Penrose rhomb convex pentagon
tiling subdivide rhombi pentagons aperiodic pair unmarked pentagon
reconstructions 2026”, “aperiodic tiles convex pentagons Penrose decomposition
rhomb pentagon Sugimoto 2026”, and “site:arxiv.org unmarked convex pentagons
aperiodic set two polygons tiling 2026 Penrose”.
Sugimoto's [Converting tilings with multiple types of rhombuses to
pentagonal tilings](https://arxiv.org/pdf/2203.04457), §§2 and 5.1,
uses the C20-T2 four-equal-side Type 2 family and Penrose rhombs.
The surviving pentagons have these same four equal spokes and a pair
of supplementary nonadjacent angles at the diagonal ends.
The periodic construction here is explicit. No claim of novelty for
the shapes or general rhomb conversion is made.

A material change would permit different inequivalent unit diagonals
for different placements of the same pentagon. Then a single shape
can supply more than two oriented labels. Neither the matrix count nor
the exclusion covers that extra freedom. The [three-role extension](penrose-three-roles.md) treats one additional choice of diagonal.
