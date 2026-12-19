# Review of oriented right-profile incidence

18 December 2026. **Verdict valid for the corrected relaxation.**
Reviewed [model, code and claims](../searches/three-angle-right-oriented-flow.md).
Assumes the persistent right stars, two-side bound and transverse lemma.
Neither an extension test nor proof that a feasible metric closes is
claimed for the sweeps.

## Audit

A right/right endpoint cannot connect to another right/right endpoint
because both incident sides must end at nonright corners, excluding a
next partial contact. Each two-side bank gives exactly one such ray.
Pointing east along the bank, on its north side the incoming corner
is west of the north-going transverse ray, hence on its left. On the
south side this reverses. Reversing the original block preserves these
ordered incidences. At a clockwise triple the earlier sector lies left
of its outgoing ray to the next sector. This checks both handedness
conventions and the endpoint swap under reversal. Repeated beta labels,
identical opposing single banks, and coincident keyed ends need
multiplicity. The model retains these. Prefix inequality is necessary
only when both banks split. The optional fixed-angle closure uses
cos(π−2b)=7/25 and sin(π−2b)=24/25 correctly. No closure constraint
enters the ranked sweeps.

Perimeter discrepancies are bounded by tile packing. If either species
has arbitrarily large empty disks, local subsequential limits give a
singleton tiling. For precision, order reference points by distance from
the origin and take a diagonal limit, using uniform upper bounds on
the distance of the kth reference by coverage and uniform upper bounds
on point counts in fixed disks by packing. Disjoint interiors persist
and each point is covered by one of a bounded initial set of indices.
Thus omitting zero species frequencies under the stated hypothesis is
legitimate. The stronger zero-event removal works because all contacts
have finite relative placement lists, and lengths, handedness and
indexed corner assignments can be retained in the rooted subsequence.
Discard an outer strip of fixed width before searching for each clean
disk. No issue arises from rotations of whole rooted patches.

## Defect and independent check

The first sweep compared a character with integer zero, replacing
slot 1 by slot 3 for word 01022. The resulting 00 and 01 files were
invalid. The author corrected this with word-based selection and
assertions. My [independent checker](three-angle-right-oriented-flow.py)
generates partitions by inserting each next slot into an existing or
new group, spending one rank for each insertion in an existing group.
Only equal-word profiles admit species exchange. An early checker
incorrectly used pairs without replacement for beta sectors and banks.
The author identified both issues, corrected here to allow repetitions.

The checker uses unordered pairs of (corner, side) ends. It folds each
transverse block into its parent ordinary block, charging its far ray
and both right corners there. Transverse lengths agree by the imposed
signature. Deduplication by the unordered lists of ordinary and
transverse rays preserves the metric equation. Each transverse ray
uniquely identifies the two slots on its parent bank via the companion
involution. Any remaining singleton bank is recovered from the ordinary
ends. The prefix test is done before deduplication. Unordering is exact
for these marginals since each block and triple can be split equally
between a pose and its reflection, producing equal ordered counts on
both sides of every equation. Folded transverse rays restore exactly
the missing transverse variables. This argument imposes no tilewise
handedness consistency, just as in the original relaxation.

In the locked environment (Z3 4.16.0 default seed, QF_LRA, per-call
15 seconds), run

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-oriented-flow.py

Compare stdout with [the retained run](../certificates/three-angle-right-flow-review.txt).
The script also compares both retained oriented files to the independent
file, checking domain identity and conclusive decisions. All 60 rank-one
cases were UNSAT. Of 550 rank-two cases 426 were UNSAT and 124 SAT
(38,62,24). No independent timeouts. This is solver replay without
a separately checked proof trace. The 21 original rank-two timeouts
remain unknown in that run, resolved by the equivalent formulation.
