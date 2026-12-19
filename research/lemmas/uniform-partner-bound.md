# A uniform side bound from rounding angles upwards at stars

18 December 2026. [Independent review](../reviews/uniform-partner-bound.md) passed. No novelty claim.

**Theorem.** For each fixed r there is a computable integer N(r) with the following property. Let P be any convex r-gon and Q any convex n-gon, counting genuine corners. If they tile the plane and P cannot tile alone, then n ≤ N(r). Arbitrary reflections, flat incidences, and real angles are allowed. In particular there is an absolute computable upper bound for **both** side counts of any aperiodic pair by the reviewed [side-count](side-count-and-monohedral-obstructions.md) and [hexagon limit](hexagon-limit-and-periodicity.md) results, importing also [Rao's monohedral pentagon classification](https://arxiv.org/pdf/1708.00274), Section 4 and Table 2, as in [the source audit](pentagrid-pentagon-monohedral-filter.md). Only this corollary concerning both side counts uses the external pentagon result, namely that a pentagon tiling alone admits a periodic tiling. This does not classify the bounded-side possibilities.

## One-sided rounding

Measure angles in units of π. There is a finite computable list of rational vectors u in (0,1)^r of sum r−2 such that for every p in the same open slice at least one u satisfies, for all nonnegative integer vectors y,

- y·p ≥ 1 implies y·u ≥ 1,
- y·p ≥ 2 implies y·u ≥ 2,
- y·p > 1 implies y·u > 1.

Construct a tree starting at the slice. Every node has a feasible cell defined by the slice and finitely many of the displayed right-hand inequalities. Pick a rational point u in it by maximizing a common slack on strict inequalities (including the open box), then taking the lexicographically least maximizer. The bounded closed rational polytope with slack between zero and one has a positive maximum precisely for a feasible node. For each of the three inequality forms and each y failing it at u, branch by adding the failed inequality if the resulting cell is feasible. This has finite degree since a failure requires sum y_i ≤ 2/min u_i. Along any infinite branch one inequality form occurs infinitely often. Among its vectors two occur in order y ≤ z coordinatewise. Indeed an infinite sequence of nonnegative integers has an infinite nondecreasing subsequence by repeating a value or extracting increasing values, and one can iterate this r times. At the later node the earlier y inequality already implies the z inequality by positivity, contradicting failure. Hence the tree is finite, since indefinitely many descendants would let us select a child with the same property repeatedly. Following failures required by p keeps p feasible and therefore ends at a suitable u.

Let D be the largest common denominator of any one such list point (in lowest simultaneous terms). The tree is an algorithm defining a constant, with no assertion of practical runtime. The inequalities deliberately allow exact 1 or 2 sums to increase. Requiring equality preservation for all multiplicities would fail for a coordinate tending to zero through reciprocals.

## Charging exterior angles

Take p to be the native angles of P and u as above. At each geometric vertex (any native corner location) write y for indexed P-corner multiplicities, k for Q-corner count, f for the number of flat sectors from either tile. Convexity, local finiteness by area packing, and sector coverage give f in {0,1} and

    y·p + k + f − 2 = sum of Q exterior angles at this vertex.

Replace p by u on the left and call the result c. If k=0 then c≥0 by the weak inequalities. If k=1 and f=0 then y·p>1 and c≥1/D. If k+f=2 and k>0 then y is nonzero by strict positivity of the actual exterior sum, giving c≥1/D. If k+f≥3 then c≥k/3. Since D≥2, in all cases c≥k/(2D).

Sum over vertices in a square of side R. Let q count Q tiles with centroid in the square. For either species every indexed native corner count differs from the corresponding centroid count by O(R) via a bounded-width boundary strip and area packing, with constants allowed to depend on the pair. Thus replacing p by u changes the sum by O(R), since their sums agree. Actual Q exterior angles sum to 2 per tile. It follows that

    n q/(2D) ≤ 2 q + O(R).

By [uniform density](two-type-uniform-density.md), q is Ω(R²) since P alone cannot tile. This proves N(r)=4D suffices. The same proof applies whenever some tiling has positive upper area frequency of Q along large squares.

## Scope

No assumption on relative tile size, minimum angle across the family, or uniform lower bound for Q density across pairs is used. Even arbitrarily high valence at exceptional stars is covered. For a given P any rational u meeting the one-sided conditions suffices and can be verified by finite tests up to sum y_i ≤ 2/min u_i. Sharpening N(5) and eliminating the surviving geometries are separate problems.
