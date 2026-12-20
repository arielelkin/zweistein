# Alternating base and roof seams

20 December 2026. [Independent review](../reviews/equimix-roof.md) passed. No new metric
or priority claim.

**Theorem.** On each of two genuine convex pentagons P,Q select two
nonadjacent sides X. The other sides are a one-edge base and a
two-edge roof. Suppose a whole-edge plane tiling matches X to X,
bases to bases and roof edges to roof edges. Then the unmarked
pair admits a doubly periodic tiling. If neither pair of base angles
is supplementary, there is a whole-edge repeat using both species,
with **at most twelve tiles**. Matching within each group can change
species, and there is no restriction on repetitions or equalities
between the length groups. Both hands are allowed.

This settles the exceptional angle ratios in the no-base-to-roof
case of [changing species along a row](zigzag-transducer.md).
In particular, when neither base length occurs among the roofs,
any whole-edge witness matching X to X suffices. The argument
does not cover stacks with mixed base-to-roof joins or require
that an arbitrary tiling admit such a stack.

## The stack

A supplementary pair of base angles gives a periodic singleton
by the [Type 1 construction](pentagrid-pentagon-angular-reduction.md).
Assume both pairs nonsupplementary. Write Y for bases and roof edges
together. Use the [two-rail argument](pentagon-two-rail.md#rows)
up to the last sentence of its Rows section. Its limit and stack
argument does not require the two species to be present in the
limit. To recall, the separation of X sides gives at least two Y
rays per vertex. Total Y incidences are three per pentagon and the
angle sum gives 3/2 vertices per pentagon up to boundary errors,
so a placement limit has exactly two Y rays everywhere. The
group restrictions persist. Giving roof tips formal angle π and
other corners π/2 makes Y paths formally straight. The disk turn
argument excludes closed paths and X chords to the same path.
Consecutive tiles along one bank meet on whole X edges and their
opposite Y chains trace the neighboring path. Thus there are
rows and seams in order, indexed by the integers.

Every seam with a base consists of bases only. Otherwise at an
end of a string of base matches both banks start a roof. Their
tips would coincide at the next vertex, impossible for two genuine
corners. Likewise every seam with a roof consists of roofs only,
staggered so that a tip on one bank faces a join on the other.
Each row has one seam of each kind. Choose a consistent left-to-right
order along the stack. On a roof seam, interleave the two rows in
the order of their tips. On a base seam, align the two rows by
their bases.

## Angular coordinates and local graphs

For each species let δ be π minus the sum of its base angles.
At each base vertex there are two incident base endpoints on each
bank. Center each angle there by subtracting π/2. Their sum is
zero. Read the ordered pair of tile labels at successive matched
bases. There are finitely many labels, recording species and choice
of left X slot. On any directed cycle in this sequence the sum
of δ over both banks is zero since both base ends of each tile
are counted. Such a cycle exists. The two δ must be nonzero with
opposite signs. Exchange P,Q if necessary and measure angle
differences in units of δ on P. Thus

    δ_P = 1,      δ_Q = −b,      b > 0.

A label i is 0 or 1 for P and 2 or 3 for Q, specifying which
native X slot is on the left. Write i* for its mate, exchanging
0 with 1 or 2 with 3. Let aᵢ be the centered base angle at
the left X slot and cᵢ the centered outer roof angle there,
both in these units. The corresponding right angles are aᵢ*
and cᵢ*. Here the star acts on the subscript. For the roof
tip angle T the pentagon angle sum gives

    (π − T) / δ_P(original units) = cᵢ + cᵢ* − δᵢ.

This is why only differences between the c values matter below.
There are two finite directed graphs, both with vertices ordered
pairs of labels.

* The roof graph reads successive interleaved tips. Include
  (x,y) → (y,z) when

      cₓ* + c_z = c_y + c_y* − δ_y.

  The neighbors x,z in one row supply the two angles
  opposite the tip of y.
* The base graph reads successive pairs of matched bases. Include
  (x,y) → (z,t) when

      aₓ* + a_y* + a_z + a_t = 0.

Before testing length equalities, trim each graph by repeatedly
deleting arcs missing a predecessor or successor. This preserves
every bi-infinite walk. A nonempty trimmed graph contains a cycle.
In either graph a cycle forces the value of b, a positive rational.
In the roof case add the triple equations around the cycle. The
c terms cancel, leaving the sum of the δ values zero. The same
argument on bases was given above.

## Finite angular enumeration

On roofs subtract the first c from all c values. The equations
are now affine in three variables and b. Separately, on bases
write

    (a₀,a₁,a₂,a₃) = (u, −1−u, v, b−v).

Only b connects these systems. For each of the 64 roof and
256 base transitions in its own system take the affine row
of coefficients with constant last. Enumerate the spans of
all subsets by beginning with the zero space and at each new
row retaining both the old spans and their sums with that row.
Use integer Gaussian elimination to deduplicate. Discard any
span containing a nonzero constant or forcing b ≤ 0. Both
conditions persist when adjoining rows. Since b is the last
variable, a pivot in its column determines b by the ratio of
the negative constant and the positive pivot.

For each remaining span form its graph from exactly the rows
in the span. This covers the actual graph at any possible
angles. Take the span of all equations true there. Every row
in that span also vanishes there. No feasibility of the
other spans as polygonal angles is needed. Match nonempty
trimmed graphs by their forced value of b.

For the length tests let Xᵢ be the length at left X slot i
and Yᵢ the length on the left half of that roof. Independently
enumerate all 15 set partitions of each list of four labels and
both choices for equality of the two base lengths. Cross-group
equalities do not enter these matchings. On the roof triple
above require Xₓ* = X_z and Yₓ* = Y_y. The latter tests
the shared edge on the left of the tip of y. Its right edge is
tested at the next step. On the base transition require Xₓ* = X_z
and X_y* = X_t and require the base lengths at x,y to agree.
Trim again. The same X partition is used on both graphs.

Finally retain only horizontal adjacent pairs of labels which
occur both as (x,z) in a roof triple and as an aligned bank's
successive pair in the base graph. The base graph is symmetric
under exchanging the banks. Remove transitions using any discarded
pair on either row, and trim again until unchanged. A row in the
actual stack appears in both roles, so these steps preserve every
actual transition.

## Short repeats and the remaining exclusion

Use two successive steps in the roof graph as a single step.
Thus a vertex (x,y) reads one tile from each row, and the next
vertex reads the next tile from each. The stagger is built in.
For width n, take all directed closed walks of n steps in each of
this graph and the base graph. Their projections give pairs
of cyclic n-letter row words. Identify rotations independently in
the two words, retaining an arc between the resulting classes.
Distinguish rows with roofs up and rows with bases up. A roof arc
leads from the first kind to the second, and a base arc from the
second to the first.

A directed cycle of height h in this last graph yields a periodic
tiling with nh tiles in the repeat. To see this, make h cyclic rows
of n tiles. On each row glue adjacent tiles by their indicated X
edges. Between each pair of successive rows use a realizing closed
walk for that arc, matching its occurrences to the chosen row
words by the two cyclic shifts. These offsets are free on the two
sides of a row. At a base seam pair the bases, and at a roof seam
pair the two halves in staggered order as prescribed by the walk.
The native orientation in a cell is fixed by its left X slot and
choice of roof up or down. All paired lengths agree. This gives
a connected closed oriented surface of annular rows joined along
boundary circles. Every base link has the indicated four angles,
and every roof link the indicated three. Their sums are exactly
2π. Its universal cover is therefore the Euclidean plane, with
deck group a translation lattice by compactness, orientation and
freeness. The lifted polygons give the required tiling. Every
closed base walk uses both species by the nonzero δ values.

For graph pairs not yet giving a cycle, take all pairs of
ordinary n-letter words read on n consecutive vertices in the
two step sizes above. Remove pairs with no overlapping predecessor
or successor on n−1 positions simultaneously on the two rows.
Also require each projected word to occur in both projections
of each graph. Indeed each row in the actual stack occurs on both
kinds of seam. For bases either order of the banks works, and for
roofs interleaving can start on either row. Iterate until unchanged
or a list is empty. Emptiness rules out a plane witness for that
graph pair.

## Counts and replay

The 620 roof and 1,141 base spans give 93 and 364 distinct nonempty
trimmed graphs, with 3,526 equal-ratio pairs. The length tests leave
5,671 distinct nonempty graph pairs across all partitions. The
horizontal support test leaves 855.

| Width | Height two | Height four | Empty after word test | Still open |
|---|---:|---:|---:|---:|
| 2 | 475 | 0 | 0 | 380 |
| 3 | 200 | 8 | 8 | 164 |
| 4 | 76 | 0 | 0 | 88 |
| 5 | 72 | 0 | 0 | 16 |
| 6 | 16 | 0 | 0 | 0 |

Only the exhibited upper bounds matter, with maximum product 12.
The numbers are graph counts, not geometric tilings or sharp minima.
The [executable check](../searches/equimix-roof.py) uses the pinned
Python standard library with assertions enabled, no solver, seed or
timeout. The enumeration completed at width six. Run at the repository
root.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/equimix-roof.py

The argument is independent of metric sampling. Earlier rational-angle
probes, including a discarded corner-indexing error in a separate
floating-point generator, and exploratory contact searches are not used.
