# Periodic cells for complementary pentagons with a corner parity

19 December 2026. [Independent review](../reviews/parity-five.md) passed. No new metric
or priority claim.

Take two genuine convex pentagons P, Q with side words 01234, 02413,
five distinct lengths with the same labels on both. Assume that
any equality of two nonempty lists of lengths with at most **2500**
combined terms, allowing repetitions, is a permutation.

**Claim.** If the discrepancy space G of [transported signs](pentagon-corner-parity.md)
contains a vector of weight two, tileability implies existence of
a doubly periodic tiling. The witness may involve any hands, partial
contacts and omission of a species. In fact it suffices to define G
using only the stars occurring with positive limiting frequency in
one witness, for any common subsequence of growing squares on which
the frequencies exist.

Here a star lists its native corners, without a possible straight
sector. Take all assignments of bits m to the ten indexed corners
with even total on each polygon and each specified star. On each
cyclic word integrate the bits to potentials on its labels, by
requiring their successive differences modulo two to be m. Each
potential is unique up to complement. G consists of the sums of
the two potentials, modulo constants. Weight two means a representative
of support size two. For the signature version use the full and half
stars of the [purified angular signature](finite-angular-signatures.md).

## Preparing a witness

First use the [periodic singleton result](pentagrid-pentagon-monohedral-filter.md)
if a species tiles alone, including the case of consecutive supplementary
angles. Also use the [whole-edge result](pentagons-distinct-whole.md)
if there is any whole-edge tiling. Henceforth exclude these possibilities.
For signature G take an angularly purified witness. For frequency G
choose a witness and subsequence as in the claim. All frequencies
are counts per tile, equivalent up to bounded positive factors to
counts per unit area. Choose m witnessing the discrepancy. In either
case we can take a tiling with even m at every vertex.

Indeed for frequency G only finitely many star multisets are possible
by the positive minimum angle. The odd ones number o(R²) in the chosen
squares of side R. Thus arbitrarily large disks avoid them, by packing
disjoint disks of any fixed radius inside these squares. Translate
and take a centered placement limit as in the angular purification.
Every native corner at a limiting vertex is the limit of such corners,
and every corner grouped with one of them at any approximating vertex
also limits to that vertex, after stabilizing the partition on a
subsequence. This uses the finite bound on tiles in a fixed disk and
retention of indexed copies in the placement limit. Hence each limiting
star is a union of even groups and is even.

Exchange the species if necessary so the support pair is adjacent in
P. Rotate, reflect and rename to make it 1,2. The complementary
adjacencies then allow Q to be read as 02413. Set the P potential
at label 0 to zero and choose the Q constant to give precisely the
desired support. Encode the potentials as integers with bit j at
label j. They are r and r XOR 6 for one of the sixteen even r below
32. On each of the two tests t = 10, 26 take the ordinary label
function u = r XOR t. Thus the effective signs around the polygons
use t and t XOR 6 respectively. In P and the rotated Q = 13024
these read 01010 on the first test, 01011 on the second.

Use [corner parity](pentagon-corner-parity.md) through its bound
b = O(R) for complete nonpermutation blocks. Only even m at all
vertices and on both polygons, the two displayed tests and the
length hypothesis are used there. The same count gives O(R)
complete permutation blocks failing equality on either test and
O(R) stars with positive excess. In particular comparisons **at**
native corners use the effective signs, while comparisons **within**
each block use just u, including comparisons between different species.

## Necessary conditions and conditional cells

Apply the limiting star count of [the fourth shared side](pentagon-bank-one.md)
with these two tests. Both species have positive frequency by
[uniform density](two-type-uniform-density.md), and mismatches have
positive frequency by [unequal starts](mismatch-density.md). A full
triple or two-corner half-fan has exactly one counted event per
test, a full quadruple or three-corner half-fan has none, and no
larger stars are needed. The events are corner agreements of the
effective signs, different u across a ray between native sectors,
and at a half-fan agreeing u on the two outside darts.

Use the [mixed-parity](bank-parities.md) star enumeration, endpoint
pruning and all four numbered constraints, with positive proportions
and mismatches. Add the [swap constraints](pentagon-bank-more.md).
The first interior half-fan on a permutation bank starting at an
unequal pair can differ only on test coordinates distinguishing
the two starting labels, by equality on the two tests. All such
differences use u. The arbitrary label cuts use ordinary labels.
These necessary conditions ignore only O(R) block ends or exceptional
stars as in the fourth-shared-side proof. No estimate on the total
incidences of exceptional blocks is used.

Generate cells from the [39 lists](../certificates/pentagon-bank-one.json)
for 02415 by replacing 5 by 3. Apply the 20 label permutations
preserving the unordered pair of unoriented cycles, with corresponding
species exchanges. Retain only cells passing the independent
[gluing check](../searches/bank-parities-check.py) for the actual
words, keeping one per distinct set of angle sums. The 85 systems
use 35 four-face and 50 six-face lists. The blocks comprise 740
whole, 120 two-by-two and 40 three-by-three. The mixed-parity flat
development proof applies to each checked cell, since no opposite
proper prefixes can agree by the short-length assumption and the
checked multiset tests. Thus each angle system is sufficient.

For each r the exact linear real solver with Boolean connectives
imposes the necessary conditions and the failure of every one of
these systems. All sixteen results are UNSAT. This gives the claimed
implication without needing realizability of every formal system.

    r     stars   after endpoint tests
    0       530      263
    2       810      262
    4       810      262
    6       560      466
    8       798      407
    10     3043      280
    12      560      470
    14      818      526
    16      546      456
    18      806      415
    20      806      415
    22      528      410
    24      818      526
    26     3043      280
    28      560      470
    30      798      407

[Replay](../searches/parity-five.py) with assertions enabled in the
repository lock, Python 3.12.16 and Z3 4.16.0, no explicit seed or
timeout. No independent proof trace for UNSAT. Preliminary timed
queries are discarded reconnaissance.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/parity-five.py

This leaves G zero or generated by a singleton outside the weight-two
argument, since two distinct singleton classes add to a weight-two
class. The result also leaves short nonpermutation identities open.
