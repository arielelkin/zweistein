# Two supplementary pairs with a separation

18 December 2026. **Internal proof awaiting review.** Under the
[rank-six four-mixed-row hypothesis](pentagon-angle-rank-six-mixed.md)
for two pentagons, suppose the half-weight rows have disjoint support.
If on at least one pentagon the two labels belonging to the two
supplementary pairs are nonadjacent, there is a doubly periodic
alternative with at most eight native faces per translation cell.
No metric realization is asserted. The proof uses no search.

## Inventory

The two unit triples A,B and the supplementary pairs X,Y partition
the ten labels. Write A for PPQ and B for PQQ. Each of X,Y has
one label of each species. The rational-mass row space has dimension
five and is spanned by the four indicators and the P row. A nonzero
within-group P minus Q entry difference in an integral row forces,
if the row is nonnegative, at least one whole species and hence mass
at least three. Thus the stars are A, B and straight fans X or Y
(possibly two fans at a full vertex), with one further possibility.
The full row X+Y in alternating cyclic order has no consecutive
partners. Call it a cross. Its cyclic adjacencies are precisely
all four choices of an X label with a Y label. The doubled rows
2X,2Y always split into two consecutive fans. Both X and Y occur
as fans after splitting, by the support hypothesis.

Use the term **seam** for the ray between partners of a fan.
An end at a triple can never meet a straight sector. Call a side
joining two triples plain. In particular a plain side runs from
triple to triple even if facing a subdivided bank. A side from
a fan label to a triple is an arm. At a cross, two arms facing
one another must agree in length and end color. Two P arms must
end at A, two Q arms at B, and these must use distinct indexed
labels there. The same rules apply at a seam of two arms.

## Both separated

Each tile has one plain side. On P, either both X,Y have arm
targets AB and the plain side is AA, or one has AA and the other
AB and the plain side is AB. Interchange A,B for Q.

At a cross the P-P ray consumes one A from each P target list
and Q-Q one B from each Q list. The remaining P and Q targets
must agree as multisets for the two mixed rays. This requires
both plain sides AB and leaves one A and one B per species.
If P X has targets AA, Q Y must then have AB and Q X has BB.
But this precludes an X seam anywhere. Thus no cross occurs.

All seams end at triples. A triple can receive two seams
sharing a sector. We handle this first, without a density
assumption on such triples.

### A double seam

Suppose A receives two seams, interchanging colors and species
if necessary. Both rays use the sole Q sector. Its neighbors
are X and Y, one each, so Q has plain BB and both arm lists
AB. Use these two observed seams as indexed gluings. At A
they join Q separately to each P sector.

* Suppose P has plain AB. Name the P label with arm list AA
  X and the other Y. The P sector between X and Y uses Y
  for its seam, and the other P sector uses X. Hence the
  remaining ray at A matches plain AB to the unused X arm
  from the first P sector. This arm really continues to B
  by the Q X arm, since every X seam must end at A and
  uses the A arm on Q. Thus plain AB has the length of the
  proposed combined X side. Match them. At B this joins P
  to the Q sector adjacent to X. Reverse-pair the plain BB
  loop and the combined Y loop. They link the two Q sectors
  and join P to the Q sector adjacent to Y, respectively.
  The links are circular and the two self-pairs are at B.
  The ordinary realization below applies.
* Suppose P has plain AA. Both combined sides are BB loops.
  Reverse-pair all four loops. At A the plain AA joins the
  two P sectors, and at B the plain BB joins the Q sectors
  while the two combined loops join P to distinct Q sectors.
  Here the one and three self-pairs at the respective colors
  require a separate sheet choice. On two sheets glue the
  X seam across sheets and the Y seam within sheets. Index
  each loop copy by its sheet at the initial end and glue
  it by reversal to the opposite copy. At A the X seam
  and plain AA each switch sheets. At B the combined X
  loop has terminal sheet opposite to its initial sheet,
  so its reversal to the opposite copy induces **no** switch
  between sectors. The other two B loops each switch once.
  Thus both links lift with even parity. Interior points of
  the combined sides have straight banks, and the flat
  surface conclusion below applies.

### No double seam

There are asymptotically two seams per P tile, and one triple
of each color per P tile by counting indexed corners. Each
triple now receives at most one seam. Thus for any fixed
radius there are disks of that radius where every triple receives
a seam. Indeed in a large disk the discrepancy is at most linear
in its radius by the bounded tile areas and diameters, and deleting
fixed neighborhoods of exceptions leaves such a disk. Work well
inside one such disk, needing only boundedly many side lengths.

Choose X to end at A and Y at B, exchanging names if necessary.
This choice is possible as follows. If one pair has only one
possible target (including length constraints), its seams already
use all but perimeter order of that target. The same disk argument
gives the specified assignment there. If both pairs have both
targets, all four arm lists are AB, and choosing any A seam fixes
the name X. In this last case take a B seam of Y, which exists
locally since an X seam at A uses both X labels and the other
arms of these labels go to B. At that B the X seam cannot occupy
those ends, so the seam is Y.

Glue the selected seams. Keep the two plain sides and the two
combined sides formed by the remaining arms across their fans.
The local matching at each chosen triple after deleting its seam
has four ends, from two sectors. They pair across sectors. We
detail why the far colors and lengths may be taken from this
single assignment.

* With the fixed assignment a possible choice between two arms
  on one species for a seam is confined to its target color.
  Both options have equal length if both occur, fixed by the
  opposite arm. Thus the combined side has fixed length and
  colors. Its end on the variable species may belong to a
  different native sector only at the target, where we choose
  the assignment from the selected occurrence.
* If both pairs have both targets, A has a plain AA loop and
  the combined Y loop, B a plain BB loop and the combined X
  loop. At a chosen A seam the remaining Y arms really do
  belong to combined sides of this length because each Y fan
  there uses its other arms as the B seam. Likewise at B.

With zero or two AB sides the local pairings synchronize
automatically. With four, both plain sides are AB, P has an AA
arm list and Q a BB list, so the seam targets are fixed.
Choose across a common matched ray as in the
[rank-seven argument](pentagon-angle-rank-seven.md), which fixes
the complementary pair. This works also for a combined ray, as
the indexed end on the other species is fixed when one end
admits two sector assignments. The two chosen seam assignments
can be used simultaneously since X and Y are disjoint.

## P adjacent, Q separated

Write M for the P side XY and cX,cY for the triple targets of
the P arms. The list is AA or AB up to naming. Q has arm lists
AB,AB with plain BB, or AB,BB with plain AB. In the latter
case call its B label between X and Y B0 and the other B1.

An M facing an arm from a fan or cross point must end first.
Its far endpoint is a fan with the corresponding Q partner,
whose arm continues against the original arm to a triple.
The other arm of this partner forms a direct seam with the P
arm at that endpoint. In particular if M faces a Q arm, the
two Q arms at the terminal triple end at distinct B labels.
These statements use that neither an arm endpoint nor a triple
can be in a straight fan, and that Q has no XY side.

### Crosses

At a cross the Q-Q ray uses B on each Q label. Inspect the P-P
ray.

* Two outer arms would put both M sides against Q arms, requiring
  both Q lists BB. Indeed an M starting at P X against Q Y
  continues through Q Y, so both Q Y arms must go to B.
* If M from P X faces the P Y arm, the other M starts at P Y
  against Q X. Thus Q X has BB, and its direct seam at the far
  endpoint forces cX=B. But then the P X arm faces Q Y at B,
  which with the Q-Q ray also requires Q Y to have BB. The
  reversed case is identical.
* If M faces M, the P arms meet the remaining Q arms crosswise.
  With Q lists AB,AB this forces cX=cY=A. At the B reached on
  the Q-Q ray the two other Q ends are plain BB, whereas both
  P ends are plain BA, impossible. With Q X having BB and Q Y
  having AB, one gets cX=A,cY=B. No direct X seam is possible.
  An X seam using M would have to continue to B through Q Y,
  leaving its other arm to form the Y seam at B, also impossible.
  This contradicts occurrence of an X fan.

### Types of a P tile

There are now just three types.

* D uses direct seams on both arms. The unused Q arms join
  across M to form a combined side.
* I_X uses M at its X seam against a long Q X arm, continued
  on the P bank by a short Q Y arm. The long length is M plus
  the short length. These arms end at distinct B labels.
  The other Q Y arm forms the direct Y seam. The P X arm and
  remaining Q X arm make a combined side.
* I_Y exchanges X,Y.

Every native arm participates exactly as recorded, since a Q
label belongs to just one fan. In particular every remaining
ray after accounting for the direct seams and the Q-Q contacts
of I types runs along a plain side or a combined side on each
bank. In making a quotient for a single type we keep the three
plain sides and one combined side. The direct seam and the
Q-Q contact, when present, specify internal pairings at the
triples. In I_X the long Q X arm is glued by arclength to M
followed by the short Q Y arm, with the direct Y seam gluing
the two tiles at the break. This uses just one indexed Q face,
possibly meeting itself. The X fan lies inside the combined
side. The reversed description applies to I_Y.

### Selecting one type

1. Suppose cX=cY=A. With both Q lists AB, all combined sides
   of I types are AA, and those of D are BB. Thus the two
   P plain AB sides at B would have to meet one another on the
   same sector. With Q X having BB, only I_X is possible.
   The short Q Y arm goes to B0 and the long arm to B1, so
   this choice is fixed. The four remaining sides are AB,
   and agreeing on one actual matched ray synchronizes all four.
2. Suppose cX=A,cY=B. With Q X having BB there is no direct X
   seam, and I_X would require both Q Y arms to B, impossible.
   With both Q lists AB, D and I_Y are possible. Each leaves
   a combined AB, while the plain sides are AA, AB and BB.
   The plain AB must match a combined side, so its length
   equals that of an occurring type. Choose this type.
   At A the AA loop pairs its ends between the two P sectors.
   At B the BB loop pairs its ends between the two Q sectors.
   In D the direct Y seam and combined end on Q X use distinct
   B labels. In I_Y the Q-Q contact joins distinct B labels
   and the combined end is P. Thus at each triple the three
   rays join the three sectors in a cycle.
3. The remaining case has cX=A,cY=B, Q X with AB and Q Y
   with BB. Plain sides are AA, AB, AB. The combined side
   is AA for I_X and BB otherwise. The plain AB sides must
   match, fixing their equal lengths and pairing P with Q B1
   at B. Consequently any direct Y seam uses B0. For D the
   combined BB joins Q B0 to Q B1, so reverse-pairing this
   loop completes B. For I_Y the Q-Q contact joins B0 to B1
   and the combined BB joins P to B0, again reverse-pair it.
   In both cases pair the AA loop by reversal, with the X seam
   at A. For I_X the Q-Q contact and Y seam complete B,
   and at A the combined loop joins the X-adjacent P sector
   to Q. Reverse-pair it and the plain AA loop. These give
   circular links in all cases. Choose any occurring type.

## Realization

Except for the separately realized four-loop double seam above,
use two sheets as in the [eleven-slot gluing](angular-rank-seven-eleven-pure-pair.md).
All specified internal gluings are within each sheet, including
the subdivided long side in an I type. All combined sides have
both ends in the same sheet. At each triple the specified
matchings link the three original sectors in a cycle. The
remaining four sides have at most two loops at each color
(in the adjacent case also directly from the lists).
Their loop matchings pair each to itself by reversal or two
bijectively. A reversed self-pair is realized across sheets.
Their total count is even. If needed, toggle one distinct AB
pair across sheets to make both link parities even. If there
is no AB pair, in the separated case each color has two loops
so its parity is already even. Thus every link lifts with angle
2π. All straight breakpoints are flat by arclength gluing,
including where two breakpoints coincide. The compact flat
surface gives the periodic alternative by taking a component,
its orientation cover if necessary, and its Euclidean universal
cover, as in the rank-seven argument.

The proof leaves the case of two adjacent XY sides open, along
with supports of other shapes and lower ranks.
