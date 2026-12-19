# Review of eleven-slot seam realizations

18 December 2026. **Valid under the eleven-slot partition and singleton
hypotheses**, for the [mixed supplementary pair with mixed triples](../lemmas/angular-rank-seven-eleven-seam.md)
and for the [pure supplementary pair with mixed triples](../lemmas/angular-rank-seven-eleven-pure-pair.md).
The partition theorem itself is a dependency of this verdict.

For both arguments I checked the integral-row classification by
writing a row as a block-constant vector plus the P indicator times
one scalar. On a mixed block, a difference in entries forces every
label of the larger-entry species to appear. With X mixed, nonzero
difference forces a whole species and exceeds mass two. With X pure
the forced labels have masses 2 and 4 or 3 and 3, giving only the pure
P residual row when X belongs to P.

In the mixed X case an unmatched end of a proposed seam would be a
triple angle meeting a straight sector. The row list precludes this.
I checked the moving seam choice when both species have two available
neighbors of X. A distinct second seam color forces exactly one
neighbor of each color in each species, so at either color the only
variable indexed side other than the seam is part of a loop. A
fourfold A–B group would use four of the six ends at the nonseam
color B, and the loop there uses the remaining two. The four C exits
from the two native cycles then cannot fit into the fourfold group's
remaining capacity of two at A. For one seam color, an alternative
neighbor within a species has equal length by the singleton on the
other bank, and its changing incidence is confined to A.

For pure X I checked that counting fans is valid even when both
corners of X from one native polygon meet distinct fans. Counting
corner incidences with weight one half gives one seam per polygon
of the X species. At a triple at most one seam uses two sectors.
When X is nonadjacent in Q, the seam ends at ordinary triple corners
and the union of possible X-to-A connections is a subgraph of
the hexagon's cycle. Distinct perfect matchings would require a
4-cycle on those four indexed corners, so one matching suffices
for all seam choices. A bounded neighborhood entirely free of
exceptions suffices to synchronize, as the only propagation is a
single full side, including a possible combined side of bounded
length. In the nonadjacent P case only its residual triple can
receive a seam, and any one P residual label bounds the count of
pure residual plus mixed occurrences. This gives the claimed
density contradiction.

For adjacent X the potential obstruction is a chain of successive
M copies opposite L or R. A chain has finitely many joints before
the non-X endpoint on the other bank because M has positive length.
It must exit through the alternative non-X endpoint at precisely
that first non-X endpoint on the other bank. Terminating in an
X corner, a straight sector or a triple of different color would
contradict the row list. Thus the endpoints have common color A.
In the dimer realization the combined side transports a sheet
index by one; in the nonadjacent self-gluings a combined side
transports it by zero. A reversed self-pair gives one link
transition, so its contribution to total parity is one. An
indexed nonself pair gives two transitions. The sum of offsets
from all indexed ends is zero in the eight-side case and one
in the nine-side case. The connected nonloop graph allows the
resulting even parity vector to be cleared along a spanning tree.
Each link then lifts to two links of its original angular mass,
rather than one of twice the mass. Interior breakpoints glued
by arclength are Euclidean since each bank is straight there.
A closed Euclidean component has a translation torus cover of
degree at most two, and subdividing it recovers the native tiles.

I found no remaining defect in these two cases. This review makes
no claim about partitions containing a pure triple.

## Partitions containing pure triples

The [pure-triple argument](../lemmas/angular-rank-seven-eleven-pure-triple.md)
also passes review under the eleven-slot partition and singleton
hypotheses. I checked the count of pentagon labels across the four
groups and the resulting integral rows. When X and all triples are
pure, the rows cannot realize an unequal mixed point. The listed
remaining configurations exhaust the sorted triples whose P counts
sum to 5−x.

With a pure P triple, the residual P pair is supplementary and
nonadjacent. In the case with pure Q X a ray across the entire
P side can only pass through Q fans, so it cannot terminate at a
pure P corner. With mixed X each of the two residual Q indices
must neighbor the sole Q label of X. These neighbors force a
mismatched non-fan termination on the seam inside X.

For x=1 and (0,2,2), the pure Q residual can contain the single
Q label of X. The construction avoids relying on the absence
of such vertices. Every P tile has its X corner in a mixed fan
or doubled X. The seam leads to a mixed triple. A mixed Q
neighbor of the pure run needs an opposing P side to end first
at X, followed by a Q continuation to the pure U corner. With
only one further X-incident P side, the other mixed color cannot
need two such P sides at once. This forces the listed Q cycle
and the designated A seam. The combined B-to-U side occupies
the ray opposite the native Q B-to-U side. A selected U vertex
on that ray closes its two nonloop ends, with the other four ends
paired as loops. Any fourfold group is A–B, so synchronizing at
A or B keeps this U matching available.

For x=2 and (0,1,2), I counted one seam per P via its two X
corners. Counting either P label at A gives total receiving
capacity up to the boundary error. Thus the positive-density
A vertices include a vertex receiving a seam. The Q side at A
cannot reach U against P, including a P bank continued through
an X fan, so its two neighbors are the two B labels. The
resulting B-to-U rays match each other whole at a mixed B.
At A with seam the two remaining P rays to B force the second
P cycle listed in the proof. A plain ray to B synchronizes the
fourfold group while both remaining lengths agree by the original
A pairing. The loop pairings at U are wholly local, and the
nonloop graph contains the path A–B–U. The eight-side parity
argument consequently applies. No metric witness is asserted.
