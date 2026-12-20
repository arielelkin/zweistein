# Independent audit of matched triples, mixed spokes and equality

19 December 2026.

**Claims reviewed.** For genuine convex pentagons P,Q with cyclic words
01234 and 02413 on five rationally independent lengths, consider any
plane tiling under the unrestricted conventions. Unless a doubly periodic
tiling exists, the [first lemma](../lemmas/zero-g.md) gives
1/6 ≤ Z ≤ 2/3 and Z+L ≥ 1 for the per-tile limiting frequencies of
fully matched triples and matched two-corner T's with different outside
labels. The [second lemma](../lemmas/zero-g-equal.md) rules out equality
in the latter bound and requires at least two indexed mixed supplementary
pairs and two distinct unordered outside pairs at positive L frequency.
The discrepancy space need not have any prescribed dimension.

## Assumptions checked and attempted counterexamples

I used the cited periodic singleton escape, the complementary-cycle
four-face torus, and the development of the checked flat gluings.
Reflection reverses both the corner order and the incident darts.
No orientation, maximum block length or positive lower bound on
frequencies varying across metrics is needed.

* A bank with a mismatched start must have at least two sides if
  finite. Rational independence forces identical multisets, and every
  such bank changes label. A block crossing the window uses a side
  in the bounded collar, with each side in just one block. The number
  of lost ends is O(R), even when long or unbounded blocks contain
  a positive fraction of the T's. They can only add to H and C in
  the required inequalities. A complete block with at least three
  sides per bank contributes at least two to H−M. This gives both
  the nonswap end bound and M ≤ C, even if a T on a bank is also
  the source of a different mismatch.
* Independently, 2F+H=3 and 3F+Q₄+K+2H+J=5 yield full triple count
  1+K+J. Substitution of M=1+K+J−Z+W+U+R₀ reproduces (1).
  Two equal indexed sectors along a matched spoke have the same
  outside labels. Different corners at opposite ends of that side
  on the same species would be consecutive supplements. Thus L is
  mixed.
* I checked the coincident-center gluing directly. Write subscripts
  for copy indices modulo two. The links use P corners 1 on copy i
  and 0 on copy 1−i with Q corner 8 on i, and Q corners 6 on i and
  5 on 1−i with P corner 3 on i. Remaining links run from P corner
  2 on i to Q corner 9 on i to P corner 4 on 1−i to Q corner 7 on i.
  These exhaust the twenty sectors and have total angle 2π each.
  Nonconsecutive centers in one species use the prior four-face torus
  by their angle equations alone.
* I tested using a mixed edge twice to defeat the flank estimates.
  Two centers on the same species flanking label i would have to be
  nonconsecutive or use the same endpoint. Across species a P center
  at 1 on mixed side 0 leaves corners 04,03 opposite 01,02.
  Completion forces 34 on P, hence a second P center. Affine relabeling
  covers both hands and species. The same-species consumption at i
  costs at least xᵢ or yᵢ even if two triangles share a central edge.
  With P centers 0,1 and one Q center j in 2,3,4, at least one of
  0,1 is a Q flank. Each P center shares a flank with j, so Z ≤ r
  and Z ≤ 2s. With both Q centers necessarily 2,4, summing the
  four displayed inequalities gives 3Z ≤ 2. Zero or single centers
  satisfy the stated weaker bounds directly.

## Mirror accounting

For swapped labels 2,3, a mixed spoke must use 1 or 4. For spoke 4
the far darts of the swapped sides lie at P3 and Q6, with free
labels 2 and 0. A simple end therefore forces the walk 3,2,0,2.
Reflection of labels exchanges spokes 1 and 4 and replaces Q6 by Q5.
If opposite ends of the mirror both came from identical-join swaps,
normalization is unique since the mirror dart fixes two ordered
labels. The two equations F366 and F355 force F356. T47 and T29
then leave F018 by subtraction from the two angle sums. Distinct
mirror rays have distinct opposite rays even if the vertex is shared.

For swaps with different L joins, the endpoint P3,P3 can be simple,
but Q5,Q6 leaves free labels 0,0 and cannot be simple or a two-sector
T. Two charges to a single full triple would share a sector. The
two different sides of that sector force its two different neighbors
on the same native polygon, ruling out 2π. This also handles reflected
sectors. With just one L join, six units would need both simple walks
to alternate on the swapped labels, forcing both outside sides of
that join to belong to the same species. With no L joins the six
units cost two non-L changes. Thus the bound on N+I holds. A mirror
at a two-corner T requires V. Bounding all other mates by their ray
counts gives
1−Z ≤ 3D+V+5U+6J+5B+3R₀+4Q₄ ≤ 5Z,
since V ≤ H−C ≤ D and B ≤ W. No step requires all mismatches to lie
on swaps.

## Equality and the finite test

Equality gives
K+W+R₀+(C−M)+(L+U+J−C)=0.
All terms are nonnegative. In particular full quadruples and
three-corner T's can survive. They must be internally matched,
and the latter must have distinct outside labels. A two-corner T
with mismatched spoke must also have distinct outside labels.
For finite complete nonwhole blocks the excess over two label
changes sums to o(area). Hence all but o(area) mismatch ends have
exactly one change on each bank. Both banks use the same two labels,
so a first join either repeats the starting label or switches to
the other. This argument bounds exceptional **ends**. It does not
discard interior joins of exceptional blocks. In particular a T
outside dart may still lead to an arbitrary T outside dart. The
reverse T-to-mismatch test is legitimate because it uses the same
bounded side as the forward test. An entire tile has only five
corners. Exceptional ends or zero-frequency stars can affect only
o(area) such tiles. This proves necessity of the tile support test
without a compactness or extension assumption.

The [independent checker](zero-g-equal.py) imports the earlier
[review code](parity-five-one.py) for the 95 sufficient systems
and tile relation composition. It imports no search code. It uses
directed label pairs, one Boolean per star, exact real angles and
the normalized matched triple on corners A04,A01,B14. Any positive
matched triple can be so normalized by translating labels and
multiplying by a unit modulo five with species exchange as needed.
The normalized triple and the required mismatch exist by the proved
bounds. The triple itself implies both species have positive density.

All ordered strings on 20 darts are tried at lengths 2,3 for T's and
3,4 for full stars, with only the mismatch and outside tests above
before quotienting by reversal and full rotation. Supplementary
and consecutive-triple exclusions are imposed by the angle equations.
The resulting 180,130,140,55 star types respectively are all retained
for the solver. Whole pairs must flip together. A mismatch dart with
label a opposite b must flip to an outside dart opposite a or b.
A T outside dart can flip to a mismatch only if this same condition
holds. The earlier verifier's empty cut gives the three tile states
of whole opposite dart, mismatch and outside. Its two-step relation
products around each remaining four corners match the replay's
successive propagation. Both tests permit T-to-T even with unrelated
outside labels.

Both commands completed in the locked environment with assertions
enabled, Python 3.12.16 and Z3 4.16.0, no timeout or explicit seed.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/zero-g-equal.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/zero-g-equal.py

The replay returned UNSAT on 465 stars after pruning. The independent
check returned UNSAT on 505 stars without pruning. Both exclude the
same 95 sufficient systems, including the ten nonconsecutive-center
pairs.

## Supplementary pairs and verdict

A single indexed L pair fixes the spoke and uses one prescribed corner
of each species. In the case with two centers per species I checked
the omitted sums directly against the four inequalities in the first
lemma. For P at 2,4 these are x₀+y₂ ≤ s and x₁+y₄ ≤ s by dropping
one term in each of y₂+y₄+x₀ ≤ s and y₂+y₄+x₁ ≤ s. For Q at 0,1
the analogous inequalities follow from the two bounds by r. The
other omissions are single terms. Distinct outside labels therefore
supply a prescribed nonwhole endpoint of capacity at most 1−Z.
In the single outside-pair case, both T47 and T29 would be necessary.
Their two equations leave F018 and F356 equivalent. The opposing
ends of their respective spokes have indexed pairs 0,8 and 1,8,
so neither end can contribute a matched triple. Each spoke uses
a fixed indexed endpoint. Removing these edges from the capacities
at 4 and 1 yields L ≤ 1−Z as claimed.

**Defects and repairs.** A reference in the draft's single supplementary
pair paragraph says the common flanks of x₀,y₂ and x₁,y₄ are 4 and 1.
The second flank is **2**. The needed inequalities are already stated
and proved in the first lemma, as checked above. This is a label typo
only. No change to a theorem, count or computation is needed.

**Remaining uncertainty.** Both checks trust Z3 for UNSAT without proof
traces. The lemmas leave open multiple outside pairs with Z+L > 1 and
give no existence theorem for a nonperiodic pair.

**Verdict.** Valid under the stated assumptions.
