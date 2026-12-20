# A periodic alternative for two pentagons using at least six lengths

19 December 2026. [Independently reviewed](../reviews/pentagons-six-lengths.md). No priority or
realizable example claim.

**Theorem.** Take two genuine convex pentagons, allowing both hands.
If their ten sides have at least six distinct numerical lengths in
total and they admit a whole-edge plane tiling, there is a doubly
periodic tiling by the unmarked pair. The alternative can use a
subset of the species and can change the contacts.

## Reduction and angle restrictions

Use the [seven-length result](pentagons-seven-lengths.md) and
[distinct-length argument](pentagons-distinct-whole.md) first. The
[palette census](pentagon-rail-palette.md) leaves 128 six-length
patterns. Exactly one has both species internally five-distinct.
This leaves 127 canonical words. Denote the two pentagons by P,Q
and write the angles in units of π. Either species tiling alone
gives a periodic alternative by the [imported monohedral
classification](pentagrid-pentagon-monohedral-filter.md). So assume
neither can tile alone. All angles are strictly between 0 and 1,
and each pentagon's angles sum to 3.

For each pentagon label the vertices 0 through 4 in any cyclic
order, with angles a and outgoing lengths l. Impose these restrictions
at all cyclic shifts.

* No consecutive angles sum to 1. This is the Type 1 escape.
* If l₀=l₂, neither a₀+a₂ nor a₁+a₃ is 1. Either would give Type 2
  using the two choices of hand.
* If l₄=l₀ and l₁=l₂ and a₀+a₂=1, neither of these two angles may
  be 1/2 or 2/3. These are Types 4 and 5, reflecting the indexing
  if needed. The family convention is Rao Table 2 as in the
  [monohedral test](../searches/pentagrid_monohedral_family_filter.py).
* If l₄=l₀ and l₁ differs from l₃, it is impossible to have both
  a₁=a₄ and a₂=a₃. Indeed the angle-bisector reflection at 0 then
  takes vertex 1 to 4, takes the direction from 1 to 2 to the
  direction from 4 to 3, and reverses the unit direction of side 2.
  Add the directed boundary vector equation to its reflection.
  The only terms left are (l₁−l₃) times the sum of the unit vectors
  from 1 to 2 and from 4 to 3. If this sum were zero, both those
  unit vectors would be parallel to side 2, violating strict
  convexity at 2.

## A necessary real linear system with disjunctions

Number Q's indices 5 through 9. Agreement of side names means
equality of numerical lengths. A vertex link is a cyclic sequence
of signed corners. Traverse a corner (i,+) from side i−1 to i,
and (i,−) in reverse, taking all shifts in the appropriate pentagon.
Both choices are always allowed. Consecutive names must match
cyclically. Identify rotation and reverse traversal with every
sign negated. Use one nonnegative variable per link of size 3 or
4. If its weight is positive, require its angle sum to be 2.

For consecutive sectors record the ray as an ordered pair
((i,h),(j,g)), also identified under reversal and negation. Its
two incident ends at native corners are (i,h) and (j,−g), where
the sign now distinguishes outgoing side i from incoming side i−1.
Its opposite ray at the far endpoint has consecutive sectors
((j−g,g),(i+h,h)). Every compatible ray occurs among the four-sector
lists, since two consecutive sectors can be followed by their reverse
in reverse order with signs negated.

Take a subsequential limit of counts in growing squares divided by
the number of P centroids. Both species have positive lower density
by [compactness](two-type-uniform-density.md). The number of corners
and vertices crossing a fixed-width boundary band is of perimeter
order by area packing, so the boundary contributions vanish. For the
fixed metric valence is bounded by the positive minimum angle,
without any uniform bound across metrics. Thus all of these
conditions hold in the limit.

1. Write m>0 for the Q population relative to P. Let H be the weight
   of vertices of valence at least five. The sum of H and all the
   link weights equals 3(1+m)/2 by total angle.
2. Let hᵢ be the number of occurrences of corner i at those high
   vertices in the same normalization. Added to the occurrences at
   triples and quadruples, it gives 1 for P or m for Q. The sum of
   the hᵢ is at least 5H and vanishes if H vanishes.
3. Give each possible ray a variable counting its occurrences at
   high vertices. For each of the two ends of each corner i the
   corresponding incidence count in these variables must be hᵢ.
   Add the low link contributions to each ray count. The resulting
   count must agree with the opposite ray count, since they are
   paired along whole sides.

Every count is nonnegative. No other restriction on high links is
needed. In particular this relaxation does not assume that a corner
absent from all low links can be discarded. All implications involve
only linear real arithmetic.

## Periodic certificates

For a fixed word a cell is a list of signed faces and a matching
on their outgoing sides. Face codes ±1 stand for P and ±2 for Q.
Read the five corners of each face starting at its own 0, with
step the sign. Thus on a negative face the outgoing name at corner
i is side i−1. Number outgoing sides consecutively from zero. The
matching is a fixed-point-free involution on these numbers and
paired names agree. Glue reversing the face traversal along each
paired side. The link permutation sends an outgoing side to the
successor on the face of its mate.

If every link cycle has total angle 2 this gives a compact oriented
flat surface. The face gluings make a surface also at the vertices
because the cycles are exactly the individual circular links. The
universal cover of a component is the complete Euclidean plane
and the deck group acts freely by orientation preserving isometries,
hence translations. Compactness gives a rank-two lattice. The
lifted faces give the required tiling. Consequently a putative
counterexample must violate at least one link equation of **each**
recorded cell, regardless of how its own tiling is organized.

[Producer](../searches/pentagon_six_lengths.py) and
[cells](../certificates/pentagon-six-lengths.json). The producer uses
the existing palette generator and the indexed link conventions of
[the partner test](../searches/pentagon_high_partner.py). It asks Z3
for a model of the necessary system. For each model try to match
at most four faces using positive low link multisets, then at most
eight using all low angle equalities in the model. The two depth-first
searches have budgets of 500 and 4,000 recursive calls respectively,
starting with positive P. Failure would abort the run. Only checked
successes contribute constraints. Block the checked cell as above and
repeat until the system is unsatisfiable. Completeness of either
matching search is immaterial.

The completed run on Python 3.12.16 and Z3 4.16.0 in the pinned
environment used solver defaults with no timeout. Of 127 words, 107
give unsatisfiability without cells, 11 need one recorded cell and
nine use two. The 29 conditional cells have 4, 6, 8 faces in 19,
8, 2 cases respectively. No cell asserts existence of a metric.
Run at the repository root with assertions enabled.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_six_lengths.py

The [independent verifier](../reviews/pentagons-six-lengths.py) checks
every recorded gluing and the final implication for every word using
a separate flag model and Z3.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/pentagons-six-lengths.py

The theorem leaves smaller length sets and essential partial
contacts open. No independence of the lengths is assumed.
