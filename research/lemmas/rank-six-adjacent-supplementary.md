# Two supplementary pairs with both middle sides present

18 December 2026. **Internal proof awaiting review.** Under the
[separated lemma's](rank-six-separated-supplementary.md) hypotheses
except that X and Y are adjacent on **both** pentagons, the same
periodic conclusion holds (at most eight native faces). Use that
lemma's inventory, including the occurrence of both fan types and
the definition of cross. No search or claim of metric realization.

Call XY the middle side, of length p on P and q on Q. Write PX for
the P arm from X to a triple, and likewise PY,QX,QY, also using
these symbols for their lengths. The ordered targets of PX,PY
are AA or AB up to naming. Those of QX,QY are BB, AB or BA.
For AA on P the two plain sides are AB,AB meeting at the B
sector. For AB on P they are AA and AB, with AA joining the
two A sectors. The reversed description applies to Q.

Split doubled or juxtaposed fans as before. If p=q give priority
to every whole P and Q middle-side contact with X at X and Y at Y.
These contacts form disjoint dimers, and at each endpoint the two
corners can be split off as partners. Any remaining corners at that
point form the complementary fan if present.

A fan has zero, one or two middle sides on its internal seam.
Write K0,K1,K2 respectively. K0 means the two arms match in target
and length. K2 with p=q is a dimer seam. K1, say at X with PX
against the Q middle, forces that middle side to end first. Its
Y endpoint must continue along PX through a P partner. The new
bank uses either PY (the new seam is K1 with QY against the P
middle), or the P middle (new seam K0). Iterate until an arm exits
to the triple, necessarily at the end of PX. There are finitely
many steps by the minimum length. Thus PX must exceed an arm
of the same target, either PY or QX. Exit through QX requires
another K1 with QX against the P middle, by the last joint.
The corresponding statements hold with labels or species exchanged.

## Eliminating or using K1

* For P with targets AB and Q with AB or BA, no K1 is possible.
  The only exit is the other species at the same label, which must
  in turn be strictly longer than the starting arm.
* For P with AA and Q with AB, QY has no possible exit. QX could
  exit only through PX, forcing a K1 on PX. Its first joint must
  use PY since Y has no K0, requiring the impossible K1 on QY.
  Thus neither QX nor PX can be the arm of K1. Finally PY would
  have to exit through PX, requiring K1 on QX.
* For AA and BB, no K0 exists. A K1 forces, after renaming,
  PX = q + PY and QY = p + QX by the first joint and its seam.
  The two P arms thus meet at A along a subdivided contact and
  the two Q arms likewise at B. At that A the four plain AB
  ends match each other. Each P plain must match Q because
  the Q ends are on one sector. Use these same matches at B,
  where both P ends are on one sector. Glue PX to the Q middle
  followed by PY and QY to the P middle followed by QX, each
  starting at its fan. This closes both fans by straight contacts
  and at each triple links all three sectors cyclically. These
  instructions on one P and Q specify distinct-side gluings
  even where sides on one face meet each other. The resulting
  flat quotient suffices.

This exhausts the possibilities by exchanging species and colors.
Henceforth assume K1 absent.

## Crosses and unequal middle lengths

At a cross an arm cannot face a middle side. Otherwise the bank
continues against the arm through one or more middle sides and
must exit through an arm. Its last joint needs K1. Consequently
arms pair to arms at the cross and middle sides to middle sides.
The four adjacencies alternate these two kinds.

For AB and AB, X arms have target A and Y arms B, impossible.
For AA and AB there is just one B arm, also impossible. For
AB and BA a cross must match PX with QY and PY with QX.
At the A reached on the first ray, the plain AA ends must
pair to each other and the two plain AB ends therefore agree
in length. Use the same matches at B with BB paired to itself.
For AA and BB a cross matches PX to PY and QX to QY, leaving
the four plain AB ends matched between species at A, as in the
K1 proof. In either cross case make one indexed cross, retaining
its arm pairings and pairing the P middle side to itself by
reversal and similarly for Q. This gives exactly the other two
cross adjacencies in the AB and BA case. In the AA and BB case
instead pair the two middle sides to each other, X to Y and
Y to X. Their lengths agree since at the actual cross they face
each other and no K0 or K1 is available to continue the shorter.
The cross link thus has the prescribed order, and the triple
links have three distinct pairwise sector adjacencies. The two
self-pairs at the cross when present give even parity there.
Use the parity construction below on the two triples.

Now assume no crosses. If p and q differ, a K2 at X requires
K0 at Y since the first endpoint along its seam must continue
on the other middle side of a fan. Likewise with X,Y exchanged.
Thus for AB and BA or AA and BB, which forbid K0, equal lengths
and dimers are mandatory. For AA and AB a Y fan requires either
a dimer or K0 at X. For AB and AB unequal middle lengths
require at least one K0. These statements need no bound on a
chain of consecutive middle sides.

## Plain and combined sides

With no K1 or crosses, an arm either matches its partner at K0
or joins that partner end to end across a K2 fan, giving a
combined side. Thus the remaining triple rays match plain or
combined sides by length and opposite color. Indeed all intervening
breakpoints on those banks are precisely K2 fans.

**AB and AB.** The two plain AB sides must agree since any
combined sides are loops. If p=q form a dimer. Its combined AA
and BB loops and the native AA and BB loops each pair to
themselves by reversal. At A the native loop links the P
sectors, the combined loop links the X-adjacent P to Q and the
AB pair links the other P to Q. Similarly at B. If p differs
from q choose a K0 label, say X, using the symmetric argument
for Y. Replace the AA combined loop by the direct X seam and
retain the BB combined loop. Use the middle-side construction
below.

**AA and AB.** The Y arms always give a combined AB. The Q
plain BB loop pairs to itself. There are four AB ends per
triple, the two P plain sides, the Q plain side and the combined
side. At A choose a K0 occurrence of X if available. Otherwise
both X arms at A are ends of the combined AA loop and pair to
one another. In the former choice they actually meet along the
direct seam. This accounts for both X arms at the chosen A.
Follow any matched AB ray to B, fixing the complementary AB
pair as well. This gives circular links from actual occurrences.
With X direct use the middle-side construction below, otherwise
use dimers (then p=q).

**AB and BA.** Use dimers. Both combined sides are AB and the
plain AA and BB loops pair to themselves. Synchronize the four
AB ends by following one matched ray as above.

**AA and BB.** Use dimers. All six sides are AB, alternating
around the resulting hexagon. At A and B the actual matches show
that every length occurs evenly, and a length occurring just
twice cannot occupy adjacent edges (its matching is forced
at both ends, and adjacent ends at one corner cannot match).
Pair each length avoiding adjacent edges. For four equal edges
list the four in cyclic order and match opposite positions on
this list, and for six use opposite edges. This makes a cycle
on the three sectors at each color since none pairs to itself.

## Middle sides and parity

For the choice X direct and Y combined, use two sheets. Within
each sheet glue the X arms. The two middle sides in that sheet
then make a straight bank P followed by Q from Y to Y. Glue
the two sheets' banks by arclength in opposite orders, so a
P end faces a Q end at both Y endpoints. Their X breakpoints
are flat, whether coincident or separate. The Y combined side
thus goes from sheet i to sheet 1−i. If choosing Y direct
interchange X and Y. With dimers instead work within each sheet,
so both combined sides have zero sheet change.

For completeness use the [two-sheet parity calculation](angular-rank-seven-eleven-pure-pair.md).
Label each remaining side copy by the sheet at one end. Glue
distinct matched sides with a free constant bit difference of
copy indices, and reversed self-pairs to their opposite copies.
Across all triple links the sum of switch parities is the number
of self-pairs plus the number of combined sides changing sheet,
modulo two. Each distinct matching contributes its free bit twice
and every indexed end contributes its sheet offset once.
Internal direct seams make no change. In the dimer cases six
remaining sides give even parity. In the direct X or Y construction
five remaining sides and one changing combined side again give
even parity. For crosses four plain sides remain and both cross
and triple parity sums are even separately. Toggle one matched
AB pair if needed to make both triple parities even. Each link
therefore lifts with total angle 2π. All bank interiors are flat
by the straight fan condition. Taking a component and if needed
the orientation cover gives at most eight native faces on a flat
torus, whose Euclidean universal cover supplies the tiling.

Together with the separated lemma this treats disjoint half-weight
supports only. The argument does not supply a partition for
overlapping rows, pure rows or smaller minimum supports.
