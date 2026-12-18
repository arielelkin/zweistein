# Balanced rank ten for common-side equilateral pentagons and heptagons

18 December 2026. **Proof with finite computation. [Independent project review](../reviews/unit-projection-multiple-independent.md) passed.** No literature priority asserted.

## Claim and hypotheses

Let P be a nonregular equilateral pentagon and Q an equilateral heptagon
with the same side length. Both are convex with all interior angles
strictly between 90° and 180°. Let δᵢ = (angleᵢ − 120°)/60° at each of
the twelve native slots. A star is a multiset of three slots, repetitions
allowed, represented by its row of multiplicities. A set of stars is
balanced if its rows annihilate δ and a strictly positive linear
combination of them equals the all-ones vector. Its rank is the row rank
over the rationals.

If the pair tiles the plane and some balanced star set has rank at
least ten, then up to common scaling and congruence the pair is
exactly one of the [four examples](unit-projection.md). Conversely
each example satisfies these conditions. **All four have a tiling with
two independent translations**, with four, six or eight tiles in
the exhibited cell. If the balanced set is required to be an actual
positive limiting inventory, exactly the α pair remains, under the
convention of freely assigning native numberings on symmetric copies.

The definition of tiling permits reflections, partial contacts and
omission of a species. The strict bounds force three corners and
whole-edge contacts at every vertex, and the [boundary count](unit-planes.md)
gives equal limiting species counts and balanced positive inventories.
There is no assumption that a postulated algebraic balanced set occurs
in a tiling. The [smaller projection result](unit-projection.md) and
its [independent review](../reviews/unit-projection-independent.md)
provide all four exact constructions, their balanced sets and the
distinction between the two inventory requirements. Here we remove
the restrictions on coincidences under projection.

## The projection to use

The rational dimension of the deviations is at least two. Their sum
on the pentagon is −1, so dimension one forces rational angles in
degrees, excluded by [the rational-angle theorem](rational-equilateral-heptagons.md).
The rank hypothesis leaves exactly two rational kernel dimensions.
The balanced set has rank ten. The two columns of the deviation
coordinates in any rational basis are independent and span that kernel.
Merge equal deviation vectors into ℓ labels, keeping multiplicities.
The merged rows have rank ℓ−2. Indeed every annihilating column
lifts to the native kernel by repetition, and both coordinate columns
are present.

Project along a nonzero deviation vector so the first coordinate
vanishes on that vector. By the [magnitude argument](unit-projection.md#why-eight-magnitudes-suffice)
some such projection has at most eight distinct nonzero magnitudes.
Among all those choose one giving the largest number s of distinct
**signed** values including zero. Define q = ℓ−s. If q≤1 the previous
classification applies. For q≥2, the primitive signed column occurs
in the [projection enumeration](unit-projection.md#exact-enumeration-of-projected-values)
with m magnitudes, 1≤m≤8. Its s values v have positive multiplicities n.
Since the column sums to zero there are both signs and s≥3.
Also s≥m+1. Thus 2≤q≤min(9,11−m). This gives a finite range
without an angle-denominator or precision assumption.

Collapse stars onto these s signed values. The actual collapsed
rows of the postulated balanced set have rank s−1. In fact every
annihilating column repeats to one on the ℓ labels. Equality on even
one pair of *distinct* deviations with the same projection kills
the second coefficient. Only multiples of v remain. Also n is a
positive linear combination of the collapsed rows. Thus we need
only the retained systems flagged with rank s−1 in the original
projection code. Their surviving triple lists contain every true
collapsed row. In this argument “true” means belonging to the balanced
set or its image, without a geometric occurrence assumption.

## Recovering several merged groups at once

The [multiple lift](../searches/unit_projection_multiple.py) uses these
steps.

1. For each vᵢ let rᵢ be the number of its distinct deviation labels,
   with 1≤rᵢ≤nᵢ and Σ(rᵢ−1)=q. In each group order the labels by
   increasing second coordinate. Take every ordered composition of
   nᵢ into rᵢ positive multiplicities. Simultaneous reversal in every
   group is induced by negating the second coordinate, so take one
   representative of that reversal. Write N for all ℓ multiplicities
   in group order.
2. Write y for the second-coordinate column. Subtract a multiple of
   the first column to make y zero on the first label at a fixed
   maximal |vᵢ|. The free variables are then s−1 group starting
   values and q **strictly positive gaps** between consecutive y
   values in each group. A within-group label uses the starting
   value plus the corresponding initial sum of gaps.
3. Starting with n, choose s−2 independent additional collapsed rows
   from the true set. Such a choice exists by the rank just proved.
   Deleting the column of the selected maximal |vᵢ| preserves
   independence because the rows annihilate v. The routine `bases`
   processes triples in order of increasing number of expansions.
   A dependent row remains available for later gap equations.
   When an independent row is encountered, first try it in the basis.
   Also try omitting it completely and reapply the original necessary
   support tests to n and the remaining triples. The omission branch
   needs rank s−1 and cannot lose a previously selected row. For any
   true set follow the include branch at its independent rows and
   the omission branch at independent false rows. The required rank
   and positivity keep this path until a basis is complete.
4. For each selected triple choose one of all expanded triples on
   its labels, including repeated slots. Use the resulting s−2
   equations on y together with N·y=0. The coefficient matrix on
   starting values is the chosen square basis, so integer elimination
   expresses y as a homogeneous linear function Fg of the gaps g,
   up to a common positive scale. The columns of F are independent
   since differences of consecutive labels recover the gaps times
   that scale.
5. For **every** available expanded triple R, including other
   expansions of previously chosen triples, form the gap equation
   (RF)g=0. This last step is important. Two expansions of the same
   projected row can impose different independent gap constraints.

Along the true path pick one true expansion of each chosen row.
The true gap equations then have rank q−1. Their solution space
maps injectively by F into the two-dimensional true kernel with
one specified nonzero first-coordinate slot normalized to zero
on y. This leaves one dimension and the actual gaps provide a
nonzero solution. Moreover, **the true gap rows have a strictly
positive linear dependence**. Their original positive combination
equals N, and NF=0 holds identically by construction.

## Enumerating positive gap rays

The following elimination argument applies each time d≥2 gaps remain.
The true residual rows have rank d−1, admit a strictly positive
linear dependence and annihilate a strictly positive column. Drop
zero rows and combine positive proportional rows into a single
primitive row. These properties persist. Opposite orientations
must be kept separately. A nonzero row of only one sign is
impossible and can be dropped.

There must be at least d remaining oriented rows by dependence and
rank. Every remaining column takes both signs among the true rows.
Otherwise dependence makes the column zero throughout, placing its
coordinate unit vector in the one-dimensional kernel. That vector
cannot span a strictly positive solution when d≥2.

The routine `forced_rays` chooses a column and sign having the fewest
candidate rows. Branch over these rows in sorted order, deleting
the earlier rows of that sign. For the true path take the first true
row in this order. Orient the pivot row w to have positive entry
D in the chosen column j. Replace every other row u by

    D u − uⱼ w.

This is restriction to the chosen hyperplane in the remaining gap
coordinates times a positive scale. The rank on true rows drops by
exactly one because the selected true row spans the kernel of this
restriction. Applying the same linear map to the positive dependence
gives another one after dropping zeros and scaling by positive gcds.
Negating the pivot to orient it has no effect on the dependence
since the restriction kills it. Thus the inductive hypotheses hold.

Keep prior pivots reduced by each new equation. Their positive pivot
entries remain positive. A resulting pivot equation with no negative
coefficient is impossible. When one free gap remains, assign it the
least common multiple of the pivot entries and solve for the rest.
This yields a positive integer representative of every required ray.
The argument permits several independent equations from a single
collapsed triple, regardless of split multiplicities.

For each ray reconstruct y and the ℓ vectors A with their multiplicities.
If some nonzero vector (a,b) in A has determinant values ay−bx on
(x,y) in A giving at most eight nonzero magnitudes and more than s
signed values, discard this reconstruction. The original direction
was chosen to maximize s among precisely these possibilities. Thus
a true system is retained on at least its maximizing direction.
Recheck necessary balance and rank ℓ−2 on the expanded zero-sum triples,
then deduplicate by [rational basis change](unit-projection.md#recovering-the-rank-ten-systems).
The resulting list is a superset. Its size does not count verified
tilings or even feasible positive inventories.

## Metric and terminal checks

Use the preceding [one-parameter metric test](unit-projection.md#the-one-dimensional-shape-calculation)
on every retained system. This is the identical routine, including
the irrational-parameter argument, the equilateral ordering theorem,
the strict angle bounds, both directions around Q and the conservative
rational endpoint estimates. All unresolved depth-28 intervals for
P go to the Q check. All unresolved Q words go to the terminal check.
There is no identification of numerical coincidence with exact
closure.

The search covers 43 pairs (m,q). The columns below count ordered
multiplicity patterns up to simultaneous reversal, collapsed bases
tried, choices of one expansion per basis triple, positive gap rays
visited before deduplication, canonical systems after the necessary
tests, and Q words tried and retained.

| q | Patterns | Bases | Expansions | Gap rays | Systems | Q tried | Q retained |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 4,535 | 14,572 | 140,012 | 42,287 | 1,153 | 334,944 | 4 |
| 3 | 3,208 | 7,023 | 261,108 | 29,835 | 455 | 113,256 | 0 |
| 4 | 2,031 | 3,028 | 260,139 | 28,654 | 253 | 56,376 | 0 |
| 5 | 1,172 | 1,435 | 158,637 | 38,277 | 61 | 13,320 | 0 |
| 6 | 542 | 586 | 59,472 | 29,208 | 8 | 0 | 0 |
| 7 | 189 | 197 | 23,783 | 34,567 | 3 | 1,440 | 0 |
| 8 | 41 | 41 | 2,291 | 11,874 | 43 | 5,220 | 0 |
| 9 | 6 | 6 | 129 | 5,703 | 25 | 8,640 | 0 |

There are 1,604 distinct canonical systems across all q. The table
counts a system once in each q where it survived. In particular
the generator may also keep a direction whose projected zero group
contains only a zero original vector. Such a direction would not be
in the maximizing comparison and may produce extra copies at other
q. This deliberate overcount is harmless for exclusion. The four
terminal records from 533,196 Q tests are exactly records in the
[earlier certificate](../certificates/unit-projection.json), including
the rational intervals, bases and both polygon words. They are the
β₄ and β₈ pairs twice each by the [terminal argument](unit-projection.md#terminal-cases-and-scope).
Thus no additional pair can arise. All four earlier examples meet
the weaker hypotheses and have the indicated lattice constructions.
The previous crown and mirror arguments distinguish the actual
rank-ten positive inventories. This completes the claim.

## Scope, evidence and replay

The proof assumes the rank bound on *some* balanced set. Nothing
in the search infers that rank from tilability alone. In particular
a strictly obtuse common-side equilateral pentagon and heptagon
forming an aperiodic pair would have a nonregular pentagon by the
[regular result](regular-multiple.md). Their limiting positive
inventories would all have rank eight or nine, by this theorem and
the [rank-seven result](unit-planes.md). No algebraic balanced set
could have larger rank. This leaves both ranks open, even when the
deviation span has rational dimension two.

### Consequence for few distinct angles

Let ℓ be the number of distinct deviations of a remaining aperiodic
candidate. Merge equal deviations in any balanced set and call the
merged rank r. A basis of merged triples covers every label since
the multiplicity vector belongs to its span and is positive.
Thus r≥⌈ℓ/3⌉. Splitting each triple uniformly among all choices
of its native slots gives another algebraic balanced set of rank
12−ℓ+r, as in the [four examples](unit-projection.md#checking-the-hypotheses-on-the-four-examples).
Indeed rows differing at just one occurrence span all differences
within each label. The theorem forces 12−ℓ+r≤9. Consequently ℓ≥5.

For ℓ=5 necessarily r=2. After numbering the five labels 0 to 4
the two basis triples must be 012 and 334, or 012 and 234, since
together they cover all five. No other star row belongs to their
span. Each row has a private label of coefficient one, forcing the
two coefficients of any star in their span to be nonnegative
integers summing to one. The multiplicities are therefore

    (x,x,x,2y,y)   or   (x,x,x+y,y,y),

where x,y are positive integers with x+y=4. In either case P
cannot use all five labels. The angles above 90° on any three
distinct P corners have total excess strictly below the full
pentagon excess of 90°, whereas triple 012 requires exactly 90°.
Thus the [equilateral order lemma](obtuse-three-completion.md#ordering-an-equilateral-pentagon)
forces multiplicities 2,2,1 on P. These are necessary restrictions
for a future search, with no sufficiency or plane existence claim.

### Verification record

The [certificate](../certificates/unit-projection-multiple.json)
contains counts for all 43 parameters, SHA-256 digests of the sorted
canonical systems globally and for each q, and all four terminal
records in the preceding format. The [producer](../searches/unit_projection_multiple_run.py)
regenerates the signed projections, lifts and metric checks. The
[terminal verifier](../searches/unit_projection_multiple_verify.py)
checks inclusion and re-applies the earlier exact terminal tests.
As an additional regression test for the signed elimination, it
checks all 4,096 subsets of the twelve mixed-sign vectors in
{−1,0,1}³. Pairs of opposite rays on two independent lines and
positive three-term circuits give 1,920 required subset–ray
incidences by cross products. The routine supplies every one.
This small test does not certify high-dimensional enumeration.

Use the locked Linux x86-64 Conda environment, assertions enabled.
The producer uses four processes, ordinary integer and rational
arithmetic and no random seed or solver cutoff. Generation used
`--write` on the producer. The full generation and terminal check
completed. The following commands replay against retained data.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_multiple_run.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_projection_multiple_verify.py

An early run was interrupted to correct a bookkeeping assertion
that expected q=10 for m=1, impossible because s≥3. A preliminary
terminal check started before the certificate existed and was rerun
after generation. Exploratory counts from a slower gap search were
discarded. No incomplete or exploratory output is used above.
