# Review of bounded banks for equal-inventory pentagons

18 December 2026. **Valid.** I checked the [finite-list implication](../lemmas/three-angle-pentagon-bounded-banks.md)
using the reviewed star inventory, supplementary escape and
finite-angular-signature results. No repairs needed.

I checked the enumeration code and reran

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-pentagon-star-inventory.py --details
```

As a cross-check, the persistent normalized stars printed by the
inventory determine all possible half-fans directly. Take precisely the
integer rows (an integer normalized full row also sums to one).
With angle indices 1,2,3 in increasing order and endpoints in the
printed order, the surviving entries give

| inventory | endpoints in degrees | half-fan indices | bound |
| --- | --- | --- | --- |
|113|60,120,120 to 90,90,120|12|3|
|122|0,90,180 to 60,120,120|13|3|
|122|0,90,180 to 90,90,135|22|2|
|122|60,120,120 to 90,90,135|12|3|
|131|0,120,180 to 60,120,120|13|3|
|212|0,180,180 to 90,90,135|12|3|
|212|90,90,135 to 90,120,120|11|2|
|221|90,90,135 to 90,120,120|11|2|

At isolated angles in order of increasing smallest angle, direct
partitions of 180 give {12,111}, {12}, {}, {11}. For the first entry
both neighbors of the unique 120 must be 150, leaving the two 60
adjacent. The unique word follows up to dihedral symmetry.

I tested infinite banks, contacts stopping early, and coincidences of
star equations at special parameter values. Any portion interior to a
native side must have opposite contacts covering a neighborhood along
the line. A join there consumes a half-fan on the opposite bank, so
every internal side has both ends among half-fan angles. With a single
supplementary pair of distinct values, the singleton cannot repeat on
a side, and two repeated-value sides cannot join. The argument applies
even with one copy each of both angles, when neither side is possible.
Right-angle joins cannot bound any internal side. Rays and lines
would violate these same tests. Unintended stars at nonexceptional
crossings are removed in the forward witness by angular purification.

For the revised exact short-sum statement I checked both transfer
directions. In a continuous entry either metric admits the same
persistent stars after purification, with a doubly periodic witness
purified on the torus in the periodic case. The bound applies in both
directions, precluding even a periodic uncut line and hence removing
all lap equations. Inclusion of bounded sums suffices from source to
target. Exchanging the metrics gives equivalence under equality of
signatures. The entry equations, exclusions and word order can be
imposed by the semialgebraic angle tests in the cited theorem.
No rational-kernel sampling is required. Actual computation of
this finite list and deciding its members remain open.

## Continuous profiles and bank options

**Valid as necessary tests.** I also ran and checked

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-pentagon-bank-options.py
```

Each surviving continuous line has exactly two normalized persistent
rows, the full triple divided by two and the half-fan. The only possible
full rows are the triple and twice the fan. Thus the triple, fan and
two dihedral words suffice for the angular port data. The program
takes simultaneous permutations of angle labels, independent dihedral
actions on the words, and species exchange. To cross-check, the two
entries with a uniform triple have one arrangement each of two
separated supplementary singletons among three equal angles. The three
other non-right-fan entries have the singleton supplementary angle
flanked by both copies of the non-fan angle, fixing the word.
The three right-fan entries each have two separated right angles,
a singleton and a repeated angle. Up to reflection, the singleton
lies in either the one-slot gap or the two-slot gap. This gives
three unordered pairs per entry. Hence the five profile counts are
2,3,3,3,3, summing to fourteen. This relabeling preserves incidence
tests. Geometric realizability must still be checked in the original
angular domain.

I checked the enumeration of indexed directed rays, both signs
per corner, recursive extensions by the only possible two-corner
half-fan, and the far endpoint test including a flat sector. At a full
triple all three emitted blocks start at simultaneous endpoints.
The discarded one-sign relations contradict positive lengths.
Proportional prefix differences or a zero prefix difference force an
earlier simultaneous endpoint. Primitive sign and gcd normalization
therefore cause no false rejection. The five respective replay counts
(configurations, configurations allowing three zero differences,
distinct nonzero relations) in printed profile order were
(1728,52,133), (1536,96,790), (768,96,368), (756,60,425),
(720,48,461). A zero difference does not certify geometric realization,
and separate relation possibilities at rays need not coexist.
No claim of sufficiency, independent full count regeneration, or review
of the separate double-acute cancellation proof is included here.
