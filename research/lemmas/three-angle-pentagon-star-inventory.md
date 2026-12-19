# Finite angular reduction for three-angle pentagon pairs

18 December 2026. **Proved internally.** Independent review requested. No novelty claim.

Let two genuine convex pentagons have exactly three distinct interior angle values in their union. In units of π, order the values as (0<x_1<x_2<x_3<1). Let (c,e) be their respective angle multiplicity vectors. Tileability and periodicity always allow arbitrary contacts, reflections, and omission of either species.

* For (c\ne e), tileability requires one of 95 explicit rational triples. The largest denominator of an individual angle is 48.
* For (c=e), there are 31 explicit entries consisting of an inventory and a rational open line segment. Outside five explicit rational triples, whenever a pair on such a segment admits a tiling, it admits one using only star equations persistent along the segment. If a pair admits a period, it admits a doubly periodic witness using only those equations. An angular incidence test leaves 11 of the 31 entries for tilings with persistent stars.

These are angular restrictions. They leave the side length conditions, existence, and periodicity of the surviving geometries open.

## A full triple is mandatory

A geometric vertex is a location of at least one native corner. Its incident genuine corners have multiplicity row (y) satisfying (y\cdot x=h), where (h=2) if there is no straight sector and (h=1) if one incident tile contributes a straight sector. There can be at most one straight sector. Genuine angles are less than 1, so (|y|\ge h+1), where (|y|) denotes the sum of the entries. In particular (|y|/h\ge 2) except when (h=2) and (|y|=3).

Count vertices in a square of side (R) and tiles by their centroids. The sums of native corner counts and of their angles over these vertices are (5N+O(R)) and (3N+O(R)), respectively, for (N) counted tiles. The errors count only tiles in a fixed-width boundary strip, and (N=\Theta(R^2)) by the area bounds and bounded diameters of the fixed tiles. If no full triple occurred, we would have (5N+O(R)\ge 6N+O(R)), a contradiction. This also shows that full triples number at least (N-O(R)), since each triple contributes (2h-|y|=1) and every other vertex contributes a nonpositive value.

Thus any tileable angle triple solves (c\cdot x=e\cdot x=3) and (s\cdot x=2) for at least one nonnegative integer row (s) of sum three. When (c\ne e), the two shape rows are independent, and a vector in their span satisfying (s\cdot x=2) has entry sum (10/3), impossible for (s). The three equations determine (x) exactly. This sharpens the [earlier rationality theorem](three-angle-pentagon-multiplicity-rationality.md). When (c=e), all entries of (c) are positive. Each admissible (s) gives a line, by the same independence argument. The part inside the ordered open chamber is an open line segment with rational endpoints, if it is nonempty.

## Persistent stars on a segment

Write the endpoints as (a,b), the midpoint as (m), and the ordered triple at parameter (t) as (x(t)=(1-t)a+tb) for (0<t<1). For any genuine-corner row (y) at level (h) its slope is (y\cdot(b-a)). A persistent row satisfies (y\cdot a=y\cdot b=h).

If the nonzero slopes of all rows satisfying (y\cdot x(t)=h) have just one sign, pick a parameter (t') strictly on that side of (t) inside the segment. The indexed corner weights given by (x(t')-x(t)) sum to zero on every tile, because both angles satisfy the identical multiplicity equation. At each vertex the weight is ((t'-t)y\cdot(b-a)\ge0), strictly positive for nonpersistent rows. If no nonzero slopes occur, every vertex already uses persistent rows.

For a general witness use the [nonnegative corner purification lemma](nonnegative-native-corner-potential-unrestricted-zero-score-limit.md) with these weights. The (O(R)) total score bound implies arbitrarily large clean disks, since the finite set of positive scores for the fixed shapes has a positive minimum. The centered limit retains only vertices of score zero. For a witness with a nonzero translation, the [strip theorem](unrestricted-one-to-two-periods.md) supplies a doubly periodic witness. On its torus the corner weights sum to zero by tile, so every vertex score is zero. This argument preserves the original metric.

Both slope signs can occur only at explicitly enumerable parameters. At such a parameter, choose a row with slope facing away from (m), so that (y\cdot m\le h). If the parameter equals the midpoint, either sign works with equality. The midpoint has strictly positive coordinates and hence there are only finitely many candidate rows, every one of size at most (lfloor2/\min_i m_i\rfloor). Each nonzero slope determines one rational crossing. At a candidate crossing, test both slopes using every row with (y\cdot x(t)\le h); this enumeration is also finite by positivity. Keep only crossings in the open interval with both signs. The bounds involve no assumed minimum angle across the original family.

The angular density test for persistent stars follows by dividing the incidence counts by total native angle in the square, then taking a subsequence. The vector (c/3) must belong to the convex hull of the normalized rows (y/h) of the persistent stars. These rows lie on the affine line given by dot products 1 with each of (a,b), which are independent since (c\cdot a=c\cdot b=3) and (a\ne b). Convex membership on this line is equivalent to lexicographic interval membership between the extreme points.

For any two metric pairs on the same segment sharing the same indexed cyclic angle words and the rational kernel of their indexed native lengths, existence of a persistent-star witness transfers both ways, by [the angular and bank deformation theorem](finite-angular-signatures.md). The same holds for a periodic persistent-star witness. Thus away from the listed exceptional positions this is an angle-family reduction even when partial contacts are allowed. It gives no bound on length relations and no automatic periodicity.

## Filtering out an existing periodic singleton escape

An adjacent supplementary pair of angles gives an existing [periodic singleton construction](pentagrid-pentagon-angular-reduction.md#the-adjacent-supplementary-escape). Thus for a candidate with no admitted period, both cyclic words must avoid adjacent supplementary angles. The replay enumerates every cyclic word for each equal inventory, up to rotation and reversal. On the persistent branch it tests supplementary identities holding at both endpoints. This leaves eight of the eleven density-feasible entries. At the exceptional points it tests all actual supplementary identities. This leaves four distinct (inventory, angle triple) pairs across the nine exceptional (entry, angle triple) pairs, before any exceptional density test. These filters invoke an established construction without supplying or claiming any newly catalogued tiling.

## Exact replay

Run the following command using Python from the locked repository environment. The script uses Python standard-library rational arithmetic. It enumerates the unordered pairs of sum-five inventories whose union has all three angles, the ten full-triple rows, the four chamber walls, and the feasible nonnegative integer rows at each rational test point. It needs no external solver, seed, or time limit. There are no shape or orientation reductions beyond sorting the angles and exchanging the two species. The five exceptional triples are a union over entries, and can affect only some entries at a shared angle. The replay prints the retained lines and their exceptional triples for further metric work.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-pentagon-star-inventory.py --details
```
