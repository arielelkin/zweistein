# Independent audit of the five-length pentagon implication

20 December 2026. Review of the [five-length proof](../lemmas/pentagons-five-short.md).

## Claim and hypotheses

For two genuine convex pentagons with at least five distinct numerical
lengths across their ten sides, one edge-to-edge plane tiling implies
existence of a doubly periodic tiling under the unmarked rules. Both hands
are available. The new tiling can omit a species and use partial contacts.
This says nothing about periodicity of the given witness. The disjunction
for aperiodic pairs follows by contraposition.

I used the [six-length](pentagons-six-lengths.md) and
[distinct](pentagons-distinct-whole.md) results, the
[palette](pentagon-rail-palette.md), [mark](pentagon-marks.md) and
[four per species](pentagons-five-more.md) reductions and the
[three selected sides theorem](../lemmas/three-selected.md). Their
hypotheses concern just one whole-edge witness in these applications.
The singleton escape uses the imported monohedral classification.
After that escape, a sequence of arbitrarily large disks devoid of
one species would give a singleton tiling by a placement limit, so
both species occur uniformly. Bounded diameters and positive tile
areas give upper and lower bounds on their counts per unit area in
large squares. I used the Type 1, 2, 4 and 5 exclusions and the reflection
test checked in the six-length audit. They concern one pentagon at
a time and do not assume any lower bound on the number of lengths.

## Coverage, exceptional symmetry and three fixed indices

The [flag audit](pentagons-five-short.py) starts from 42,525 partitions
of ten slots into five blocks. Removing orbits by independent dihedral
actions on the cycles, exchange of species and relabeling gives 354 words.
It uses the earlier independent palette and mark checks. These include
loops and repetitions when looking for length-three walks after deleting
two corners. After the palette tests the only case with both species
internally distinct is 01234 / 02413. Of the 313 others, 154 have marks
and a further 19 use at least four lengths on each pentagon. On twelve
of the 140 others three letters each occur only once globally on the
same pentagon. Their three indexed sides must meet the same indices
by length. The remaining set agrees exactly with all 128 certificate keys.

I tried breaking the last symmetry choice by exchanging the two species
after reversing only one of them. On either 00012 or 00034 the reflection
of **corner** indices j ↦ 3−j modulo five acts on **side** indices by
j ↦ 2−j. It swaps the private letters on just that pentagon, interchanges
corners 0 and 3 and corners 1 and 2 in local indexing, and fixes 4.
Renaming the two private letters is always possible. Sorting the local
pair of angles at 0 and 1 lexicographically against 3 and 2 therefore
works independently. Exchanging species and their private labels then
orders their angles at 4 while retaining the two local comparisons.
Ties pose no restriction. All necessary conditions and failures of all
cells hold in whichever labeling has been chosen. The certificate need
not be invariant under either exchange.

To attack the stronger use of three selected sides, allow a sparse set of
off-index contacts at either low or high vertices. Each offending side
has a ray witnessing it. Counting that ray at a vertex instead of charging
the owner's centroid changes only a bounded-width collar. Thus if the
sum in the test vanishes for a triple, the number of violating copies per
unit area tends to zero along the chosen squares. Any fixed radius then
admits a disk free of violating centroids, since the total area of disks
of that radius around all violators is subquadratic. Uniform presence and
placement frames survive translation to such disks and an indexed limit.
A positive-length violation in the limit would persist on an interior
subsegment. The two sides there already fill a small disk and any third
tile entering arbitrarily small such disks would persist at the contact
by local compactness. This is precisely the limiting hypothesis of the
three-side theorem. It does not force any individual index to have a
positive frequency of off-index matches. The strict sum over each triple
is enough.

## Counting, high valences and gluings

Label the two endpoints of side i by 2i and 2i+1. Traversing a corner
uses the end of side i−1 and the start of side i, in either order. The
audit lists closed walks on flags and compares their signed orbits with
the checker's list, including every valence used in the conditional
tests. For pruning it only requires the initial signed corner to be
minimal among corners of the walk, then tests both directions and all
rotations. An unordered pair of flags on equally long sides describes
a ray. Toggling both low bits gives the opposite ray. Every such pair
occurs among the possible quadruples by backtracking. The ray sums for
the three-index test compare the side numbers obtained by integer
division by two, including the actual high variables with their exact
multiplicities.

The limit can be taken simultaneously for all quantities since the
minimum angle of this fixed pair bounds its vertex valences. Moving
between endpoints and centroids gives perimeter error. Angle sums give
3/2 vertices per face, which combined with five corners per face forces
positive total trivalent weight. High occurrences at each indexed corner
are counted on each of its two flags, even for rays with two identical
flags. Conditioning on the flag across the start of the anchor is
equivalent to conditioning on the signed neighbor state. At the end
of that same side the other flag must be its low-bit toggle. Each low
occurrence gives one transition and each high occurrence contributes
two half-transitions joined at a common dummy state for that corner.
Splitting by anchor and requiring conservation at that state follows
tile by tile. This works also for an invariant ray, since its two
incident sectors each supply an observation.

The audit checks all 218 maps by connected components of the graph of
identified corners, comparing to the cycle calculation. There are
79, 69, 37, 15, 13, 1, 3 and 1 maps on respectively 4, 6, 8, 10, 12,
16, 18 and 24 faces. Every pairing is fixed-point-free, length-preserving
and involutive. The graph has degree two including multiplicities.
Each component of that graph supplies a circular link, even when a
face occurs multiple times. If all vertex sums are two in π units,
the oriented surface has Euclidean neighborhoods including at the
vertices. A compact component is complete, hence has Euclidean plane
as its universal cover. The free orientation-preserving deck group
acts by translations and is discrete and cocompact, of rank two.
Each polygon lifts and develops isometrically with disjoint interiors.
Thus the map failures are necessary independently of the link support
of the given witness.

## Certificate and remaining checks

Replay with assertions enabled in the locked Python 3.12.16 and Z3
4.16.0 environment, default seeds and no timeout.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/pentagons-five-short.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/pentagons-five-short-tests.py

Both finished successfully for certificate SHA-256
`91b4fdb9e1bf499bf2aeedea4ef83bcc04b4ddc10a68fe8fc84846838b5c5ccf`.
The flag check rebuilds the anchored equations with integer coefficients
and verifies all 10,802 combinations independently. After zeroing the
absent terms, nonpositive coefficients and constant contradict either
a positively weighted strict inequality, a negative constant, or strict
negativity on every variable in a required positive sum. Equality rows
allow both signs. The [second check](pentagons-five-short-tests.py)
handles the other two count exclusions and all twelve angular count
cuts with reconstructed flows, and verifies all nine direct endpoint
deletions with the independent dart filter. The eight geometry and seven
geometry-with-map exclusions passed with independent angle slices.
Each triangle angle is a sum of adjacent positive sectors at a vertex.
Opposite sides and angles have the same ordering including ties, as
do included angles and third lengths for the same two incident lengths
by strict monotonicity on (0,π). At an isosceles apex the two adjacent
polygon angles strictly exceed the triangle base angles by convexity.

I checked the conditional algorithm by inspection. All 27 cases allow
additional low multisets. Fourteen resolve valence five and thirteen
also resolve six. A nonnegative residual vertex population requires at
least K+1 residual corners per vertex, and zero population forces zero
corners by the fixed metric bound. When outside high incidence vanishes
the seed test includes all possible remaining rays. When residual
population vanishes, testing every signed realization of each positive
high multiset covers any actual support. Deletion remains valid under
shrinking the support because every positive-frequency record has a
positive opposite and occurs on a positive closed tile description.
The added disjunction allows expansion or positive residual population.
These conditions do not impose an upper valence bound across metrics.

## Bundled replay

I compared the coordinator’s five completed logs against the sorted
certificate keys, taking every fifth key starting at indices 0 through
4 respectively. Each log matched its expected keys in order, including
the map count for every key and the cut count for each projection.
The five runs returned 26, 26, 26, 25 and 25 UNSAT results respectively
and each exited with status zero. Together they covered all 128 keys
exactly once. Replay from the repository root with assertions enabled.

    for i in 0 1 2 3 4
    do
        mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_five_short.py "$i" 5 || exit 1
    done

## Defects, repairs, uncertainty and verdict

**Verdict valid.** No defect found or repair needed. The audit relies on
the cited prior results and Z3 decisions without checked proof traces.
I inspected the conditional algorithm and verified the bundled outcomes.
I did not separately rerun the 27 conditional solver loops or final
counterexample systems. The implication gives no new metric tiling and
leaves smaller palettes and essential partial contacts open.
