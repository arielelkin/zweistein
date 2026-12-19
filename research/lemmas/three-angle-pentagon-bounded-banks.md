# Finite metric reduction for equal-inventory three-angle pentagon pairs

18 December 2026. The [independent review](../reviews/three-angle-pentagon-bounded-banks.md) confirmed the finite-list implication. No novelty claim.

Let a pair of genuine convex pentagons have exactly three distinct interior angles in its union and the same multiplicities of each angle in both species. There is an effectively computable finite list of algebraic pairs with the following property. If any such pair admits plane tilings but no tiling with a nonzero translation, then one of the list members has the same property, or there is such an aperiodic pair with cyclic angle word ((60°,60°,150°,120°,150°)) in both species. This exceptional alternative retains arbitrary exact lengths. Isometries, partial contacts and omission are unrestricted. The theorem supplies a reduction, with tileability and periodicity of the samples still open.

## A bounded bank test from half-fan data

A half-fan is the row of genuine angles incident at a vertex with one flat sector, and sums to 180°. Consider the boundary on a supporting straight line of an actual positive-length contact. Continue it through a vertex on that line if either bank has no native side endpoint there. At such a point a tile side in one bank continues, and the other bank fills the opposite half-plane with a half-fan, whose two extreme rays continue the line. Cut at every simultaneous endpoint. The bank of each resulting open block is an ordered list of contiguous native sides. There is no termination strictly within a native side unless the opposite bank also stops, which would violate the half-fan sector coverage just described. This construction allows lines and rays before any finiteness conclusion.

An internal native side in a bank has a non-simultaneous join at each of its endpoints. Both its angles must therefore participate in allowed half-fans. Two consecutive internal native sides occupy the two extreme angles of the same half-fan at their join. The following three bounds follow, including for blocks without a priori finite endpoints.

1. If there are no half-fans, all bank lists have one side.
2. If the sole half-fan consists of two right angles, and no tile has adjacent right angles, no side can be internal. Thus there are at most two sides per bank.
3. If the sole half-fan consists of two distinct supplementary angles, suppose one of the two values appears only once per species, and neither species has adjacent supplementary angles. The only possible internal side has both endpoints equal to the other, repeated angle. Two such internal sides cannot be consecutive because the two endpoint angles at their join would fail to complement. There is therefore at most one internal side, giving at most three sides per bank.

For an unbounded block the native side lengths are uniformly bounded above, so any unbounded bank would have arbitrarily many consecutive sides and violate the same local tests. In all three cases the block equality is between sums of at most three lengths on either bank, repetitions allowed. The proof does not require whole contacts on the interior rays of a half-fan.

## Application to the equal-inventory angular reduction

Discard words with adjacent supplementary angles using the established [periodic singleton construction](pentagrid-pentagon-angular-reduction.md#the-adjacent-supplementary-escape). Then use the [three-angle inventory](three-angle-pentagon-star-inventory.md) to obtain the eight continuous entries, and at most four isolated (inventory, angle) combinations. For a metric in the continuous branch, any witness can be purified to the persistent stars using the angular result. The inventory script also enumerates the persistent half-fans by evaluating the midpoint and demanding the row identities at each endpoint. Each of the eight entries satisfies test 2 or 3 for the purified witness. Three entries have bound two and five entries have bound three. The four isolated combinations, angles given in degrees, give:

| Multiplicity | Angles | Half-fan rows | Bound |
| --- | --- | --- | --- |
| (2,1,2) | (60,120,150) | (1,1,0), (3,0,0) | open |
| (2,1,2) | (72,108,144) | (1,1,0) | 3 |
| (2,2,1) | (80,120,140) | none | 1 |
| (2,2,1) | (90,112.5,135) | (2,0,0) | 2 |

The first row has just one dihedral word avoiding adjacent supplements, the word in the theorem. Its half-fan of three 60° corners can have two bank-side endpoints equal to 60° at the join, so the argument does not bound consecutive native (60°)–(60°) sides in that case.

## An exact finite metric signature

Fix either a continuous entry with its exceptional crossings removed or one of the three bounded isolated entries. Fix both indexed cyclic words. For the appropriate bound (B), record exactly which integer equalities between sums of one to (B) indexed native lengths hold. Repetitions are allowed. On this domain the signature determines both tiling existence and existence of a tiling with a nonzero translation.

Indeed take two metrics in the same angular domain with the same bank signature. A witness for the first admits purification to persistent stars if the domain is continuous. Its resulting banks are bounded by (B). Every paired bank equality thus transfers, and every used angle equation holds at the second point, because it persists or the angles were fixed. Develop the glued surface by [bank transfer](finite-angular-signatures.md). The same holds for a periodic witness: first take two independent periods and use the torus purification. All banks of that periodic witness still obey (B), so the entire equivariant gluing transfers. The reverse directions exchange the two metrics and work for exactly the same reasons. In particular metrics in the same domain need no common full rational length kernel or arbitrary-angle signature.

There are finitely many such bank signatures. For each realizable signature keep any algebraic realization obtained by effective real quantifier elimination and algebraic point sampling. Positive lengths, convexity, noncongruence, and the prescribed angular equations and words are semialgebraic as detailed in [finite angular signatures](finite-angular-signatures.md). Exact length signatures use equations and disequalities on linear bank totals. Continuous-domain crossings are excluded by algebraic angle data, and the fixed angles in the isolated domains have algebraic direction cosines with rational isolating data. This constructs the list in the theorem. The construction requires no full rational-kernel sampling or assumption about the size of the first period.

A search can also work directly on geometric bank-list templates rather than enumerating all metric signatures. Starting at a paired port, the banks finish after at most (B) sides in each direction and have at most three corners per allowed full or half-fan on a continuous branch, except that a full supplementary star can have four corners. The [finite port tests](impossibility-semidecision.md) therefore need neither their root tests for finite-versus-infinite banks nor cyclic bank cases, provided the admitted graphs require all banks to terminate within (B). A search for a finite obstruction or torus may work on a partial signature that leaves some equalities undecided. A torus only needs its used identities imposed and transfers throughout that domain. A finite obstruction can safely allow every undecided equality. These are sound finite certificates of individual outcomes. Their searches need not halt on an aperiodic signature.

## Replay and review

The integer row enumeration is the same as the companion [inventory replay](../searches/three-angle-pentagon-star-inventory.py), with the half-fan test printed per case. The finite sample construction above is an algorithmic consequence of the reviewed algebraic sampling theorem. No sample list has been materialized, and no new tiling is certified here.

A separate [local search](../searches/three-angle-pentagon-bank-options.md) groups the continuous cases into five angular profiles for reconnaissance.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-pentagon-star-inventory.py
```
