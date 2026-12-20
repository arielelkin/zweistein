# A partner of a pentagon has at most 78 sides if it is unavoidable

**Theorem.** Suppose a convex pentagon P and a convex n-gon Q tile the
plane and P cannot tile alone. Then **n ≤ 78**. Count genuine corners and
allow reflections and partial contacts. More generally the bound holds
if some witness has positive upper area frequency of Q along growing
squares. No lower bound on angles or relative tile area is assumed.

**Status.** Computer-assisted proof. [Independent
hostile review](../reviews/partner-bound.md) passed. No priority claim. As in the
[uniform partner bound](uniform-partner-bound.md), the application to
an aperiodic pair with P a pentagon uses the imported assertion that an
individually tiling convex pentagon admits a periodic tiling. See the
[source audit](pentagrid-pentagon-monohedral-filter.md) for this dependency.
The theorem above needs no classification. It leaves all smaller side
counts undecided.

## A test at each vertex

Use units of π and put L = 39. Label the P angles with multiplicity,
writing p for the vector. Give each index a real weight w_i, with sum
3L. At a geometric vertex let y count P indices, k count native Q
corners, and f count flat sectors. Local finiteness follows by area
packing. The vertex is a native corner of some tile, so f ≤ 1.
On each incident ray between two sectors we may also add a score.
We require the scores at opposite ends of each elementary contact
segment to sum to at most zero. We seek

    y·w + L(k + f − 2) + sum of ray scores ≥ k.                   (1)

The first two terms with w = Lp sum exactly L times the exterior
angles of the Q corners at that vertex. Sum over a square of side R.
All indexed P counts are the number of P centroids there up to O(R)
by packing in a bounded-width strip. Thus replacing Lp by w incurs
only O(R) error. Segment lengths and scores are bounded for the fixed
pair, so the sum of ray scores is at most O(R) by endpoint cancellation
and the same strip estimate. With q the Q centroid count this gives

    n q ≤ 2L q + O(R).

Use a sequence with q ≥ c R² for fixed c > 0, guaranteed when Q is
unavoidable by [uniform occurrence](two-type-uniform-density.md).
Hence n ≤ 78.

## Covering the pentagon angle space

First use zero scores, looking for w = Lu, where u has sum 3 and
minimum at least 2/L. It suffices that for every nonnegative integer
vector y we have

    y·p = s  implies  y·u ≥ s             for s = 1, 2,
    y·p > 1  implies  y·u ≥ 1 + 1/L.                            (2)

The two lines handle respectively k = 0 and k = 1, f = 0. If k + f = 2,
the P count is positive since the Q exterior sum is positive, so
the minimum weight suffices. For k + f ≥ 3 the constant term suffices.

Here is the finite cover algorithm in
[partner-bound-stars.py](../searches/partner-bound-stars.py).
An important economy is to branch on *equalities* for the first line
of (2). Every such step reduces dimension. There is no need to branch
on arbitrary sums above 2.

* Sort p increasingly, allowing ties. Start with the closed polytope
  0 ≤ p₀ ≤ ... ≤ p₄ ≤ 1 of sum 3. Keep p₀ > 0 and p₄ < 1 on a separate
  list of strict constraints. Its seven vertices are given by ROOT.
  Indeed, vertices have at most one distinct intermediate value between
  0 and 1, since two blocks could otherwise be varied preserving sum.
  Enumerating leading zeros and trailing ones gives precisely that list.
* Each node represents a closed polytope with a list of strict
  constraints whose weak forms hold throughout. The node is nonempty
  precisely when every strict constraint holds strictly at some
  vertex, by averaging. To select a trial u, cut the closed polytope
  further by y·u ≥ 1 + 1/L for every strict branch y·p > 1 so far.
  Choose a vertex maximizing u₀, breaking ties as in the script. If
  unavailable or u₀ < 2/L, save the original node as exceptional.
  The computation checks every such node is a single point.
* For s = 1 enumerate y with y·u < 1 + 1/L. Branch on y·p > 1,
  cutting by the weak version and recording strictness. If y·u < 1,
  also branch on y·p = 1. For s = 2 enumerate y with y·u < 2 and
  branch on y·p = 2. In each case discard empty children and skip
  sums of multiplicities ≤ s, since p_i < 1. The enumeration is by
  successive subtraction of positive integer numerators under the
  strict budget, at most 2 times the common denominator. In particular
  all tested multiplicity sums are below L.
* Every actual p at the node either satisfies (2) for this u or is
  included in a child. A strict branch adds a previously unrecorded
  strict row. An equality branch cuts dimension because u lies in
  the closed polytope and violates that equality. This also justifies
  caching by the closed vertex set and the strict rows, without
  dependence on the history or on a preferred trial at a prior visit.
* The section routine cuts a polytope by one plane or closed halfspace.
  Besides retained vertices the new vertices are intersections with
  crossing edges. Indeed a point internal to a face of dimension at
  least two cannot be a new vertex since a line in that face through
  the point is parallel to the cutting plane. Two distinct vertices
  form an edge exactly when no third vertex lies on every defining
  wall common to both. The common walls define the minimal face
  containing their midpoint, since all other inequalities are strict
  there. This is the bit-mask test in the script. Points use five
  integer numerators and a common positive denominator, with edge
  intersections computed by linear combination in these homogeneous
  coordinates.

There are 14,894 distinct nodes, greatest first-visit depth 11. The
eight exceptional points (last column gives denominator) are

    8  26 34 38 47  51
    11 26 28 29 32  42
    12 26 34 39 42  51
    12 28 30 31 34  45
    14 32 34 35 38  51
    16 26 34 38 39  51
    18 22 24 27 44  45
    18 40 42 43 46  63

These are exceptions to this trial selection procedure. No existence
of tilings for these angles is assumed.

## Charging rays for the eight exceptions

For each of the twelve cyclic orders up to reversal per point, index
P by positions i = 0,...,4 in that order. On a ray incident to a P
corner at i, use code 5i + j where j is the adjacent index at the
other end of the **native** side in that direction. On a ray incident
to a Q corner use code 30. A ray with two native sectors gets a score
φ(a,b) symmetric in their codes, with absolute value at most M and
antisymmetric under simultaneously reversing both codes (interchange
i and j, fix 30). Thus Q-Q scores vanish. On either ray of a flat
sector use score −M instead. Across an elementary segment with native
sectors at both ends, both codes reverse, so the scores cancel.
Otherwise at least one score is −M, giving the required nonpositive
sum even on a subdivided side.

The [certificate](../certificates/partner-bound-rays.jsonl) gives
M ≥ 0, five weights w, and φ for every order. It has 96 lines of
JSON, each with a sorted point, its order, and a triple giving the
positive common scale, scaled [M,w₀,...,w₄] and scaled nonzero entries
[a,b,value] for a ≤ b. The checker verifies the symmetries and

    sum w_i = 3L,   min w_i ≥ 3M + 2,   2M ≤ L − 3.

For k + f = 2 there are r ≥ 1 P corners. There are r + 2 ≤ 3r rays,
so their scores plus P weights contribute at least 2r ≥ k. When
k + f ≥ 3, at most 2r + 2 rays can have nonzero scores by counting P
and flat incidences. Thus the left side of (1) is at least
L(k + f − 2) − 2M ≥ k.

The remaining cases are checked by integer walks. For each nonempty
ordered word of P sectors in both possible hands independently, its
cost is the sum of the weights and the scores of internal rays.
The left and right exposed codes are a,b. We check the following
requirements by total native angle h in units of π.

| h | additional sectors | required lower bound on cost |
|---|---|---|
| 2 | none | 2L − φ(a,b) |
| 1 | one flat | L + 2M |
| 1 < h < 2 | one Q corner | L + 1 − φ(a,30) − φ(b,30) |

These are exactly (1) for the remaining possibilities. In the first
case cut the cyclic word at any ray. For each total angle in integer
numerator units and pair of exposed codes we need only the least cost.
Appending a sector uses just its weight and the score joining it to
the right exposed code. Every step strictly increases the total
angle, so induction in increasing totals proves the integer checker
covers all words through 2π.

## Replay

From the repository root in the pinned arisearch environment, with
assertions enabled, run

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/partner-bound-check.py
```

The [checker](../searches/partner-bound-check.py) runs the full
angle-space cover and checks all 96 ray tables using standard Python
integer and rational arithmetic. The cover itself is a direct proof
computation, without an independent implementation here. The checker
of the ray tables is independent of the optional
[Z3 witness generator](../searches/partner-bound-rays.py). To regenerate
a set of tables, run

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/partner-bound-rays.py > research/certificates/partner-bound-rays.jsonl
```

Run the checker again on regenerated tables. No solver infeasibility
decision is used. Both runs completed in the locked environment with
no random sampling, seed selection or search cutoff. Earlier trial
budgets and small-angle truncation experiments are discarded.
