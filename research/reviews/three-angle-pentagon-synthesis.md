# Audit of three-angle finite sampling

18 December 2026. **Verdict — valid** for the [synthesis](../lemmas/three-angle-pentagon-finite-reduction.md)
using the cited results, including the imported complete monohedral
classification. This reviews the implications between branches. I did
not rerun every component search or independently verify Rao's computation.

## Attempts to lose a source

A full triple is required by summing twice the native angle mass
minus corner count, which gives one per tile up to perimeter error.
The two distinct multiplicity equations have row sums five and
right sides three, so a triple of sum three and mass two cannot be
dependent. This accounts for isolated unequal inventories even if
one angle occurs in only one species. The open-segment density test
requires both species. For a putative aperiodic source an omitted
species, even in arbitrarily large disks, would give a singleton
tiling by compactness, hence a period by the imported theorem.
The unequal inventory therefore applies through its 95 triples,
111 inventory pairs, 23 surviving inventory pairs and 26 word pairs.
Removing 18 fan-free periodic alternatives leaves precisely
0,1,2,5,6,7,8,9. The filtering does not require the sample itself
to have positive lower densities.

In the equal branch, a line parameter where both slope signs occur
has a row no larger in mass at the positive midpoint than at the
parameter itself. Thus the crossing search cannot miss an exceptional
point even as the smallest angle approaches zero. Else the signed
displacement can be oriented for nonnegative scores. It vanishes
per tile, so purification remains valid for the singleton test too.
Exceptional status must be tested per entry. The eight retained open
entries use the persistent identities, and the four isolated inventory
and triple combinations use actual stars. The only isolated word
outside the short-bank tests has both words double-acute, covered by
six-term cancellation. Adjacent supplementary escapes may be removed
from sources throughout.

## Attempts to gain a period at the sample

For equal continuous entries, a new full star at the sample need
not hold at the source. Period promotion followed by zero total
score on a torus removes this problem. In 0 and 2 use the final
charge purification, even on the exceptional tip shape. In 1,7,9
the local bound suffices. In 8 apply the alternating cancellation
only when the long run actually occurs. For 5 and 6 I used the
[case 5](three-angle-case-five-complete.md) and
[case 6](three-angle-case-six-complete.md) audits. A singleton has
no used occurrence since both flanking bases must be present. The
short fallback applies. Repetition in a periodic line rules out a
discarded pure occurrence, so lap transfer is included. No bound
on an arbitrary nonperiodic witness's bank sizes enters this step.

Keeping **all** equalities and disequalities through each cutoff
allows both transfers. Integer cancellations at a source use only
identities known to hold at the target. For a reverse transfer take
the witness and its cancellations afresh at the sample. Positivity
rules out a nonempty residual sum equalling an empty one. The list
requires no test of whether any metric tiles. In angle coordinates
one may impose the ordered chamber, the shape sums and the defining
triple of each open entry, then delete its finitely many exceptional
points. Winding-tracked multiplication of unit directions encodes
these exact sums semialgebraically. The isolated directions are
algebraic. Closure and convexity, noncongruence, and each signature
are effective tests. One algebraic point per nonempty set suffices,
including disconnected sets. The reverse existential implication
uses only membership of samples in the class.

No repair required. Link the completed case 5 review in the status
paragraph. Neither a materialized sample list nor a decision for
those samples follows.

## Possible extension beyond three angles

The following sufficient test is a separate proposal for review.
Use the [finite angular signature](../lemmas/finite-angular-signatures.md)
for arbitrary fixed polygon counts and sizes, and the equality
partition of the native lengths. Make a directed graph on both
directions of every native side. Permit i to j if the terminal
corner of i and initial corner of j can be the two extreme corners
of a signature half-fan, using both occurrences if labels coincide.
At a two-corner fan the companion sides start on the same ray.
If neither far corner is present in any signature half-fan, these
sides must agree in length, since a shorter one would end against
a flat. Delete a transition if every supporting fan fails this test.
Any purified bank is a walk in the remaining graph. Acyclic graphs
therefore need at most N terms, where N is the number of vertices
(20 for pentagon pairs).

For a cyclic extension fix a positive integer K. Identify equal
lengths by their partition. Suppose every simple directed cycle
has count vector a positive multiple of a common primitive integral
vector v in these length classes. Put T equal to the sum with counts
v. Require each native length to be at most KT. These hypotheses
are effective graph and semialgebraic tests. Delete repeated-vertex
cycles from a finite walk, counting a cycle without its repeated
last vertex. At most N vertices remain. Each removed cycle contributes
an integer multiple of T by primitivity. In a finite block the
two multiples differ by at most NK from the residual length bound.
Cancel the lesser multiple. Since the coordinate sum of v is at
most N, cutoff N+N²K suffices. On a stabilized line a lap is a
closed walk on each bank and has no residual path, so equality
forces identical multiples. Ray and nonstabilized line transfer
need no additional equation. Sampling now works for this restricted
class for each fixed K, using purification and promotion as above.
The acyclic clause needs no K. This argument allows arbitrary
numbers of angle values.

A concrete next test is to refine the graph by forced transverse
equations and check whether projection of polygon closure gives a
uniform K on each surviving cyclic stratum. Distinct cycle count
directions and unbounded terminal lengths both obstruct the present
argument. Taking the union over K does not yield a finite reduction
for all pentagon pairs.
