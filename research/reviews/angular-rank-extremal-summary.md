# Review of the joint angular rank bound and equality case

18 December 2026. **Verdict: valid.** I checked the
[summary](../lemmas/angular-rank-extremal-summary.md), including the
[eleven-slot pure triple argument](../lemmas/angular-rank-seven-eleven-pure-triple.md),
for genuine convex polygons with at least five sides each admitting
a mixed plane tiling and no singleton plane tiling. The asserted bound
is floor(N/2)+2, with equality only at totals 10 through 12 and a
periodic alternative of at most eight native faces in that case.

## Dependencies and attempted exceptions

* The interface argument in species-angle-intersection applies in
  arbitrary equal-sector disks. Frame errors are linear by bounded
  tile diameter and area packing, and suppression of straight edges
  leaves only vertices of degree at least four off the frame. Any
  interior face of degree below five supplies a singleton tiling.
  Passing to a branch-free limit cannot introduce crossings because
  regular interface segments persist as limits of disjoint chords.
  Parallel interfaces then give a singleton strip. Thus the unequal
  mixed type really can be retained in the support perturbation,
  even when doubling a fan gives the same row as another type.
* In high-angular-rank-pairs and pentagon-angle-rank-seven I checked
  that the projections are taken modulo both species and that
  affine independence gives the stated support ceiling. In the
  odd large-total case the smaller-weighted species must have the
  larger side count by the slot inequality. For 5+8 the only
  threatening negative coefficient of X at mass two requires two
  repeated-label rows whose leftover Q angles sum to two. At
  6+6 with both pure triples, residual vertices need not themselves
  match the four colors. The two mixed rays from each mixed triple
  still reach the other mixed triple, so the fourfold synchronization
  uses actual rays. At 5+5 the forest argument avoids independently
  incompatible choices across a fourfold group. The resulting even
  parity correction and orientation cover give the claimed bound.
* In angular-rank-seven-eleven I checked the unequal weight case,
  especially h=2 with the lower-weight pentagon. A pure row of
  weight below one requires a shared label and thereby another
  weight at most r/2, which already spends the allowed deficit.
  In the surviving 5+6 ratio 1/2, a negative X coefficient for a
  doubled fan is even from the mass equation. If no label splits
  the two repeated labels are on different rows, since a row
  containing four P entries still needs a Q entry. Hence the fan
  analysis really forces M and its impossible adjacency conditions.
* I also checked the two all-mixed-triple seam arguments against
  the [earlier audit](angular-rank-seven-eleven.md). In particular
  a doubled X may be split locally and an M against M pairing in
  the adjacent case straightens both endpoints, regardless of the
  provisional split at the other end. The terminal bit on the
  combined dimer side cancels the odd count of self-pairs.

## Pure triples at eleven slots

Writing the P counts as x and three sorted counts exhausts the
possibilities in the proof. A mixed group fixes the common integer
difference, so removing group minima leaves precisely copies of one
species residual. This checks also full rows consisting of two
different mass-one parts, which need not have a prescribed cyclic
order.

For a pure P triple, its complementary pair is nonadjacent by the
half-turn hexagon construction. With x=0, no straight fan on a Q
bank can introduce P along the side going to the pure triple. With
x=1 the two PQQ neighbors of the Q label in X exhaust its two slots.
The internal ray then ends at a pure P and a PQQ label. Neither
can be in a straight fan or together in a full row. An extra full
row made of the residual P pair and X does not change this.

For x=1 and (0,2,2), a mixed Q label abutting U forces a continuation
through X to U. The Q label Y in X must also neighbor a mixed label
by the seam itself. If both neighbors of B were U, each P corner of
B would require its own X side, leaving no X neighbor on P for the
A seam. Thus the stated Q order follows. A possible pure Q residual
star cannot invalidate the selected matchings. A and B ends on P
must be mixed, and the Q edge between A and B meets P there.
The selected U is reached on the paired B-to-U ray, using both
external ends. Only U loops remain at that vertex.

For x=2 and (0,1,2), both residual stars are possible on the row
test. Counting a specified P label in A counts A and pure P residual
vertices together, each with capacity one seam. Each X fan consumes
two P corners of X. These counts agree up to perimeter error, and
A and B have equal positive limiting density along any converging
subsequence by the P counts and unequal mixed points. A seam at A
is therefore available. The B neighbors of Q's A are forced since
a continuation through X remains P. On P, deleting the two
nonadjacent supplementary labels leaves a singleton and a run of
two. If the run consists of both A labels, the two nonseam A sides
cannot match Q. Otherwise the unique seam matching leaves a plain
A-to-B side and an A-to-B combined side. Following the plain side
fixes its mate at B. The two U ends there must meet, and the last
pair has equal length by subtraction of the chosen plain pair
from the two pairs at A. This avoids assuming that an observed
continuation at B realizes the chosen seam. Internal gluing within
P has zero bit offset on the combined side, so the eight-side
parity argument applies.

No repairs needed. The review does not establish metric realizability
at equality, verify the external monohedral classification, or settle
any smaller rank.
