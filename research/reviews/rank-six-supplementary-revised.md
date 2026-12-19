# Independent audit of rank-six disjoint supplementary pairs

18 December 2026. **Verdict — valid** for the [revised separated proof](../lemmas/rank-six-separated-supplementary.md)
and [adjacent proof](../lemmas/rank-six-adjacent-supplementary.md).
I assume the joint rank is six, neither singleton tiles, an unrestricted
tiling exists and the specified minimum four-row mixed support has
disjoint half-weight supports. The conclusion is an alternative torus
with at most eight native faces.

## Inventory and attempted failures

With normalized weights summing to three and smaller species coefficient
b below one, two weights sum to at least 3−2b, exceeding 2−b. Thus
labels could not be shared. Integrality would force every P multiplicity
where present to be at least two, making total weight at most 2(2−b)
with b at least 3/4. This fails. At b=1 disjoint supports force reciprocal
integer weights and hence two units and two halves. Sizes at least
3,3,2,2 exhaust the labels. Using undoubled pair indicators, the five
independent rational-mass rows exhaust the space. The species shift in
any integer row is an integer by comparing entries in a mixed group.
Nonzero shift would cost at least three. In particular neither an arm
ending early at a triple nor a nonalternating X+Y vertex that cannot
be split provides an exception. Actual support of each doubled pair
forces fans even when witnessed by a full star.

## Separated labels and the repair

A cross consumes one A from each P list and one B from each Q list.
The remaining targets agree only if both plains are AB and the AA
and BB lists occur at the same index, forbidding that fan. Without
crosses, a double seam at A uses both sides of the unique Q sector.
Q therefore has BB plain and its two B arms reach distinct labels.

* P plain AB. In order X A0 Y B A1, the Y seam necessarily uses
  A0, leaving A1 for X. The free A0-X arm cannot be a third seam,
  and every X seam consumes Q's A arm. Its continuation is therefore
  the Q X-B arm, giving the required equality to A1-B. At A the two
  seams and that pairing make a triangle. At B the AB pairing and
  Y reversal reach different Q sectors from P, joined by BB reversal.
  Sheet switches at A and B number zero and two.
* P plain AA. Reversing all loops with both seams internal to a
  sheet would give **odd** parity at each color (one and three).
  I checked the author's repair using copies indexed from P on
  combined loops. X joins P_i to Q_(1−i). Its combined loop starts
  in i and ends in 1−i, so pairing to the reverse of copy 1−i
  identifies the P end to Q in i. This contributes zero switch at
  B. The Y and plain BB reversals contribute one each. At A the
  X seam and AA reversal both switch, while Y stays. The three
  sectors at each color thus close after one circuit. An interior
  break meeting an unbroken opposite side gives π+π, as do
  coincident opposite breaks. Exchanging colors handles a double
  seam at B.

With no doubles the count gives a perimeter-order exceptional set,
sufficient for a fixed neighborhood. With both targets available on
both pairs, following unused X arms forces the Y choice at B since
the unique X arm end there is already occupied on that sector.
For fixed targets the variable arm is fixed in length by the unique
opposite arm whenever used. In the four-AB case the variable end of
each combined side is confined to its own seam color. Following one
actual matched ray fixes its two labels at each end and hence the
remaining pair, without coupling the two variable assignments.

With only P adjacent, I checked the middle against an arm. The arm
must outlast it, and the Q continuation ends simultaneously because
both far ends are triples. When opposing Q these are distinct B
labels. At a cross two outer P arms on the P-P ray require two BB
lists, and one outer arm forces the second BB via the direct seam.
Two middles force either incompatible plain colors at B or an
unavailable X seam. In D and I the remaining sides respect the
three target cases. In particular for AA, AB, AB plains the plain
AB match occupies B1, so a direct Y seam must take B0. For I_X
the Q-Q contact and direct Y seam use separate rays, the P sector
meeting both Q sectors via Y and the plain AB. In all choices the
remaining loop reversals have even total parity and an AB pair
can toggle both colors if needed.

## Both adjacent

I tried long middle chains and unequal middle lengths. Against an
arm the chain exits before exhausting its finite length budget.
Starting from PX, possible exits are PY or QX by alternating species
and index. The former needs a K1 on QY at the last joint and the
latter one on QX. For AB against AB or BA, exit through the same
species is excluded, and the opposite exit demands reciprocal strict
decrease. For AA against AB, QY has no exit, and a K1 on PX would
immediately require one there since Y forbids K0. This rules out
QX then PY. For AA against BB there is no K0 and the first joint
forces both short equations. The remaining plains match across
species because the Q ends at A share a sector and likewise P at B.

Without K1, an arm at a cross facing a middle cannot exit. Opposed
arm targets rule out AB against AB and AA against AB. In AB against
BA both middle reversals switch at the cross and cancel. In AA
against BB crossed middles must agree since continuing the shorter
needs K0 or K1. With no cross, a K2 of unequal lengths forces K0
at the other index by inspecting its first break. Equal-length
aligned dimers can be prioritized at both ends because the remaining
sectors have mass one. I checked the no-cross assignments including
six AB sides. There a forced repeated pair of multiplicity two
cannot be adjacent around the dimer. Opposite positions among four
or six equal sides cannot be adjacent either. These matches force
triangular links by degree two without self-incidence.

For direct X the two opposite-order middle banks change sheet on
the Y combined side. Thus the five remaining sides contribute an
odd number of self-pairs and exactly one offset, giving even total.
Dimers have six sides and zero offset. A matched AB pair exists for
any needed parity correction. Flat links give a compact surface,
with at most two P and two Q before the possible orientation cover.

No further repair needed. The last sentence of the separated file
describes the scope of that proof alone and could link the companion.
No existence of metrics or classification of overlapping supports,
pure rows or smaller supports follows.
