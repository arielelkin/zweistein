# Forced sign changes on a rank-four species at joint rank eight

18 December 2026. **Internal proof awaiting independent review.**
All polygons are genuine convex, all contacts and hands permitted,
and neither species tiles alone. Suppose the pair tiles the plane
and the joint rational length rank is eight.

1. Both length ranks are at least three. At rank three every
   rational-linear assignment has at most two cyclic changes there.
2. On any species A of rank four call a corner forced if its two
   signs differ for every nonvanishing-on-slots rational-linear
   assignment on A with four cyclic changes. At least one corner is
   forced. In a suitable tiling, apart from O(R) exceptions in large
   squares of side R, all native A corners in a star with native
   corners of both species are forced. Any repeated indexed A corner
   at one star is forced as well.
3. Suppose A is a rank-four pentagon and B has n ≥ 6 sides.
   Then A has at least two forced corners. If exactly two, A either
   has an internal length repeat or has a native equality X=Y+Z
   among its own lengths, allowing repetition.

No claims here about lower joint ranks or priority. All arguments
are analytic.

## Sign tests

A rank below three is excluded directly by the
[quotient test](block-sign-variation.md#removing-the-length-span-of-one-species)
on the other species. At rank three, the other species has quotient
rank five. If the rank-three species admits even one assignment with
four changes, the proof of the [additional joint restriction](block-sign-variation.md#an-additional-joint-restriction)
still applies. Its only use of rank at least four there was to prescribe
one such assignment and avoid a prescribed hyperplane, which is possible
by openness after generic perturbation. This would give other rank five,
contrary to [nonzero intersection](bank-length-deformation.md#a-necessary-shared-length-relation).
The case of a rank-three species admitting no four changes requires
a different argument and remains open here.


## Rank four and mixed stars

Suppose now A has rank four. B has rank at least five by the intersection
test. Choose the tiling with quadratically many complete mixed blocks from
[the mixed-block argument](zero-perimeter-perturbation.md#choosing-a-tiling-with-many-mixed-blocks),
which only needs singleton exclusion.

We realize **each** desired strict four-change pattern on A in a
separate plane. Such patterns exist by prescribing alternating signs
on four independent slots and perturbing. Given an A assignment a of this
pattern, place the slots at distinct cyclic circle points. The convex
hulls of the positive and negative points meet in their relative
interiors. Indeed any slot belongs to an alternating quadruple by
choosing representatives from each of the other three sign runs.
The two diagonals intersect strictly, giving a dependence with the
prescribed signs on those four columns. Add these dependences over
the slots and divide each coefficient by a at its slot to obtain
positive weights annihilating a.

Fix generic B weights with moment rows surjective on the assignments
vanishing on A (weight three independent slots modulo A heavily,
since any three distinct circle columns are independent). Lift the prescribed a to a joint assignment killing
the three B moments. Together with a generator of the one-dimensional
kernel of those moments among assignments vanishing on A this spans
a plane. Its B restriction has rank two provided the B moments and
vanishing on B cannot accommodate this a via a vector supported on
A alone. Equivalently a must be nonzero on the intersection of the
two rational length spans. This is obtained by an arbitrarily small
perturbation of a within its open sign chamber, **before** choosing
its A weights. In this plane every nonzero restriction has exactly
four changes by [chord separation](cyclic-moment-rank.md) and variation. This construction
alone suffices, without generic A moment assumptions.

Apply [the augmented tests](zero-perimeter-perturbation.md#reinserting-zeros)
to each of these finitely many planes. Every B slot is visible.
Every B corner has some agreement by the no-negative-multiples test.
At a retained mixed star each A corner therefore disagrees in the
chosen A pattern, since otherwise it agrees universally and some
test has at least two agreements. A repeated A corner likewise cannot
agree. The retained interior star correspondence is the one in
[winding](winding-and-blocks.md), and exceptions cost O(R) for the
finite union of tests. At least one retained mixed star exists because
each complete mixed block supplies a change-of-species gap at an end
or at an internal bank junction, giving such an interior star outside
the collar, with bounded multiplicity. This proves part 2.

## The pentagon restriction

For a rank-four pentagon write r for its unique relation up to scale.
A gap is forced precisely when the sign word alternating except at
that gap, multiplied entrywise by r, has all nonzeros of one sign.
Indeed this is exactly infeasibility of the single relation in that
open orthant. The forced gaps form a cyclic interval, possibly empty.
Between consecutive nonzero positions of r the permitted parity on
the support changes relative to ordinary alternation only in the
interval containing the exceptional gap. This interval is unique if
it exists, since r has at least two nonzero positions. For a repeated
length the support is two positions and the forced interval has even
length, two or four.

Use the counting conventions of [one-sided winding](rank-eight-one-sided-winding.md#counts-without-a-run-bound).
Assume first just one forced corner. There is no length repeat. A
whole AB match would have both endpoint corners forced, impossible.
A whole AA match uses the same slot. Matching its endpoints without
exchange would require both endpoint corners forced as well, so it
must exchange endpoints. Two adjacent whole matches give three
consecutive A corners. At a full star this rules out a triple but
a higher degree needs care. In fact at least one of these three
corners is unforced, so has an agreement on some test. The retained
turn formula then requires exactly a full triple or two native T
corners, both impossible. Hence U_A ≥ 3A up to boundary errors, in
the notation of the counting proof. We have

    3A ≤ U_A ≤ 2H+L−U_B ≤ 3H ≤ 3A+3(6−n)B.

Thus n=6 and U_B=O(R), with no whole AB matches except O(R).
Every complete mixed block must either be a whole AB match or have
an unmatched B side, contradicting the quadratic mixed-block count.

Suppose exactly two forced corners, no repeats, and no A-only one-T
relation. Index slots 0,1,2,3,4 so only the corners 01 and 12 are
forced. Slot 1 is the only one eligible for whole AB or endpoint-
preserving AA matches. Among 2,3,4,0 all whole matches are AA with
endpoints exchanged. Two consecutive such matches along this path
are impossible by the same turn and supplementary argument (their
middle corner is unforced). Thus at most two of the four match whole.
Since every one-T block uses B,

    2A ≤ U_A ≤ 2H+L−U_B ≤ 2H ≤ 2A+2(6−n)B.

Only n=6 survives, with equality up to O(R). All stars now have
minimum valence except O(R), by the corner count. Typical A copies
have 1 matched and two nonadjacent matches on the four-slot path.
All nontrivial blocks have one or two internal T's, with a sole B
side on each one-T block and none on a two-T block. This holds away
from O(R) side incidences: h≥3 complete blocks pay h−2 in the
inequality, clipped nontrivial blocks pay h up to boundary errors,
and U_B−L bounds extra unmatched B sides. We can reason locally on
these bounded blocks, discarding bounded neighborhoods of exceptions.

At a T with two native A corners, a mismatched spoke would place
both corners between unmatched slots. Among typical A copies the
only possible adjacent unmatched pair is 34 (the other two possible
unmatched sets are 30 and 24). Repeating 34 is forbidden. A matched
spoke exchanges endpoints only at the cost of consecutive supplementary
angles. Thus it must match 1 without exchange, and both bank sides
are the same slot 0 or the same slot 2. In particular these T's
cannot be consecutive on a bank, since the intervening side would
need forced corners at both ends.

A two-T block would therefore have two sides on each bank, with equal
lengths within each bank. Equality of bank sums then forces a simultaneous
break. A one-T block with B long would have a pair of A bank sides as
above. Their outer corners are unforced, impossible at the mixed end
stars. Hence every surviving block with a mismatch is one-T with B
short. Its two A sides each have a native corner at a mixed star,
one at the internal bank junction and the other facing B at an end.
They must therefore be slots 0 or 2 since 1 is paired whole. This
leaves both 3 and 4 matched, impossible. The contradiction proves
part 3.

The exclusions depend on the existence of the stated mixed-block
tiling, without assuming bounded runs in it. The cases of three or
four forced gaps, two forced gaps with repeats or special sums, and
two pentagons are left open by this count.
