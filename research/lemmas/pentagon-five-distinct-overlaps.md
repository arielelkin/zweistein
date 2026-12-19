# Pentagon pairs with distinct lengths in each word

18 December 2026. Synthesis of the linked results. The closing rank
argument below is new to this draft and awaits independent review.
No priority claim or new example.

Take genuine convex pentagons with five distinct side lengths each,
arbitrary reflection and contact rules as in the main problem, and
omit consecutive supplementary angles (which give a singleton
periodic alternative). Require that every equality between nonempty
lists of lengths within the stated cutoff **combined** is a permutation,
allowing repetitions. Then the following rows admit a finite signature
reduction preserving both plane tileability and existence of a
translation-periodic tiling. This is not a classification of the
finite lists. Use P=AXBCD in the table for four and five shared
lengths.

    shared    Q representative(s)                    cutoff
    0,1,2     all                                     20
    3         all                                    160
    4         YABCD, YACDB                           160
    4         YADBC, YADCB, YCBAD                     32
    4         YABDC                                 2000
    4         YCABD                 computable, unevaluated
    5         XABCD                                  160
    5         XADCB                                   32
    5         XABDC                               100000
    5         XCABD, G contains a weight-two bit    2500
    5         XCABD, rigid angular signature         none

For 0–2 shared, the [short rank corollary](short-sign-cutoff.md)
applies with p=10 and formal rank at least eight. For three use
[three shared](pentagon-three-shared-cutoff.md). The 160 and 32
rows at higher overlap use [common flanks](pentagon-common-flanks-cutoff.md).
For clarity the flank words for YABCD, YACDB and XABCD respectively
are BCDAX/DCBAY, AXBCD/BYACD and BCDAX/DCBAX. Use
[flank swap](pentagon-flank-swap.md) for YABDC,
[one-sign cycles](pentagon-complement-cycle.md) for YCABD,
[four-level rays](pentagon-flank-depth.md) for XABDC and
[parity transport](pentagon-corner-parity.md) for the indicated
XCABD discrepancy condition. The shortest stated cutoff need
not be optimal. Rows 0–2 also have a separate
[single mixed relation extension](pentagon-two-shared-cutoff.md)
when precisely two labels are shared and a further mixed relation
is present under its hypotheses.

The following gives an elementary check on the coverage. With four
shared lengths, rotate the private slots into the displayed X and
initial Y positions, and choose reversal of Q so its second label
is lexically smaller than its last. The twelve suffixes in the
seven classes up to reversal, label renaming and species exchange are

    ABCD BADC
    ABDC ACBD BACD BDAC
    ACDB
    ADBC BCAD
    ADCB
    CABD
    CBAD.

With five shared, start Q at X and take the same reversal convention.
The four classes of suffixes are

    ABCD ACDB ADBC BADC BCAD
    ABDC ACBD BACD BDAC CBAD
    ADCB
    CABD.

These lists can be checked by the following direct algorithm. For
each representative, take both species orders. Rotate and reverse
the two words independently, rename the first word positionwise
to AXBCD, and in the four-shared case send the remaining letter to
Y. Retain the indicated normalized second words.

## Angular rigidity for complementary cycles

For P=AXBCD and Q=XCABD the four closing rows on the five common
length labels are independent for **every** genuine angular choice.
Each species contributes its two coordinate rows of unit directions
and has rank two. If the spans intersect nontrivially, a common
nonzero real vector on labels is obtained by projecting each cycle
of directions onto some nonzero linear functional, possibly different
on the two species. For a finite set of distinct points on a circle,
the two largest projections are adjacent in cyclic order. This holds
for any tie breaking. Indeed a maximum involves at most two points.
For a unique maximum the next largest must be one of its two
neighbors by the monotone decrease of projection with absolute
angular distance from the maximizing direction. Equivalently a
superlevel arc through the maximum contains all intervening points
to a runner-up. But these two words have disjoint sets of adjacent
label pairs, a contradiction.

Thus fixing angles fixes the simultaneous length ray whenever it
exists. In particular when the finite angular signature together
with the two polygon sums has full linear rank ten, each such signature
yields at most one pair up to scale and isometry. The angles are
rational multiples of π by the integer equations. Solve the four
closure equations with algebraic unit vectors, normalize perimeter,
and check positivity, distinctness and the signature. This supplies
a finite effective list even with arbitrary additional metric
relations on this rigid branch.

## Remaining obligations

For the permutation-only target of this note the outstanding
arrangement is XCABD with flexible angular signature and discrepancy
space zero or generated by one singleton. Even there the rank result
leaves the angles as the only metric parameters. The parity map may
have a large kernel, since a common potential on the labels integrates
to zero discrepancy. Flexibility therefore does not by itself imply
a nonzero discrepancy.

For a singleton generator represented by X, signs +−+−− and +−++−
in word order have unique agreements CD and AB, respectively.
They can be implemented by the transported test. The next finite
attempt can run the four-level cycle checks with these fixed tile
gaps but replace block comparisons by u, trying all 16 binary masks
u modulo complement. In particular the repeated X belongs to both
species and the sign on X in a block is the same on both species.
The six-label YCABD replay cannot be used unchanged. Intersect tests
when multiple lifts are available. For zero discrepancy no four-change
transported test is possible. One concrete next approach is the
[pentagon budget](pentagon-fault-budget.md). A matched full triple
must be one of the ten triangles of the complete graph on labels.
Each uses two consecutive corners of one species and one corner
of the other. With no such triangle the budget already bounds
nonpermutation blocks, since a nontrivial permutation has at least
two internal T's and any nonpermutation through three entries would
violate the short hypothesis. With such triangles one must pay their
negative units or derive a periodic alternative. Counting only star
multisets loses opposite-end constraints of the matched triangle.

Outside this note, additional independent short equalities can
remove the permutation payment or the transverse requirement that
both unequal starts must end at internal T's. They also allow
nonempty bank sign changes despite a common initial sign. Internal
repeated lengths change possible transverse matches. None of these
broader cases follows by lowering the formal rank in the table.
