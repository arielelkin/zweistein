# Unequal three-angle cases with short metric signatures

18 December 2026. **Internal proof, pending review.** No novelty claim.
Use the case indices and hypotheses of the
[unequal inventory](three-angle-whole.md). In cases 1, 7, 8 and 9,
even allowing arbitrary partial contacts, finite short-sum signatures
determine existence of a plane tiling and existence of a tiling with a
nonzero translation. A cutoff of three summands on either bank suffices
except in case 8, where we use 23. In particular these cases reduce to a
finite effective list of algebraic pairs. This does not decide the list.

Use letters 0,1,2 in increasing angle order. In case 1 they are
36°,108°,126° with words 02222 and 11111. The straight fans are five
0s or two 0s and one 1. In a straight block cut at simultaneous
endpoints, internal native sides of a bank must have both endpoints in
straight fans. Only 11 can do this and two such sides cannot join since
two 1s exceed a half-turn. Thus banks have at most three sides.

Cases 7,8,9 have angles 3,4,5 in units of π/7. Only 01 is a straight
fan. In cases 7 and 9 the words are 02022 and respectively 11112 and
02112. Again only 11 can be internal and two cannot join.

## Case 8

The words are P = 00222 and Q = 02112. Internal sides alternate
between the unique 00 of length A and the unique 11 of length B.
At any join between consecutive internal sides the transverse sides
02 of P and 12 of Q meet along a ray. Both end at 2, which cannot
belong to a straight fan, so their lengths agree.

All P sides have length less than 5A. Indeed starting at the base 00
the headings in π/7 units are 0,4,6,8,10. Projection on heading 0
bounds each other length by A/sin(π/14), less than 5A by strict
concavity of sine on [0,π/6] and the chord from zero to π/6.

If either bank contains at least four internal sides, some internal 11
has an internal 00 on each side. Thus both 12 lengths are below 5A.
Starting from 11 the headings of Q are 0,3,5,9,11. Projection on
heading 0 bounds each 02 length by

    (B + 10 A cos(3π/7)) / cos(2π/7) < 10(A+B),

using cos(3π/7)<1/2<cos(2π/7). All other lengths also obey this bound.

For each finite bank write its internal list as k pairs of total A+B
and at most one extra side. The two terminal sides (one if there
is only one side) and extra side have total less than 21(A+B).
Consequently the pair counts differ by at most 20. To get the stated
cutoff, sharpen the estimate using cos(3π/7) = sin(π/14) < 1/4
(by sin x < x and π < 7/2). Each length is then below 5(A+B),
so the difference is at most 10. Cancelling paired counts leaves
at most 23 native sides per bank. When neither list has four internal
sides, at most five native sides per bank suffice directly.

In a periodically stabilized line block both banks alternate
cyclically, so each has identical counts of both indexed slots per lap
by the equality of the original lap totals. This needs no extra relation.

## Implication

Record the truth values of all equalities of sums of one to the given
cutoff of indexed lengths with repetition. Identical signatures transfer
all finite blocks and lap totals in either direction by cancellation.
The [bank transfer theorem](bank-length-deformation.md) applies, after
taking a [rank-two witness](unrestricted-one-to-two-periods.md) for a
period. Hands are arbitrary throughout. The fixed angles have algebraic
unit directions, so algebraic sampling of each realizable signature
follows as in [finite angular signatures](finite-angular-signatures.md).
No bound on actual bank size in case 8 is needed.
