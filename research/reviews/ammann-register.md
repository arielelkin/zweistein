# Review of the one-role Ammann corner obstruction

20 December 2026. **Verdict — valid** for the listed finite pattern,
with the direct Z3 trust boundary below.

## Claim and assumptions

I checked [the fixed P1 result](../lemmas/ammann-register.md) on the
[80-face incidence table](../certificates/ammann-register.json). Each
of 60 pentagons is a copy of one genuine convex P and each of 20
hexagons a copy of one genuine convex H. Sides with the same endpoints
have equal lengths and each listed full star sums to 360°. If one slot
of all 30 P1 faces is assigned the same indexed P corner, P admits a
periodic tiling alone. This fixes neither the hand of a P1 nor any
placement on the 30 P2 faces or on H. I also checked the stronger
registration hypotheses on the ten specified faces and on all 25
pairs of slots in the full patch.

## Provenance and star tests

I tried to invalidate the source identification through approximate
angular sorting, mirrored faces, a shifted start on P2, crossed edges,
and disconnected vertex links. The original source uses floating
arguments for sorting neighbors when walking the decoration graph.
The implication itself uses only the explicit table.

The [separate check](ammann-register.py) uses the source sun, three
subdivisions, rhomb pairing, B/B decoration and exact reference
coordinates at the retained J0. I checked all segment pairs for
improper intersections by exact coordinate intervals and oriented
areas, including rays in the same direction at a shared endpoint.
Sorting rays by half-plane and exact cross sign then tracing directed
edges gives the interior faces. Each matches one direct reference
reading after scaling by the inverse golden ratio cubed. The directed
incidence graph agrees with the table preserving role and every slot.
A full link gives a permutation from preceding to following vertex
names. Each is one cycle, including every full link in the ten-face
subset. There are 80, 15, 6 of sizes 3, 4, 5 in the full patch and
six triples and one quadruple in the small one.

In reference order KL is between slots 3 and 4 on P1 and between
0 and 1 on P2. The opposite slots are therefore 1 and 3. E and G
are instead 0 and 2. Thus the small test keeps the specified side
opposite the common corner even under either reflection.

## Assignment coverage and periodic escape

I audited [the checker](../searches/ammann-register.py) for symmetry
loss. In both tables the first pentagon is P1. Relabel P starting
at its designated slot on this face and in this face's direction.
Relabel H independently using its first face. These two changes leave
the exclusions invariant. Each remaining P1 can choose either hand.
Although the free P2 code subtracts the P1 slot before indexing, the
native value at P2 slot zero is t−di modulo five for each hand d.
Varying t gives all five residues bijectively. Likewise the remaining
hexagons have all twelve choices. In the fixed P2 tests the chosen
P2 slot receives index zero in either hand. A reversed traversal
from index j reaches j−1 and uses outgoing length j−1, which is the
checker’s shift. Each face has exactly one selected mode. A single
variable per unordered endpoint pair enforces just the required side
matches, and the full links impose the required angle sums.

Under the denial of periodic omission the
[Type 1 and Type 2 exclusions](pentagons-six-lengths.md) hold in each
cyclic position, using both directions for Type 2. Dropping length
positivity, polygon closure and nonoverlap enlarges the model. Every
actual realization violating the conclusion would still satisfy it.

## Replay, defects and uncertainty

From the repository root, pinned environment, assertions enabled,
no explicit solver seed or timeout

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/ammann-register.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/ammann-register.py

I split the first replay into its source comparison, small and 25
double-slot calls, and five independent processes using the single
slot arguments 0 through 4. All 31 solver calls returned UNSAT.
The separate check also independently encodes the ten-face problem
using explicit cyclic and reversed vertex lists, side lookup by
unordered native endpoints, and one disjunction per face. It leaves
both first hands free and permits all twelve assignments even on
the first hexagon. That check returned UNSAT as well.

No defect in the implication or repair to the checker was needed.
The separate exact reconstruction resolves the numerical concern for
this source patch. The full-patch exclusions rely on the audited
encoding and Z3 directly without independently checked proof traces.
No conclusion follows for arbitrary assignments on both pentagon
roles, for a different incidence pattern, or for whether every
source tiling contains these faces.
