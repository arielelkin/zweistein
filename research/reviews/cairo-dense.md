# Independent review of the dense Cairo classification

**Verdict: VALID** for convex Cairo pairs with four distinct native arms per
tile and three or four common arms. Together with the reviewed results for
zero, one and two common arms, this excludes aperiodicity throughout the
internally distinct Cairo family.

## Coverage of the continuous domain

The previously reviewed generic classification is the starting dependency.
Its sufficient periodic cones apply on the whole positive native metric
domain and include nongeneric metrics. Among the 120 ordered three- or
four-sharing patterns, 22 force extra arm equalities and 24 have those
periodic escapes. For the other 74, apply native reversals independently and
exchange species. A congruent pair is outside the proposed result. A tiling
that uses only one species is impossible by the distinct-arm monohedral
obstruction. Thus every native 120° corner of each species must be locally
supportable in any admitted tiling.

The exceptional equalities come from the original right-corner event list
plus the two bases. Perpendicular equality in this list depends only on
declared arm classes. A metric satisfying an additional arm equality is
outside the given pattern and is counted in its own pattern. For a metric in
one of the remaining patterns, intersect every event/base hyperplane on
which it lies. In dimension three a nonzero intersection has codimension one
or two. In dimension two it has codimension one. This remains true for
real parameters outside the coefficient field. The independent enumeration
uses the actual first arm functional for normalization and verifies the
fully retained native matrix spaces, rather than taking their enumeration
indices as evidence of coverage.

Normalize Pa to one. In dimension two the ten positive side inequalities and
every native arm inequality have constant sign between their exact roots.
An omitted interval endpoint therefore either violates positivity or belongs
to a different equality pattern. Further event equality at a point within
one such interval is accounted for on its own lower-dimensional intersection.
For reasoning on the open stratum, a length match between atomic edges can
only arise from a native length identity, one of the recorded event/base
identities, or the equality M−m=n−q of the two T-to-T pieces. The last
equality follows from the same recorded two-T event identity
m+n=M+q. Hence a new accidental coincidence of arbitrary residual forms
cannot give an omitted contact. A chamber midpoint witnesses signs across
the entire interval and is not used as a tiling instance.

## Attempts to invalidate contact exclusion

A side split opposite a base cannot start another switch. An actual split base
has precisely two whole arms on the other bank and a single T between them.
In an unequal arm switch, the shorter arm starts at the 120° endpoint and
the longer arm is partitioned into the shorter length and its residual.
Both hands, all optional boundary subdivisions and all face combinations
appear in the propagation. A genuine vertex of angle 120° is shared only
with other 120° corners. All other actual local stars have either angles
90°+90°+180° or four 90° angles. There are no additional two-sector stars at
simultaneously inserted straight points, because every selected split of an
actual side is at an original corner of another tile.

An actual neighborhood of a tile gives a cyclic sequence of mates that
satisfies the vertex walks for all its edges. A simultaneous deletion pass
only removes edges and face states with no supported sequence. By induction,
no occurrence in an actual tiling is removed, regardless of symmetries,
multiplicity, or aperiodicity. Empty propagation therefore proves global
untileability directly as a necessary obstruction. It does not impose
periodicity or require a finite model property.

## Periodic imports and replay

The ten-row identity checks prove containment in an existing periodic cone
for a whole stratum after a genuine native reversal or species exchange.
The four three-dimensional imports are all full positive cones. For flat
239 the reviewed low and high carriers cover the entire positive domain.
The 46/49 seam omitted by their periodic certificates has a repeated arm
and is absent here. The exact fixed-ray imports have no matches.

The original replay reproduced 324 retained subspaces, 142 periodic
carrier hits and 224 rejected chambers. The independent implementation
constructs closure kernels directly, checks the carrier column spaces by
annihilators, and enumerates possible ordered angle fans instead of amending
fixed three- and four-sector templates. It reproduces 11 orbits, the
identical 324 native subspaces, all 142 periodic carrier hits and all 224
chamber rejections. Replay with

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/cairo-dense.py

No new atlas geometry is required by this extension because every positive
case imports an existing periodic construction through explicit side
identities. The repeated-arm inventory remains outside this result.
