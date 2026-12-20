# Independent audit of the two-supplement projection

19 December 2026.

**Claim reviewed.** Use the genuine pentagons 01234, 02413 with five
rationally independent lengths and any common subsequential limits per
tile of unrestricted plane tilings, outside the doubly periodic
alternative. The [last argument of the strictness lemma](../lemmas/zero-g-equal.md)
requires two different unordered outside pairs at positive L frequency.
The [two-join lemma](../lemmas/zero-g-two.md) says that with exactly two
positive indexed L joins, the first can be put at T47 and the second
join and positive matched centers must occur in the displayed table.
At least one species has two consecutive centers. In three starred
cases b = Z+L−1, where b counts sides with both ends outside on L joins.

## Assumptions checked and attempted counterexamples

I used the [earlier audit](zero-g.md), including strictness and the
checked periodic cells. The draft's common-flank label is now corrected.
I rechecked the possibility of different joins on the same pair of
outside labels. Affine relabeling takes the outside pair to 2,3. The
only possible mixed spokes are 1 and 4, interchanged by negation. If
both T29 and T47 occur then F018 and F356 stand or fall together by
the polygon sums. The coincident-center gluing excludes them. The
P centers 2,3 are impossible by T29,T47. Up to negation only P1
remains possible, since P1 and P4 cannot occur together. Across the
two whole spokes the opposite pairs are 1,8 and 0,8 respectively.
Their only matched completion is F018. Thus the spokes cannot be
charged to mixed edges already used as flanks, even if a sector is
reflected. No spoke can realize the same indexed T twice. The
capacity bounds subtract x₁+y₃ at name 1 on P and y₄+y₁+y₂ at
name 4 on Q. Their sum contradicts Z+L > 1. This also verifies the
normalization to T47 for an arbitrary chosen first L join.

For a complete nonwhole block I tried concentrating L joins on
one bank and repeating labels arbitrarily. Each bank changes at
least once by rational independence. A side counted by b must run
between two consecutive changes on that bank. A bank with k changes
therefore gives at most k−1 sides. Both banks together leave at least
two changes for the two mismatch ends. On each cut or unbounded
bank fix a **single** direction for the entire bank. Charging the
initial change of each indicated side is injective, including runs
of neighboring such sides. The charged change is within one side
length, and the unaccounted ends of cut or unbounded blocks cost
O(R) by the earlier collar argument. Hence b ≤ C−M. Substitution gives

    Z+L−1−b = (C−M−b) + (L+U+J−C) + K + W + R₀.

All terms are nonnegative. This justifies the starred consequences
without imposing C=M.

Every nonwhole side endpoint is either outside at a T or part of a
mismatched ray, with two native endpoints per such event. Conversely
neither kind can be whole. Thus the nonwhole side frequency is H+M
even on infinite banks. It is at least 2(1−Z) by H ≥ M ≥ 1−Z.
Each center charges two same-species side endpoints and each mixed
edge charges one side of each species. This yields the stated upper
capacity f after dividing the ray counts by two. An outside dart can
use a prescribed side endpoint at most once. On that side summing
the two endpoint demands counts occupied sides once and contributes
exactly one extra for a doubly occupied side. Thus the actual b
contributions satisfy the introduced lower bounds. No regularity of
the remaining nonwhole contacts is needed.

## Independent finite verification

The [independent script](zero-g-two.py) reconstructs the ten triples
as three-element subsets of the five labels and the twenty mixed
joins by the two endpoint choices of each species on a common name.
No search code or prior star pruning enters. The 95 periodic systems
use the [earlier review's checker](parity-five-one.py).

Enumerate the 3⁵ ways of assigning no center, P or Q to each name.
Exclude the empty support and require pairwise consecutiveness within
each native cycle. This leaves 75 supports. The checker tests each
against each of 19 second joins, including T29. With support fixed,
the polygon equations and the positive frequency constraints are
independent. Unused angle equations may still hold. For a mixed
edge at a given name there are two pairings of its endpoints. Within
one pairing take the maximum of the two endpoint demands as the
common ray frequency. This is feasible whenever any ray assignment
is, since lowering the rays to those maxima only increases the free
capacities. Similarly the minimum contribution to the solver's b
bound is the positive part of the total outside demand minus the free
capacity. Taking these minima preserves even strict feasibility.
This eliminates both auxiliary variable families of the replay.

Both commands completed in the locked environment with assertions
enabled, Python 3.12.16 and Z3 4.16.0, no timeout or explicit seed.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/zero-g-two.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/zero-g-two.py

The replay and fixed-support checker agree on all 18 surviving entries
among 1425 tests. The nonempty rows T16,T18,T26,T28,T35,T45 have
4,1,1,5,5,2 entries. Exactly P0P4, P0P4Q1 and P0P4Q3 in row T16
fail the strict slack test. All entries contain consecutive centers
in at least one species, sometimes both.

**Defects and repairs.** None required.

**Remaining uncertainty.** Both checks trust Z3 without independent
UNSAT traces. Feasibility in this projection does not establish a
metric or tiling. Three or more positive joins remain outside the
two-join test.

**Verdict.** Valid under the stated assumptions.
