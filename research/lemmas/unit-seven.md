# Common side length with a seven-row extreme support

18 December 2026. **Proof with finite computation. [Independent project review](../reviews/unit-seven-independent.md) passed.** No literature priority asserted.

## Statement

Let an equilateral strictly obtuse pentagon P and equilateral strictly obtuse heptagon Q have the same side length. Suppose a tiling has a limiting positive star inventory of rank seven, and some extreme support of its frequency polytope has seven rows. Then these shapes admit a lattice tiling with four or eight face orbits. Arbitrary contacts and reflections are allowed. The positive inventory may have more than seven rows. The conclusion is existence of a periodic alternative, with no restriction on the original tiling.

Use the definitions and boundary proof in [unit-star-rank](unit-star-rank.md). Native corners 0 through 4 belong to P and 5 through b to Q, in hexadecimal. Each star is a sorted multiset of three labels, identified with its multiplicity vector in twelve coordinates. Each inventory consists of all stars with positive limiting frequencies in a common subsequence of expanding windows. Dividing by the number of P copies gives a positive combination of these vectors equal to the all-ones vector, since species counts are asymptotically equal and all interior contacts are whole sides with three incident corners. The frequency polytope comprises all nonnegative combinations on that inventory with this same target. This proof uses neither the rank-six conclusion nor its repaired pentagon test.

An extreme point must have linearly independent support, since dependence allows perturbation in both directions. The seven hypothesized rows therefore span the positive inventory. Every triple in their rational span has angle sum 360°, by applying each row to the angle deviations from 120°. I call all such triples allowed, even if they do not occur. Every required row, meaning one of the seven, occurs with positive limiting frequency in the original tiling.

## Exact support enumeration

A native label occurring just once in an extreme support forces its row weight to be one. The row is then a triple of distinct labels absent everywhere else. Remove all such isolated triples. If r rows remain they use k=3r−9 labels, each at least twice, implying 2k≤3r. The only possible (r,k) are (4,3), (5,6), (6,9). The first is impossible by rank, but included in the computation.

The [enumerator](../searches/unit_seven.py) works on the transpose incidence data. A column is the sorted multiset of indices of the rows containing a given label, with multiplicity. Give each row initial capacity three. Write the columns in lexicographic order, choosing at each step a column whose minimum is the first row with remaining capacity. This is necessary because all remaining incidences of this first row precede columns omitting it. Each column has size at least two and leaves room for at least two entries in every remaining column. Repeated columns are permitted. Test capacity at each step and retain all complete lists. Relabel rows by every permutation and reorder columns after each such action. Mark this entire orbit seen, using its first generated member. This does not yet identify native slots.

Reject systems of dependent rows or lacking a strictly positive rational solution to the frequency equations. Full row rank makes any solution unique and rational. For each surviving form, every row permutation preserving the column multiset induces permutations on columns. Try every bijection between equal columns when computing these permutations. Each resulting permutation preserves the rows as a set. Choose the residual slots and the isolated triples up to the two dihedral actions as in the [placement audit](../reviews/rank-regular-independent.md). Assign the chosen slots in increasing order to residual columns. For each new slot use the least column in each orbit of the subgroup fixing all previously assigned columns. The subgroup acts on the remaining choices without changing earlier assignments or the resulting unordered star system. The check confirms the number of assignments times the original column group order equals k! for every form.

| r | k | Column lists | Row orbits | Positive independent forms | Placements | After angle tests | Unsigned endpoints | Signed endpoints |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | 3 | 1,173 | 86 | 0 | 0 | 0 | 0 | 0 |
| 5 | 6 | 38,358 | 485 | 38 | 1,786,200 | 1,011,420 | 0 | 0 |
| 6 | 9 | 4,720 | 31 | 19 | 10,602,900 | 4,967,136 | 1,692 | 954 |

These are search counts and include duplicates. The original raw placement count before independence and positivity was 33,858,108. The [certificate](../certificates/unit-seven.json) saves the complete list passing signed endpoints.

## Angle and contact tests

For each abstract system compute all allowed triples by testing the 364 multiplicity vectors against a basis of the rational right kernel. The enumerator also checks equality with the faster span routine. In units x=(angle−90°)/90°, every implied triple sums to one and the P labels together sum to one. No three distinct P labels can be such a triple. Adjoin the P equation to the seven equations by exact elimination and check each new nonzero equation on the open unit cube. Its right hand side must lie strictly between the sum of negative coefficients and the sum of positive coefficients. Skip identically zero equations. These tests are cached by the set of P slots.

Try every signed sector arrangement of each allowed triple. Up to reflection and cyclic order, the labels can be sorted, even with repetitions. Each sector independently chooses which of its two native neighbors is reached on the ray shared with the next sector. A ray records the two native corners and the signs of the steps along that ray. The opposite endpoint advances each index by its sign and reverses the sign. First require each required triple to admit three rays with opposite endpoints available ignoring the signs at those endpoints. Then delete signed arrangements lacking any opposite ray to stability. Every required row must still have some arrangement. Indeed along a further subsequence refining counts by signed neighborhoods, every positive occurrence type has positive supporting occurrences across its edges. A bounded neighborhood of a zero-frequency pattern also has zero frequency, by bounded degree. This argument applies to every fixed depth of deletion.

## Verification after endpoints

The [closure checker](../searches/unit_seven_shape.py) starts afresh from **all 954** signed survivors. Extra pruning used in the producer to find quotient records is immaterial. The checker verifies each record with [oriented incidence routines](../reviews/obtuse_four_oriented.py), whose signs, base64 pairing encoding and crown representation are [documented here](../reviews/obtuse-four-independent.md). Each record has equally many P and Q faces in the indicated hands, a connected face graph, fixed-point-free side pairing reversing positive boundary traversals, and triangular vertex links. Its stars must all be allowed to cover a case. Thus all sides match and each vertex angle sum is 360°. Gluing gives a compact connected oriented flat surface. Its complete simply connected flat universal cover develops isometrically onto the plane. The deck motions act freely and preserve orientation, so are translations and form a lattice by compactness.

* 816 placements are covered by a four-face record and 94 further placements by an eight-face record. This counts no minima or distinct realized shapes.
* 28 further placements fail a crown test. For each oriented corner let the incoming and outgoing side mates be the two neighbor records in its sector. Compose them cyclically around the tile to get a crown. For a side p with preceding, central and following mates j,k,l the opposite crown must show the record (k,next(l),p,prev(j)). These are oriented side indices along each face, so the two neighboring mates are read at their other incident sides when viewed from the opposite face. Delete crowns missing a reciprocal record to stability. At least one required triple involving P is absent from every remaining P crown in each case. This excludes the tiling by the positive-neighborhood argument above.
* The remaining 16 placements have formal sixteen-face gluings, but cannot come from actual equal-side polygons. They reduce under the two dihedral actions to the following four lists of **all** implied triples. The shape check below applies without any assumption beyond these equations, the polygon turns and common side lengths.

| Implied triples | Polytope nodes | P exclusions | Q exclusions |
|---|---:|---:|---:|
| 015 036 16b 189 247 388 5ab 99a | 3 | 0 | 2 |
| 005 118 237 299 35a 46b 78a | 29 | 6 | 9 |
| 015 07a 188 189 199 256 28a 29a 34b 678 679 | 19 | 4 | 6 |
| 005 015 026 049 115 126 149 29a 378 46b 5ab | 141 | 20 | 51 |

## Rational rejection of shape closure

Use the closed box of turns y=(180°−angle)/90° in [0,1]. Each star sums to two in these coordinates and the five pentagon turns sum to four. Intersect these linear constraints exactly. For each polygon take successive prefix sums of its turns and subtract their mean, giving linear forms h_j. A common rotation has been removed. The necessary unit-side closure equation is

    Σ exp(i π h_j / 2) = 0.

Write q=355/113 and bound |π−q| by ε using π=16 arctan(1/5)−4 arctan(1/239) and the first ten alternating terms with the next term bounding the error. This identity follows by the tangent addition law, since tan(4 arctan(1/5))=120/119 and subtracting arctan(1/239) gives tangent one in the first quadrant.

On a tested polytope let m_j be the midpoint of the vertex range of q h_j/2 and put d_j=q h_j/2−m_j. Approximate each exponential by (c_j+i s_j)(1+i d_j) where c_j,s_j are Taylor polynomials of degree at most 24 for cosine and sine at zero evaluated at m_j. In either real coordinate the total error is bounded by

    Σ [ ε |h_j|/2 + d_j²/2 + |m_j|^25 (1+|d_j|)/25! ].

The first term follows by the unit derivative bound, the second by the second derivative bound on the exponential, the third by Taylor's remainder separately in each coordinate. The approximate sum is affine and the error bound convex. If a signed coordinate exceeds that bound strictly at every vertex, the same holds throughout the convex hull, excluding closure. All these inequalities use rationals.

If neither polygon is excluded, cut the polytope at the midpoint of its widest native coordinate range. Each child's vertices are inherited vertices and intersections of cut edges with the slicing plane, since a new vertex must lie on an old face of dimension one. Include both sides of the cut. The four complete trees have 192 nodes and 98 excluded leaves. The depth guard at 60 would fail an assertion on any unresolved leaf. None was reached. This rules out the four implied systems even in the closed box.

## Replay, evidence and limits

Run in the locked Linux x86-64 environment, Python and Sage, assertions enabled, one process, no random seed or global timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_seven.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/unit_seven_shape.py

Both computations completed. The producer uses the existing bounded side-pairing search only to supply positive records, retaining 26 four-face, 19 eight-face and 16 sixteen-face records. An early development run stopped because the older small quotient reader capped records at eight. The oriented verifier handles the full range. Numerical closure scouting and development timing probes were discarded. No claim depends on those runs, nonexistence of a bounded quotient or decimal plots. No new actual plane tiling is verified here.

The [subsequent rank-seven argument](unit-planes.md) handles maximal extreme supports of size below seven. The following observations motivated that extension. For size six, an additional star defining the seventh dimension must have another star opposite it modulo the six-row span. Indeed projecting the positive frequency relation to the quotient by that span gives zero, and all nonzero projections lie on one line. Generate lines by grouping proportional nonzero residuals and retain only lines with both signs, testing that at least one star of each sign survives support pruning. The same transposed-column generator can supply the six-row bases using (r,k)=(3,3),(4,6). For maximal sizes five and four, the projected space is larger and the line condition alone does not apply.
