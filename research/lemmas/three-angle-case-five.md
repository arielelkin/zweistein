# Unequal three-angle case 5 with short signatures off two exceptional sets

18 December 2026. **Internal proof awaiting review.** No novelty claim.
Use case 5 of the [unequal inventory](three-angle-whole.md). Angles
0,1,2 equal 72°,108°,144°. In cyclic order take

    P = 00212     sides A,L,C,D,l
    Q = 11111     sides x,y,z,v,u

with the first side between the first two letters. Work on the
six-dimensional vector closure space U with positive lengths. Exclude
the following finite union of sets:

1. Three independent equalities on U between sums of up to four slots
   on each side, allowing repetitions.
2. Both legs L,l longer than A, the shorter equal to A plus two
   Q slots and the longer equal to A plus one to three Q slots,
   allowing ties and repetitions. Alternatively the longer can equal
   A plus two Q slots and the shorter A plus one Q slot.

The second set has dimension at most four since A,L,l are free on P
closure (C,D are nonparallel). On the complement, signatures of
equalities of sums of up to 61 slots on each side determine plane
tilability and existence of a tiling with a nonzero translation, even
allowing arbitrary partial contacts. Thus this part reduces to a finite
effective list by algebraic sampling as in [cases 1,7,8,9](three-angle-unequal-banks.md).
No actual metric, plane tiling or periodic gluing is certified here.

## Internal transitions

As in [case 6](three-angle-case-six.md), only 01 can form a straight
fan. Internal lists alternate P bases A with Q sides. At a join of
two such internal sides the transverse P leg h ends at 2, forcing
a whole opposite list totaling h, beginning with a Q side adjacent to
the internal Q slot. Any nonfinal P slot must be A. After a Q slot the next side
starts at 0. After A the next side starts at 1, so it is either
a Q side or a terminal P body side C or D.

For s = cos(72°), t = cos(36°), P closure in headings
0,108,144,216,252 gives

    A = s(L+l) + t(C+D),       |L−l| ≤ 2s(C+D).

Here 1/4 < s < 1/3 and t > 2/3 by the elementary pentagon cosine
formulas. Thus |L−l| < A and

    max(L,l) ≤ (L+l)/2 + s(C+D) < 2A.

To rule out that terminal body side, look at its initial 1.
The preceding A presents a transverse leg k opposite the other
body side of this terminal P. Both end at 2 so k equals that
other body length. If k is the original leg h, then A ≥ (s+t)h > h,
impossible because the list already includes A. Otherwise k is the
other indexed leg and, writing W for the terminal body length,
h ≤ (1+2s)k+2sW by vertical projection. But
(1−s)(1+2s)=s+t and (1−s)2s<t, giving
(1−s)h < (s+t)k+tW = A−sh, again impossible.
This correction awaits independent review.

Consequently every transverse equation takes one of the forms

    h = q,    h = q + g,    h = q + A,    h = q + A + r,

where g is the other indexed leg and q,r are Q slots. A further
terminal leg in the last form is impossible by |L−l| < A.

Call an internal Q occurrence used if flanked by two internal A
sides. Collect its two transverse equations over all used occurrences
of the witness. If no two used occurrences are consecutive in the
Q subsequence of an internal list, every list has at most three Q
entries, hence at most seven internal entries. Otherwise the A between
two consecutive used occurrences presents both distinct indexed legs.
The P projections of the collected rows then span dimension at least
two. Indeed the only proportional possibilities between rows starting
at different legs are h−g and g−h, which cannot both equal positive
Q lengths.

Away from exception 1, the collected rows now have raw rank exactly
two. Otherwise select two rows independent on P and a third raw
independent row. As in case 6, any dependence on U would give a
nonzero rational Q row annihilating Q closure. This is impossible by
the neighboring-entry recurrence with irrational coefficient 2s.
The P projection is therefore injective on the raw row span.

## Two distinct used slots

Assume at least two distinct indexed Q slots are used. Their neighbors
in the Q cycle cover at least three indices. Thus the Q projections of
the collected rows span dimension two, since each has at most two
indices in its support. In this two-dimensional subspace intersect
the nonnegative orthant with the plane of coordinate sum one. The
normalized Q projections lie on a segment. A strict convex combination
of the two extreme collected points would have all the indices in
their combined support, at least three. Hence only two normalized
Q rows occur. In fact there are only two raw equations unless a
one-slot row q and a double row 2q occur. Those would force the P
projections to be proportional by injectivity of projection onto Q,
impossible since each nonzero P coefficient is ±1.

If both rows have two distinct Q slots they both use A. Because
different indexed legs are presented, exception 2 holds. Otherwise
exactly three indices occur, with one pair q,r in one row and a
disjoint singleton w in the other (possibly counted twice). The
used indices must be exactly two nonadjacent ones, say x and z,
whose neighbors are u,y,v. Each equation uses a different starting
leg. Write h = A + q + r for the pair equation and g for the other
starting leg. If g also uses A we again have exception 2. Thus either
g = w or g = h + w.

If y is the singleton, projection along y gives

    y + s(x+z) = t(u+v) = t(h−A) < g,

contradicting g = y. The remaining possibility g = h + y lies
in exception 2. If y is in the pair, one used index presents h at both ends
while the other presents one h and one g. In each bank at most one
occurrence of the former is possible since consecutive used Q sides
must present opposite legs at their common intervening A. Indeed the
total difference between h and g counts is at most two in absolute
value.

## Short equations

Thus either banks have length at most nine or there is one indexed
Q slot of length B accounting for all used occurrences except at
most one per bank. Choose the slot actually used (when only one
index occurs choose that index). Its neighbors are shorter than
2A. Closure bounds each remaining Q length by B+4A since the two
remaining directions make 72°, so every side is shorter than
4(A+B). On each bank remove the noninternal ends and up to two
internal ends if they are Q sides. The rest consists of used Q
sides and A sides in alternation. Remove the possible single
exceptional used side and pair off lengths A and B in the sum.
At most two additional unpaired A sides remain. Thus at most seven
terms remain outside paired counts. Equal totals imply the two
pair counts differ by less than 28. Cancelling common pairs leaves
at most 61 terms on either side, within the claimed cutoff.
On periodic line blocks all Q sides are used, with no exception
possible by repetition, hence equal pair counts per lap. The
[bank transfer theorem](bank-length-deformation.md) and
[rank-two witness theorem](unrestricted-one-to-two-periods.md)
give the stated conclusion.
