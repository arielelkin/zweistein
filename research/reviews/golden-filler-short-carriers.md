# Independent review of clean golden filler carriers

18 December 2026. **Verdict: valid**, using the equality rules in
[boundary parity](../lemmas/golden-filler-parity.md).

I checked the five-piece bound, finite poses, multiset claims and clean
limit in the [short-carrier lemma](../lemmas/golden-filler-short-carriers.md).
At a one-bank junction F23 fills the half-plane opposite the flat host,
so both banks continue. Its species switch uses Q's unique 2. Thus a
Q cannot occur internally in a bank word. The first simultaneous
endpoint stops the carrier even when it is F23, with the carrier ray
between the native 2 and native 3. The length bound follows from at most
four internal junctions. Measuring both banks in the same direction
makes the prefix test exact.

Multiset equality implies equal letter counts. The two-letter case
requires opposite length orders since identical first lengths would
give a common junction. In the three-letter case with equal P lengths,
cancel one copy of this length on each bank to derive equality of the
Q multisets. A swapped Q order is then necessary. Species-labeled
equality forces equal P lengths even with repeated or shared lengths.
Equal offset intervals with positive overlap begin and end on
different participants, which gives the asserted two-sided condition.

For the limit, fix a tile containing each disk center, pass to a
subsequence of fixed central tile type and normalize its pose. Any
fixed contact ball lies within bounded distance of the root. Once that
ball and its carrier margin lie in the clean disk, the finite offset
list and the finitely many relative orthogonal parts, including both
hands, give finitely many possible balls. Conversely a generic
broken line in a fixed larger disk reaches the interior of any tile
meeting the smaller disk in its interior, avoiding vertices and
crossing sides transversely. The larger disk meets uniformly finitely
many tiles by the diameter and disjoint area bound, so some fixed
contact radius contains all tiles needed to cover the smaller disk.
Exact stabilization of these balls preserves their interior stars.

## Stronger classification using the single P cost

Suppose a bank contains QPQ. At the ends of its middle P, if both hosts
are Q, the middle P pays at both corners. If both hosts are P, the
original bank list allows at most one P on the opposite bank, so that
host pays twice. If the hosts are different species, some interior
point of the middle side separates the two opposite labels, so the
middle P pays for this division and also at the endpoint with a Q
host. Thus QPQ is impossible.

Two banks with the same two-letter word are also impossible. Their
internal junctions must be at distinct locations. Reverse both banks
if necessary so both words are PQ. The longer P hosts the shorter
P endpoint, then at its own endpoint pays at the native corner
against the opposite Q host.

Here is the remaining list of necessary bank pairs, up to reversing
the line and exchanging banks. All lengths are positive.

| Bank pair | Equation | Interior |
|---|---|---|
| single / single | same length | whole seam |
| PQ / P | p+q = p' | one P host |
| PQ / Q | p+q = q' | one Q host |
| PQ / QP | p+q = q'+p' | PP overlap if p > q', QQ overlap if p < q' |

In the last row, p = q' gives a simultaneous endpoint and two separate
whole seams. The internal junctions are both hosted by P in the
PP-overlap case, and both by Q in the QQ-overlap case. In all rows every
Q belonging to a two-letter bank must use its tip as its internal corner.
Each native side consequently contains at most one F23 division.
Every PQ contact is whole on at least one tile. A divided Q side
cannot touch P next to its Q2 endpoint. In that case the same P
would pay at the division, so its native corner at the Q2 endpoint
would have to belong to an F23 hosted by P. That makes their PQ
contact partial on both tiles.

In a PQ / P carrier or a PQ / QP carrier with PP overlap, the outer
corner of each split-bank Q side must be 4. At that simultaneous
endpoint the opposite P has already paid for its interior division,
and must switch from Q to P there. The split-bank Q used its unique
2 at the interior junction. With angle 3 instead of 4 at the outer
corner, the only ordinary star 334 would have two Q's and charge
the P again. The same 4 restriction need not hold for the exterior
Q in a Q-hosted carrier, since that Q can contribute its 2 to an
F23 at the simultaneous endpoint.

The classifications are local necessary conditions. Global extension
and periodicity for unrestricted shared-slot metrics remain open.

The [prefix-order replay](check_golden_filler_carrier_costs.py)
inspects the 42 interleavings of the native junctions over all 25
ordered pairs of original words. It counts only the P costs forced
at internal junctions. Sixteen orders survive, grouped into the
six unordered classes in the table when whole seams are distinguished
by their species. The replay uses the locked standard-library Python,
with no seed and no numerical geometry.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/check_golden_filler_carrier_costs.py
```
