# Unequal case 5, independent continuous coverage and final contacts

**Verdict — valid.** The [61-slot reduction](../lemmas/three-angle-case-five-complete.md)
covers all positive metrics of the stated cyclic words and angles, allowing
reflections and partial contacts. It transfers existence and existence of
a nonzero period. It does not determine the answers for every sample.

## Geometric attacks

I checked the exceptional transverse lists against the corrected
[case 5 calculation](../lemmas/three-angle-case-five.md).
After an initial Q side only a 0 can continue, and a leg then terminates.
After a base a terminal body would force equality between the transverse
leg and the other body. This bounds both legs below A by projection,
contradicting the length already traversed. A further leg after a Q
following the base would violate the leg difference bound.

Tried overlap of propagated paths, a join without gap and a split at
both ends. Every visited Q side is opposed for its whole length by
one leg starting at 0. No second such leg can start at its other end,
and the initial used side has no simultaneous endpoint. At a direct
stop 108+144 leaves exactly 108 degrees, ruling out another 2. At
a split the neighboring side starts against a base. Thus one or two
slots remain. If the first gap slot ends inside that base the new fan
puts 0 adjacent to Q. A covering leg on the next slot would put a 2
or a flat against the opposite stop, incompatible with either 1 or a
base starting there. Hence the next slot faces a base and cannot end
inside it at that stop. This proves the weak gap test including ties.

At the end of a split the two 144 degree sectors force a single 72.
Its leg must meet a body side. If that body ends first the base option
again forces both legs below A. A terminal leg instead requires the
other body to cover at least A since its far 2 cannot lie at a flat.
At the surviving gap p=L<A the remaining r starts against a base.
A following Q can continue only to a base or a terminal leg, both
impossible by r<2A and the direct stop. In the other direction the
new leg k first faces the residual A−p. Its excess is below A, so
after a Q or body only a shorter terminal leg is possible, if anything.
The enlarged zero options in both final equations are safe.

## Independent continuous verification

Run in the locked environment with assertions, no seed, solver or timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three_angle_five_independent.py

The [verifier](three_angle_five_independent.py) uses ten native lengths
with independent planar closure matrices, scaling cosine by two and
sine by 1/sin(36°). Neither shape has antiparallel directions. Initial
nonnegative kernel rays are therefore supported on triples in one
shape. Indeed a ray is extreme exactly when its support is minimal,
by subtracting a scaled smaller-support solution. Minimal support
requires kernel dimension one there by perturbation. For each new
equation retain zero rays and combine every opposite-sign pair to
cancel its value, then discard nonminimal supports. This generates
the section because one can allocate positive to negative contributions
until exhausted. Equal supports need only one representative before
pruning since every minimal support has a unique ray. A section admits
positive metrics precisely when the union of supports is full.
A weak sign test succeeds on the positive part if the form vanishes
identically or takes a positive value on some ray, by mixing in the
ray sum. Separate sign tests relax simultaneous feasibility.

The verifier uses the three explicit path length pairs (1,1), (2,1),
(1,2), computes gaps by deleting visited slots and reverses the order
for the opposite split. It checks both normalized index distances,
all seven leg patterns after species P reversal, and all five extra
indices for the opposite pure type when required. Rejection of forced
equal lengths commutes with later cuts. The completed run found exactly
four rank-two cones, all distance two with legs L,l,l,L and one split,
and checked p=L, l<L<A, r<2A throughout their positive parts. All eight
distinct final rays failed every final leg equation. This agrees with
the author's method despite different closure coordinates, ray
enumeration, and path construction.

## Transfer

The two flanks of intervening bases balance, leaving imbalance at most
two and hence at most one discarded pure occurrence per finite bank.
Periodic repetition removes even that exception. When a kept length B
exists, its neighbors are below 2A and the other two Q directions form
an acute angle, giving each remaining length below B+4A by closure.
Seven unpaired terms then contribute strictly less than 28(A+B).
Pair cancellation leaves at most 54+7 terms, including ties between
distinct indices since one-term equalities transfer. With no kept
length at most one used slot remains per bank. The existing bank
transfer and period promotion theorems apply in both directions.
No unresolved defect or repair.
