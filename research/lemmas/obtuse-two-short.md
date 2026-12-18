# Seven two-length palettes with no obtuse pentagon–heptagon tiling

18 December 2026. **Finite computation. [Independent project review](../reviews/obtuse-two-short-independent.md) passed.**

Let P and Q be convex pentagon and heptagon prototypes with every angle strictly between 90° and 180°. Exactly two numerical side lengths occur in their union. Suppose that after naming those lengths 0 and 1, and independently choosing cyclic starting positions and traversals, the lengths read as any row below. Then these shapes do not tile the plane, with arbitrary contacts and reflections allowed and without requiring both species in advance.

| P | Q | Raw pairs of mixed crowns | Search visits |
|---|---|---:|---:|
| 00101 | 0010101 | 0 | 0 |
| 00001 | 1111111 | 143,360 | 3,238 |
| 00101 | 0101011 | 2,293,760 | 9,731 |
| 00000 | 0111111 | 6,246,400 | 45,775 |
| 00101 | 1111111 | 66,060,288 | 1,381 |
| 00000 | 0101111 | 97,648,640 | 15,982 |
| 00000 | 0110111 | 104,857,600 | 88,475 |

The [unrestricted contact argument](unrestricted-obtuse.md) gives whole sides and trivalent vertices by the strict angles. The polygon sums and corner counts in expanding squares give equal species counts up to boundary error, hence both species and a mixed seam. A crown specifies a neighbor's species, side and sign of relative traversal on each host side. Consecutive neighbors must expose equal lengths on their common side at the host vertex. Thus a mixed crown on each species is necessary. A zero raw count for one species already excludes tiling.

The [script](../searches/obtuse_two_short.py) enumerates all binary words of lengths 5 and 7 with both labels present and at least one label shared, modulo independent dihedral actions and simultaneous renaming. Among the resulting 70 palettes it selects all with product of raw mixed crown counts at most 105,000,000. This gives the seven rows above, accounting for 277,250,048 raw pairs. The counts are computed by cyclic composition of the possible neighbors with equal exposed lengths, keeping track of whether any mixed side occurred.

The nonzero cases are exhausted by the [three-length incidence algorithm](obtuse-three.md) and its [four-length angular recursion](obtuse-four.md), whose combinatorial rules make no lower bound assumption on the number of lengths. In this application no special three-length closures or periodic quotient searches are reached. Here are the proof steps.

1. Enumerate signed vertex stars consisting of the three native corner indices and hands up to cyclic order and simultaneous reflection. Require the three length matches. Each sector determines a transition between two records on the preceding and following native sides. Remove a star if any such record at one endpoint has no possible matching record on the same host side at its other endpoint. Iterate. An actual tiling supplies such support.
2. Maintain available stars V and selected stars S. Any hypothetical tiling covered by the branch has a set of occurring stars T satisfying S ⊆ T ⊆ V. Its equations in the unknowns xᵢ = (angleᵢ−90°)/90° include the polygon sums 1,3 and the equations that the three entries of each selected star sum to 1. At all times xᵢ lies strictly between 0 and 1. Primitive integer row reduction rejects any nonzero equation whose right side is at or outside the range between the sum of its negative coefficients and the sum of its positive coefficients.
3. Require coverage of each corner, a mixed star, and opposite endpoint support for each selected incidence. For one unsatisfied requirement branch on every available star meeting it. Each child selects its star and adds the associated equation. After a child remove that star from later siblings. Thus the earliest meeting star in T supplies a branch. If a candidate equation is impossible remove all stars with that equation. Additional applications of this pruning and endpoint deletion are allowed, checking that the selected stars survive.
4. When all requirements are covered or 12 stars are selected, drop the requirement to realize S while retaining its equations. Continue the angular recursion on V. Group stars with proportional nonzero equation residuals modulo the current equations. A zero residual is implied. Eliminate impossible stars and unsupported endpoints. Require all corner indices and some mixed star. When some requirement lacks any implied available star, branch over all nonzero groups meeting that requirement and drop each processed group in its later siblings. Otherwise test just the available implied stars for endpoint support and complete cyclic crowns with reciprocal support. The test across a side with sign s on neighbor side j sends the records (t,k,d) on the host's adjacent slots at displacement δ = ±1 to (t,k−δd,−sd) on neighbor side j+δs. This records the same third tile at that endpoint. Indices wrap within the corresponding polygon. Repeated deletion cannot eliminate any crown in an actual tiling. If this test fails a tiling would use some extra nonimplied equation, so branch over every remaining nonzero group. Each such child strictly increases angular rank.

The script would raise an error at **any** surviving set of supported implied crowns. It completes all 164,582 search visits without reaching one. No numeric angle grid, assumed chirality or period bound is used. The result leaves 63 other shared-label two-length palettes untreated by this computation. The [regular-pentagon result](regular-multiple.md) addresses a different restriction on the geometry.

Reproduce the [counters](../certificates/obtuse-two-short.json) in the repository lock for Linux x86-64 with Python and Sage, assertions enabled, no solver, seed or time cutoff in this domain.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/obtuse_two_short.py

Earlier cost probes of 00101/0010111 and 00101/0011011 were interrupted or timed out outside the stated domain. No exclusion or existence inference rests on these probes.
