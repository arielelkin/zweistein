# Unequal three-angle pentagons and whole-edge witnesses

18 December 2026. **Verdict valid**, including the extension in the
[proof](../lemmas/three-angle-whole.md). For different inventories using
three angles in total and neither pentagon tiling alone, any whole-edge
witness implies a doubly periodic alternative. When no half-fan is
arithmetically possible, this applies to any witness.

## Continuous scope and incidence

I checked the possibility of escaping the angular list through a singular
system, a vanishing tile frequency, or degenerate hull intersection. Count
2h minus the number of corners at a vertex of genuine angle sum hπ.
This sums to N+O(R) on a large square, and is positive only for a full
triple. The independent sum-five inventory rows determine equations with
right side 3. A linear combination yielding right side 2 has coefficient
sum 2/3 and row sum 10/3, impossible for the triple. Thus the rational
enumeration covers arbitrary real angles. If a species could be missing
on unbounded disks, local compactness would yield a singleton. Hitting
every fixed-radius disk forces a positive lower density by choosing
centers spaced more than twice that radius plus maximum diameter apart.
Consequently the weighted normalized incidence limit really is interior
to the species segment. Doubling a half-fan and giving it half weight
in the mass-two convention preserves its contribution. In the no-fan
branch a non-whole contact would force a side ending in another's
interior, hence an excluded fan by local coverage.

## Independent finite replay

Run the [independent verifier](three_angle_whole_check.py) with assertions
in the locked environment. It imports no search routines. It reads both
map certificates and finishes without a solver timeout, random choices or
a node cutoff.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three_angle_whole_check.py
```

* Exact matrix inversion over all distinct pairs of nonnegative sum-five
  inventories covering the alphabet and every sum-three row, followed by
  rational polyhedron intersection, gives 111 and then 23 records.
  The center of a nonempty intersection equals a species endpoint only
  for a singleton there. All permutations modulo the dihedral action,
  excluding adjacent supplements, give 26 word pairs. Direct tests of
  mass one give eight with formal fans.
* I used Sage set partitions of ten labeled slots, checking 115975
  distinct possibilities. This includes every accidental equality,
  repeated side and symmetry. The independent states are ordered
  consecutive side slots. Across a shared ray the tiles exchange
  order, and each other incident side is replaced by the neighbor of
  the common slot in the opposite direction. This works also at index
  wraparound and for opposite hands. A recursive walk test subtracts
  the first sector's mass and records all possible end sectors.
  Restrict to exact closed walks of mass two and repeatedly require
  support at the opposite endpoint. I delayed corner coverage tests
  until stabilization. Each actual adjacency has a supporting walk at
  both endpoints throughout. Selecting the finest remaining partition
  then clearing all its coarsenings covers every surviving metric.
* For every root without a certificate key the four rows over the
  cyclotomic field have full column rank directly, using a heading
  offset by the exterior turn at the initial corner. This independently
  checks every modular rejection. For a map the verifier checks the
  signed side lists and involution and merges opposite edge endpoints.
  The corner links are finite connected graphs of degree two in each
  merged class, so checking total mass two per class suffices. This
  allows repeated incidences. Reversed boundary gluing gives an oriented
  compact flat surface, hence a plane universal cover with a lattice of
  translations on each component. Extra equalities preserve the gluing
  and never invalidate a rank or separation obstruction.

| Formal fan | Roots | Full rank | Faces 2 / 4 / 6 / 8 | Separation | Tip count |
| --- | ---: | ---: | --- | ---: | ---: |
| No | 473 | 187 | 12 / 170 / 0 / 104 | 0 | 0 |
| Yes | 1392 | 1093 | 18 / 154 / 12 / 70 | 4 | 41 |

## Attempts to evade the remaining rejections

The verifier obtains strict separating projections for all four cases
directly by testing multiples of 36° with algebraic real arithmetic.
For the 41 other null entries it confirms the angle words and inclusion
of both flanks in the at-most-two Q classes. Subtraction of a constant
length in Q forces regularity by the subset argument in the proof.
Both flanks therefore have length B. The projections of P give equal
tip sides A with A larger than B and C, even if B=C.

Counting in units of 18°, a full star with a 126° sector has exactly
two such sectors and the balance is one Q or three tips. Without such
a sector a Q cannot meet a tip, and Q alone cannot fill the star.
In a three-tip star each outer sector needs a short-side neighbor and
thus the two outers must be consecutive. Central sectors cannot occur
there. Hence each central corner has exactly one incident side against
Q, yielding precisely the two types in the proof. Type II outer corners
already contact Q across their flanks, so the adjacent long edges match
outer to outer and tip to tip. The two end tips of each three-tip run
must therefore be type I. The two outer incidences of every type I tile
both lie in these stars. Writing S and I for star and tile counts gives
2S=2I+O(R) and 2S≤I+O(R), forcing I=O(R).
If all five Q edges abut type II, the endpoints of every such flank
are of opposite kinds, whereas each Q vertex requires matching kinds
because A differs from C. This is impossible around the odd cycle,
regardless of reflections. A type I tile accounts for at most one Q
side, contradicting positive Q density.

No defect or repair. The eight formal-fan pairs still require a separate
argument when only witnesses with partial contacts exist. Conditional
maps do not certify new specific geometries.
