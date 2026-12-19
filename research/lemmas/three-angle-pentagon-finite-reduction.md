# Finite reduction for pairs of pentagons using three angles

18 December 2026. Two independent reviews confirmed the reduction
([branch coverage](../reviews/three-angle-pentagon-finite-reduction.md)
and [finite sampling](../reviews/three-angle-pentagon-synthesis.md)).
Both rely on the cited monohedral classification and prior branch
results. No novelty claim.

**Theorem.** Consider two distinct congruence classes of compact
convex pentagons with nonempty interiors, five genuine corners each,
and exactly three distinct interior angle values in their union.
Use unmarked tiles, arbitrary isometries, unrestricted contacts and
possible omission of either species. There is an effectively computable
finite list of pairs in this class with real algebraic coordinates
such that an aperiodic pair in the class exists if and only if a list
member is aperiodic. Here aperiodic means tiling the plane and admitting
no plane tiling with a nonzero translation.

**Proof.** Import the consequence of [Rao's pentagon classification](pentagrid-pentagon-monohedral-filter.md)
that any convex pentagon tiling alone admits a periodic tiling.
This only removes singleton-tileable pairs from consideration as
aperiodic sources. An adjacent supplementary pair of angles already
gives a [periodic singleton](pentagrid-pentagon-angular-reduction.md#the-adjacent-supplementary-escape).

Fix the two indexed cyclic words in the three ordered angles. The
[angular inventory](three-angle-pentagon-star-inventory.md) gives
the possible domains. For equal multiplicities, after purification
and the angular filters, use the eight continuous entries with
exceptional crossings removed and the four isolated entries in
[bounded banks](three-angle-pentagon-bounded-banks.md). For unequal
multiplicities the 95 rational triples reduce by the
[incidence and word tests](three-angle-whole.md) to 26 indexed
cases up to symmetries. The 18 with no possible straight fan have
only whole-edge tilings, hence a periodic alternative whenever
tileable under the singleton exclusion. Omit those 18.

Within each remaining domain record the truth of every equality of
two sums of one through B indexed native lengths per side, allowing
repetitions. The following cutoffs suffice.

| Angular domain | B | Argument |
| --- | ---: | --- |
| Equal, continuous or isolated except the double-acute word | 3 | [bounded banks](three-angle-pentagon-bounded-banks.md) |
| Equal, both words (60°,60°,150°,120°,150°) | 6 | [double-acute cancellation](double-acute-bank-cancellation.md) |
| Unequal cases 0, 2 | 3 | [tip purification](three-angle-tip-propagation.md) |
| Unequal cases 1, 7, 9 | 3 | [short banks](three-angle-unequal-banks.md) |
| Unequal case 8 | 23 | [alternating cancellation](three-angle-unequal-banks.md) |
| Unequal case 5 | 61 | [two flank paths](three-angle-case-five-complete.md) |
| Unequal case 6 | 75 | [flank balance and endpoint deletion](three-angle-case-six-complete.md) |

In each row, equal signatures suffice to transfer tilability and
existence of a period in both directions. The cited proofs take a
replacement witness where needed, using [two periods](unrestricted-one-to-two-periods.md)
for the periodic question, and transfer finite bank and periodic
lap equalities by [bank deformation](bank-length-deformation.md)
or its [angular variant](finite-angular-signatures.md). On continuous
entries the replacement uses only persistent stars. The transfer
also allows a singleton witness at a sample. In particular the
unequal-case length arguments after selecting the eight cases
use neither positive densities of both species nor a no-singleton
test on the target. For cases 5 and 6 a witness using only one
species has no used Q side and already satisfies the short bound.

Use [algebraic point sampling](finite-angular-signatures.md) as in
the equal-inventory argument for each realizable signature in each
domain. Impose positive lengths, closure, the stated angular domain
and words, noncongruence, and all signature equations and
disequalities. These are effective semialgebraic conditions in
length and direction coordinates. For the unequal entries the
directions can simply be fixed by rational multiples of π.
Each aperiodic source has a matching sample, hence an aperiodic
sample by forward tilability and backward period transfer.
The converse is immediate by membership in the original class.

**Status and limits.** Reviews cover the [inventory](../reviews/three-angle-pentagon-star-inventory.md),
[equal banks](../reviews/three-angle-pentagon-bounded-banks.md),
[double-acute word](../reviews/double-acute-bank-cancellation.md),
[whole-edge tests](../reviews/three-angle-whole.md),
[tip purification](../reviews/three-angle-tip-propagation.md),
[short unequal banks](../reviews/three-angle-unequal-banks.md),
[case 5](../reviews/three-angle-case-five-complete.md) and
[case 6](../reviews/three-angle-case-six-complete.md).
Branch files give exact replays. The list has not been materialized.
The cutoff bounds the lengths of sums in the signature, with no
general bound asserted on bank sizes, period cells or patch radii.
The theorem gives neither a decision procedure for the samples nor
a construction or impossibility proof for the original problem.
