# Both ends of an A2 cut may land on junctions

18 December 2026. **Finite exclusion pending review.** In the model below
none of the tested angle pairs allows an A2 realization using both pieces.
This leaves the unrestricted problem open. No geometry or infinite tiling
is certified here.

## Scope

Retain the junction graph of [the movable A2 model](../lemmas/a2-seam-exchange.md).
Suppress the two-face marks. Each face splits into two strict convex pieces
by one straight chord. Either end independently lies in an open arc or at
a junction. Different faces can send ends to the same junction. In open
arcs all such ends are distinct. Between successive marks use single
sides on each bank. Every junction or mark on a piece is a strict corner.
Use a designated chord side on each species, allowing all hands, all
pairings and variable receiver counts. No complementary species rule is
imposed. Both species occur, with degrees 5 and n, where n is 5 or 6.

Measure angles in units of 180°/h. Enumerate integers strictly between
h/3 and h with the prescribed polygon sum. Start the word after the chord
and end it just before the chord. Identify reversals and require different
words for two pentagons, identifying interchange. The first run excludes
any supplementary pair even across species or with repetitions. Counts
include repeats between grids.

| h | 5/5 inputs | survive arc checks | 5/6 inputs | survive arc checks |
|---|---:|---:|---:|---:|
| 5 | 0 | 0 | 9 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 69 | 6 | 756 | 1 |
| 8 | 15 | 0 | 288 | 0 |
| 9 | 361 | 20 | 6835 | 0 |
| 10 | 231 | 0 | 3627 | 0 |

The second run allows supplements except adjacent ones on a pentagon.
For h=6 it gives 3 and 222 inputs for 5/5 and 5/6 with no arc survivors.
For h=7 it gives 253 inputs for 5/5 and nine arc survivors. Within this
run full side matching remains a model assumption. **Zero** survive the
simultaneous tests in either run.

## Necessary conditions and replay

Use the order-nine A2 patch and track faces with all original marks off
the boundary. All junctions have degree three or four by the right-angle
source. Let S comprise the non-chord corners, E the chord corners. A
gap left by two sectors meeting across a chord can take a single S on
an open arc, two or three S at a junction, or two E and one S at a
three-way junction hit by a second chord. Six sectors cannot fit.
Try both alignments and keep only motifs where both gaps pass. Every
species needs a motif. At least one open end is necessary since a tracked
degree-four face needs at least eight outer intervals and must receive
some marks. The code also checks every S value is a possible open receiver
or participates in a junction. For this it allows each junction face any
single S or the combined chord sectors of a surviving motif with a possible
junction gap. Completion tests may reuse these values freely.

A face with d junctions, pieces of degrees a,b and j ends at junctions
needs r = a+b−4−d+j open receivers, by counting boundary intervals.
Each bank sends at most one open end per arc. Two would enclose at most
two ends sent by its neighbor, hence at most three intervals on a path
requiring at least four. Enumerate both sending positions, the r receiving
arcs and both orders on doubled arcs. Require distances a−1 and b−1
between sends. Overlay the motif's two words in boundary order, summing
the two sectors at each send. At a junction record this sum or the one
uncut angle. On an arc record positive gaps and negative received angles.

Across a common arc demand the reversed negative word and require the
two facing junction sectors at each end to admit completion by the
remaining faces. Delete unsupported states until stable. Then require
the actual junction sums on all fully tracked stars and retain the arc
word tests. After deletions branch on a single ambiguous junction sector
or shared arc word, covering all remaining values. Induction preserves
every possible global assignment through deletions and at least one branch.
The [record](../certificates/a2-junction.json) lists h,n, stage counts and
survivors of the first arc check with rejection trees. Leaves contain the
number of states deleted in that call before contradiction. Internal nodes
add face, position, component (0 sector or 1 arc), values and children.
The last three rows are the supplementary run. [Replay](a2_junction.py)
uses integer arithmetic without optimization solvers, randomness or caps.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/a2_junction.py
~~~

Python 3.12.16 with OR-Tools installed for the source module import.
Use --write to regenerate. A preliminary CP-SAT trial also rejected
the arc survivors on these grids. An exploratory wider supplementary
run was interrupted and is outside the certificate.

## Redesign

A distinct incidence change would let the two opposing chords hit the
same point of an open arc. This creates a four-sector vertex of chord
corners without a receiver. It contributes one boundary interval instead
of the two for separate marks and requires the two combined sector
angles to sum to a full turn. It can therefore bypass the single-gap
test when a gap lacks any S receiver. Test degree-six faces first,
where the extra interval budget is largest. Closure, enforceability
and the whole plane would remain to be proved.
