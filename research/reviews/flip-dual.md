# Independent review of the partially triangulated Penrose dual

19 December 2026. **Verdict valid** for the [finite degree test and
conditional geometric obstruction](../lemmas/flip-dual.md). I found no
defect requiring repair.

## Claim and hypotheses

On the specified 430 rhombi keep all old edges and independently choose
at most one diagonal per face. Require every complete fan to have final
degree 5 or a common integer n greater than 5. Precisely 7 and 8 work,
both require omissions, and both force the stated meetings and variation
in the number of four-tile corners within each species. For the geometric
claims each complete fan becomes one genuine convex polygon, its sides
correspond to the final incident edges, and **all** its corner meetings
are realized with the indicated valences, including those near the patch
boundary. All copies of each degree are congruent, allowing reflection.
Under these hypotheses aperiodicity requires at least three angle values
on one polygon and, for n = 8, an acute angle somewhere.

## Attempts to invalidate the incidence test

* **Missing or incomplete fans.** I reused the exact rhomb coordinates,
  checked the source seam and outer boundary audit including discarded
  triangles, and computed corner angles from dot products of the unit
  side vectors in the tenth cyclotomic field. A sum of ten units of π/5
  selects a complete star. This recovers 215, 35, 101, 10 and 25 stars
  of degrees 3 through 7, and 330 rhombi with all four stars complete.
  No boundary species are fixed. Degree 7 cannot drop to 6. Degree 6
  must become Q but cannot exceed 12.
* **Swapped diagonal or omitted triangle.** I expanded each stored digit
  into the actual one or two regions of the rhombus and counted region
  incidences at vertices. This gives 274 P and 112 Q with 75 omissions
  for n = 7 and 349 P and 37 Q with 139 omissions for n = 8. Among the
  330 fully tested rhombi the unordered meeting counts are below. As a
  check, triangles plus twice the quadrangles total 660 in both cases.

  | n | PPP | PPQ | PQQ | QQQ | PPPP | PPPQ | PPQQ | PQQQ | QQQQ |
  |---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
  | 7 | 63 | 322 | 138 | 19 | 0 | 47 | 12 | 0 | 0 |
  | 8 | 241 | 173 | 8 | 0 | 64 | 55 | 0 | 0 | 0 |

* **Spurious refutation.** The original table checker only removes a
  value when no supported row remains or its probe yields a contradiction.
  Every actual solution survives each removal. Recursive refutation takes
  all remaining values of the branch variable. I also used Z3 with two
  mutually exclusive diagonal bits per rhombus and one Q bit per complete
  star. Conditional cardinalities impose exactly the required number of
  diagonals ending there. The unrestricted test fails for n = 9 through
  12. For n = 7 and 8, forbidding each listed positive meeting separately
  on the 330 rhombi fails. Limiting every P to at most n − 6 unsplit
  incident rhombi fails. Requiring every Q to have the same count fails
  separately for every integer from 0 to 12 − n, the maximum possible
  on a degree-six star. No quotient by symmetry was used.
* **Changing corner labels or using both hands.** A degree-three source
  star becomes a P with at most one quadruple. The forced larger count on
  another P rules out full triangulation and gives variation. For either
  species, if every indexed corner had constant valence across copies,
  the sum of its quadruple indicators would be constant too. This argument
  works even if a polygon symmetry permits different indexings.

## Attempts to evade the angle obstruction

For a pentagon or heptagon with two angle values and a homogeneous triple
the determinant of the polygon and triple equations is 3k − ad, with
1 ≤ k < d and 0 ≤ a ≤ 3. It cannot vanish because d is coprime to 3.
Cramer's rule supplies a common denominator at most 3d. I enumerated all
such denominators, both ordered values in increasing order allowing
equality, all multiplicities and all four triple splits. On a two-value
pentagon an unequal supplementary pair must occur adjacently at a change
of value. Three right angles force two adjacent by the independence
number of a five-cycle. These tests recover the four stated pentagon
multisets. The [singleton escape](../lemmas/pentagrid-pentagon-angular-reduction.md#the-adjacent-supplementary-escape)
applies because a half-turn across that side straightens both seam
endpoints, yielding a centrally symmetric convex hexagon. Translating
copies of that hexagon retains a periodic dissection using only P.

For the octagon I used the PPQ meeting to fix one value and checked all
seven possible multiplicities against the polygon sum, including the
equal-value case. Allowing independent repetition of either angle in
each required meeting leaves no heptagon pair and exactly the octagon
pair stated in the lemma. Its angles are all at least π/2, so every
quadruple uses four right angles. Some P must supply three of them and
has only two. More generally three such corners force the singleton
escape, establishing the acute-angle necessity for n = 8.

## Replay and remaining uncertainty

The [independent checker](flip-dual.py) shares the source geometry and
the two retained words. It uses neither the original fan traversal nor
the table search. The Z3 cross-check has no retained solver proof log.
The solver-free table checker passed independently, and the optional
generator reproduced the [digits](../certificates/flip-dual.txt) exactly.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/flip-dual.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/flip-dual.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/flip-dual-find.py
```

The degree witnesses establish no metric realization or plane extension.
More angle values, changes to the old source edges, and tilings outside
this whole-edge dual construction remain open under this argument.
