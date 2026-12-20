# A fixed corner on just the first Ammann pentagons

20 December 2026. [Independent review](../reviews/ammann-register.md) passed. No metric
or priority claim. Extends [the common tip](ammann-common-tip.md).

## Claim

Take the [80 labeled faces](../certificates/ammann-register.json)
of a three-step Ammann patch. Each row gives the source role and its
vertices in counterclockwise order, with slots numbered from zero.
Consider a realization in which all P1 and P2 faces are congruent to
a single genuine convex pentagon P and all H6 faces are congruent to
a single genuine convex hexagon H. Require the lengths of any two
sides with the same endpoints to agree, and the sum of the incident
angles at each full vertex to be 360°.

Suppose that some fixed slot i on P1 receives the same indexed
corner of P on all 30 of those faces. Then P admits a periodic tiling
by itself. The P1 faces may flip **independently** about that choice.
All ten cyclic or reversed assignments are permitted on each of the
other 30 pentagons. Each of the 20 hexagons permits all twelve.

Thus even a realization with freely changed metric cannot use
one fixed P1 corner correspondence to solve the two-tile problem
via this incidence pattern. The hypothesis on P1, the specified
incidences and the full-vertex conditions are essential restrictions
on the result. There is no claim that every tiling by the source
shapes contains this patch.

## Verification

The [checker](../searches/ammann-register.py) also reconstructs the
patch using the [previous source](../searches/ammann-forcing-patchcheck.py)
with the exact parameter in its certificate. Apply three subdivisions
to the sun, decorate the rhombs and take the positive faces off the
boundary. Check the bipartite graph of face and vertex incidences up
to isomorphism preserving face roles and slot labels. This identifies
the patch. For the implication itself the table suffices.

The full-star test at v requires the multiset of preceding vertices
in the incident faces to equal that of the following vertices. This
gives 80 triples, 15 quadruples and six quintuples. Give each shape
n angles strictly between 0 and 180 summing to 180(n−2), and n length
variables for its outgoing sides. Even positivity of length variables
is unnecessary here. Denote the angles and sides of P by p and a.
Assume P permits no periodic tiling. At every cyclic shift require

* p₀+p₄ ≠ 180,
* if a₀=a₂, both p₀+p₂ ≠ 180 and p₁+p₃ ≠ 180.

These are [the Type 1 and Type 2 exclusions](pentagons-six-lengths.md).
For a face with native angular offset t and hand d in {1,−1}, slot k
read from the chosen origin uses angle t+dk and outgoing length
t+dk−[d<0] modulo n. Require one assignment per face. Fix the first
P1 and first H6 assignment to positive hand with t=0 by freely naming
their prototype indices, starting P1 at the chosen slot. All other
P1 faces use t=0 at that slot in either hand. No other symmetry is
assumed. This gives five exact linear real arithmetic tests with
Boolean choices. Each returned UNSAT.

Two smaller checks use the same method. If slot 1 on P1 and slot 3
on P2 correspond to one common corner, faces 1, 8, 9, 10, 13, 14,
15, 16, 22, 24 already suffice with their six full triples and one
quadruple. This preserves the placement of the old c side opposite
those slots. The slots here are in source order E,J′,F,L,K and
K,L,G,J₂,H, so the common tips E and G are slots 0 and 2 instead.
For all 25 choices of a fixed slot on each role corresponding to
the same indexed corner, the full patch checks also returned UNSAT.
These 25 tests are redundant for the main implication.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/ammann-register.py

The checker accepts a space-separated list of slot numbers to run
only the selected P1 tests. Use Python in the repository environment
with SageMath, NetworkX and Z3, assertions enabled, no explicit seed
or timeout. The UNSAT results use Z3 directly without proof traces.
Exploratory time-limited runs are discarded, including tests fixing
only a P2 slot. Allowing all assignments on both pentagon roles
remains open.
