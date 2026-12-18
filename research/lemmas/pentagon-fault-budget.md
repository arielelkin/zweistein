# Straight bank imbalances for two high-rank pentagons

18 December 2026. **[Independently reviewed](../reviews/pentagon-fault-budget-independent.md).**

**Claim.** Two convex pentagons, neither capable of tiling alone, cannot
tile the plane if their ten native lengths have rational rank at least nine.
Isometries of both hands and partial contacts are allowed. The
[companion construction](../searches/fault-bank-words.md) achieves
arbitrarily long staggered seams within these length hypotheses.

## The budget

Number angles in degrees. Neither pentagon has consecutive supplementary
angles. Otherwise pairing across the intervening edge by half-turn gives
a convex centrally symmetric hexagon, as in the
[adjacent supplementary escape](pentagrid-pentagon-angular-reduction.md).
Equivalently three consecutive angles cannot sum to 360.

At a vertex let k be the number of native corners present. A full star
has no side interior there, hence k ≥ 3. A T has one side interior and
k ≥ 2. At a full star compare the lengths on each of its k rays, and
at a T compare on the k−1 rays between native corners, ignoring the
straight side. Let d be the count of unequal pairs.

Split a straight run at **every** simultaneous endpoint of its two
banks of native sides. A block with a mismatch at either end has a
mismatch at both ends if finite, since equal first sides would end
simultaneously. Ignore equal one-against-one blocks. Unbounded blocks
can have zero or one endpoint. All interior vertices of a block are
T's, counted once each in the entire tiling, belonging to the block
on their straight line. Let t count them. A finite mismatched block
has t ≥ 1 and two end rays. These are precisely the rays counted by d,
with one incidence per endpoint.

For vertices in a square of side R, sum the following costs, adding
one per T in a block and subtracting one per mismatched end ray as
a separate block account.

    full   d + 3k − 10
    T      d + 3(k−2)
    block  t − 2                       (for a whole finite block)

The sum is O(R). Indeed the d's cancel exactly with end rays. If F,H
count full and T stars, and N counts tiles by centroids, then
Σ k = 5N + O(R) and 2F+H=3N+O(R) by angle sum. The diameter and
positive area bounds control all boundary errors. These give
3Σ k−10F−5H=O(R).

At various stages we deduct weights per native corner. All weights
are specified on indexed slots. With slot totals nonnegative on both
shapes, the new sum is bounded above by O(R). To prove nonnegativity
locally, we can transfer the residual cost of each T to the block
containing it in its interior, never to the block of its mismatched
spoke. A block may pay a deficit at an end star, up to the stated
amount per ray. Transfers used below have uniformly bounded range.
For example a long block can reserve the nearest two T's per end to
pay one unit per end after the end-ray deduction, or three to pay two
units. A block with seven or more T's then leaves at least one unit
unused per T beyond the first and last three. Rays and lines use
the same rule with absent ends omitted. Window errors for all these
local transfers are O(R), by packing. For an infinite block, only
the local contributions inside the window are counted.

Thus if these payments succeed, the T's at least four places in
from both ends have count O(R). Translate to arbitrarily large disks
free of them, by averaging, and take a tiling limit by
[compactness](unrestricted-one-to-two-periods.md). All contacts in
fixed inner disks come from blocks with at most six T's for sufficiently
large disks. Indeed any longer block near such a disk would have a
counted T within a bounded distance. In the limit each positive
contact is covered by a pair of finite bank lists with common endpoints
and bounded side count. To see this, choose a point strictly inside
both incident sides. On a smaller neighborhood those two tiles must
still touch in the approximants. Otherwise an intervening tile would
converge along a subsequence to a third tile at that point, impossible
since two side interiors exhaust its neighborhood. The bounded lists
pass to a subsequence and remain contiguous. Newly simultaneous
endpoints can only subdivide them.

This gives a contradiction via the
[area signature proof](area-signature-obstruction.md), §§1–4.
For clarity, use **all** real-valued rational-linear length assignments
subject to both vector closures. On each bounded block start at zero
on both banks and sum the assigned lengths. The sums agree at the
far endpoint by rational linearity. Differences on the planarized
edges are uniformly bounded, with the prescribed entire-side sums.
This replaces the cycle condition in §1. Sections 2–4 then give
dimension at most four, whereas nine independent lengths minus four
closure equations give at least five. Both species have positive
lower density by the no-singleton assumption. It remains to justify
the payments.

## No payable trivalent star without a mismatch

First suppose every full trivalent star has d ≥ 1. This holds whenever
there is no repeated slot within a pentagon, even with one length shared
across species. Indeed the graph with length labels as vertices and
corners as edges consists of two five-cycles sharing at most one vertex.
A zero-mismatch star would trace a closed three-step walk. A sole
nonadjacent internal repeat also works, as the only triangle consists
of three consecutive corners.

All vertex costs are nonnegative. Only a block with t=1 needs payment.
It has length relation X=Y+Z, with positive lengths. This forces rank
exactly nine, all ten slots distinct, and the indicated relation spans
all rational dependencies. If the middle T has positive cost it pays.
Otherwise the two shorter sides Y,Z meet at a T with equal spoke.
That spoke identifies a unique slot. Opposite endpoints of that slot
would give consecutive supplementary angles, so the two corners are
identical right corners and Y=Z. Thus a possible unpaid block requires
X=2Y. Call these short blocks.

### Locating the only possible deficit

A simple star is full trivalent with d=1. The three corners then form
a three-step walk between the mismatched labels, on a five-cycle here.
It must backtrack, since three consecutive angles cannot sum to 360.
Hence the two labels are adjacent and at least one of the two corners
at their mismatch is their common corner. If X and Y are not adjacent,
split each unpaid unit equally between the two ends. A nonsimple full
trivalent star pays d/2 ≤ d−1 for d≥2, higher stars and T's pay at
least d. A T's cost here cannot be spent twice. If a T is inside a
short block whose middle cost was positive, a demand on its spoke
could conflict. In fact in a short block both middle angles are from
the two ends of Y. They cannot be opposite ends by nonsupplementarity.
They must be identical right angles for k=2, with equal spoke. For
k≥3 the T has at least three units beyond d.

For adjacent X,Y write the cyclic angles as b,a,h,g,j, with X between
b,a and Y between a,h. If the right corner at the short block middle
is a, charge the full unit to the X end at b. The Y corner there is
h, so a simple star is impossible. No trivalent star can see two such
charges, since each requires two sectors b,h using X at b and Y at h,
and those sectors cannot serve twice. A nonsimple star pays.

Otherwise the right corner is h. At the b end a simple star now needs
b,a,b, hence a+2b=360. If this fails, charge that end as before.
At the a end the two corners are a,a. The remaining rays there expose
Y and X, so a simple star needs 3a=360. If this fails charge the a end.
Two such demands at one trivalent star would themselves require 3a=360.
This leaves only a=b=120, h=90, g+j=210.

### Paying the last short blocks

Charge half to each end. Give slots a,b weight −1/6 each, and give
one slot p weight 1/3, all others zero. Choose p=g unless g=135,
when p=j. Here p is never right, because g=90 would be supplementary
to h. Every T with k=2 and equal spoke has two identical right corners,
hence zero weight. A T with unequal spoke pays its own weights.
Higher valencies have ample cost, even paying one per demanded ray.
The interior of a short block with k=2 has two h corners. For k≥3 it
can pay the block and its own demands even after weights.

At a nonsimple full trivalent star with d=2 or 3 the cost d−1
covers the weights plus demands. Indeed if p occurs once at most
one demand can use the two other sectors, and if p occurs twice or
more there is no demand. With p absent, use d/2. At a simple short
endpoint the three sectors a,a,a or b,a,b pay the half unit by their
negative weights.

A simple star containing p still needs up to one unit on its mismatch.
The walk description shows the only possibilities are three identical
corners, or a repeated corner and a neighboring corner. When g=135,
j=75 cannot occur in any such triple summing to 360. Otherwise g
can occur only as g,g,g with g=120, or in a triple using g and j
alone with {g,j}={60,150}. Indeed triples with h would require g=135
or 180. The unequal ray uses only labels outside X,Y, namely two of
the three sides between h,g,j,b. In the mixed g,j triple one of the
two labels is their common side. To check this, the repeated corner
traces a two-step return on its two incident labels, followed or
preceded by the other corner.

Such a ray can draw one unit. Blocks with t≥4 pay directly. With t=3
the only possibility is X,C against Y,Y,C in some orders, by the
unique relation. Every mismatch then involves X or Y. With t=2
the banks are a swapped pair of distinct lengths, again by the
relation. Both middle T's have positive cost, since a two-corner
equal spoke would repeat a side. For the g,g,g ray the labels are
the sides h–g and g–j, whose only supplementary endpoints are h,j
(both right), leaving no p weight there. For g=60,j=150 the walk g,j,j has mismatch between h–g and g–j.
There are no supplementary endpoints. For g=150,j=60 the walk j,g,g
has mismatch between j–b and g–j. The only possible supplementary
angles are 60 and 120, neither carrying positive weight. In all
three cases a middle T with k≥3 leaves at least one unit as well.
At these two-corner T's the spokes cannot be the pair X,Y needed
for a short demand. One corner is j in both supplementary cases,
and neither of j's sides is X or Y. At other two-corner T's a
demand on a spoke occupies a sector distinct from p, so its half
unit plus the possible 1/3 weight fit within one unit.
Hence two such middle T's can pay one unit to each end. This completes
the short-block cases.

## One adjacent equal pair

The sole remaining pattern, up to names, has cyclic angles a,b,c,d,e
on pentagon A with respective outgoing side labels x,y,w,z,x. Here
d as a slot name is distinct from the numerical mismatch count d.
The other pentagon B has five private labels. All nine lengths are
rationally independent. In every finite block both banks have identical
label multisets, so t is even. For t=2 they read U,V against V,U
with U distinct from V.

Give non-right slots on B weight 1/12 each, others zero. Seek
A weights W_i/3, with W_i integers from −3 to 1 summing to zero.
Use the following finite tests.

* For any two-corner T with equal spoke, the two W's sum to at most
  zero. On B such a T uses just two right angles.
* For any zero-mismatch full trivalent star, its three W's sum to at
  most −3. These stars use A alone.
* At a simple A star where a mismatched ray begins a two-by-two swap,
  if both middle T's have two corners, require twice the three W's
  summed over the star plus the four W's summed over both T's to
  be at most six. Test every arrangement of the three corner darts
  with the two matched rays, and every possible corner on the second
  side of each bank with the required label and supplementary angle.
  No orientation or compatibility between the remote second sides
  is required beyond this.

These tests suffice. A full star with d≥2 or k≥4 covers its own
weights. A T with k≥3 leaves at least two units, and a two-corner
T with a mismatch covers its weights. Simple stars are monochromatic
by their two matched rays. Blocks with t≥4 cover one unit per end.
In a swap both T's are monochromatic of that same species if k=2.
For B each has unequal spoke since labels are private and distinct,
leaving at least 5/6 each, enough at both ends. For A, if either
two-corner T has equal spoke the two distinct bank labels must be
y,z with b+e=180. Indeed a shared private spoke forces identical
right corners, and the x spoke can connect different labels only
at b,e since a is adjacent to both. The only three-step walk from
y to z on the four-cycle with loop x goes through the loop, using
b,a,e. These angles cannot sum to 360. Thus neither end needs help.
If both T's have unequal spokes, half their combined residual cost
is available per end, exactly the last test. A T with k≥3 covers
both ends alone.

[The script](../searches/fault_bank_charge.py) uses the five real
angles with sum 540, each strictly between 0 and 180, and adjacent
sums different from 180. It enumerates each corner in both senses,
recording its two labels and the far angle of its first side. The
first two tests give 17 ordered flat and three full conditions.
For the third test the three darts have label pairs (X,Y),(U,Y),
(L,U), with X≠L. Opposite the far corner of X the next side has
label L and vice versa. This gives 231 distinct stored conditions
after sorting the angle arguments of each equality and the weight
slots, retaining bank order. In each condition all indicated angle
sums must hold to activate its weight inequality. Conjoin, for
each of 121 weight vectors, that at least one activated test fails.
Excluding the words (120,120,90,120,90) and (120,90,120,90,120),
this formula returns UNSAT. A [separate integer calculation](../reviews/fault_bank_charge_exact.py)
checks the same claim without a solver. No randomness or timeout.
Replay under the repository lock with Python 3.12.16 and Z3 4.16.0.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/fault_bank_charge.py
```

### The two exceptional words

Reverse the order if necessary to take a=b=d=120 and c=e=90.
Use weights −1/3 on a,b, 2/3 on d and zero on c,e. Retain the B
weights. A zero-mismatch full trivalent star is aaa or abb and
pays exactly. A simple A star containing d must be ddd. Indeed
the three steps in the label graph use only corners of A. Since
90 and 120 are the only angles, all three must be 120. Among these
corners d, between w and z, is disconnected from the other two.
Its single mismatch is w against z.

For a T with two equal-spoke corners the weights vanish. A T with
two unequal-spoke corners leaves at least 1/4 unit since a d
corner can be accompanied only by a B angle of 60. A T with k≥3
leaves at least two units. In fact it contains at most one d,
so the weights sum to at most 2/3+(k−1)/12.
For full stars with k≥4 the same bound allows two d's in place of
one, covered by 3k−10. For trivalent stars with at least two
mismatches, the only possible deficit is two d's and a B corner
with two mismatches. Three d's give an odd number of mismatches,
and three mismatches already give two units. Two d's with a third
A angle require a or b unless all three are d. In the deficient case
both mismatches join A to B and need at most 1/4 each.

Thus every mismatched end can be paid with 1/4, except that ddd
needs **two units** on its unique mismatch. A swap with two-corner
T's always has unequal spokes here, so ordinary ends are covered.
Blocks with t≥6 cover even the larger demands. Consider the two
remaining ways a ddd end could arise.

* With t=4 both banks have three sides, and each bank must include
  both w,z. Its first side starts at d and ends at a right angle.
  If that first T had zero cost after weights and two corners, the
  next side would have the same label, since the spoke is a private
  y or an x whose only right corner is e. The repeated second side
  ends at d. The third side must then be the other of w,z, neither
  of whose angles can share a T with d. Impossible. Instead the
  first T on each bank leaves at least one unit, since any other
  right angle has zero weight. Together with t−2 this covers both
  ends.
* With t=2 opposite first sides w,z exchange. If both middle T's
  have two corners, they are c,e. They leave one unit each and each
  has a mismatched spoke x against y. Along these spokes the far
  corners are a,b. Neither can share a T with **either** endpoint
  of the other label. Hence a swap on either spoke is impossible
  with k=2 at its first T, and with larger k the T leaves at least
  two units. In fact a 120 corner cannot share a T with any A corner,
  even with additional intervening corners. So each spoke has
  t≥4 or is unbounded, and may draw one unit at this end from that
  block. This end is a T and has no competing claim there. The
  four units cover both ends of the w,z swap. If a middle T has
  k≥3, it still includes the two right corners or a right and
  an obtuse corner on w,z, impossible with an extra positive angle.

All payments are now local with bounded range. This proves the
claim using the independently checked finite calculation.

## Scope

The argument uses the pentagon angle sum and the assumption that
both species are necessary. It supplies neither an upper bound on
mixed periods at lower rank nor a theorem for a hexagonal partner.
No classification of monohedral pentagons is invoked. No novelty
claim is made. The endpoint accounts use the bank decomposition and
area theorem cited above, distinct from the
[Cairo two-T test](partial-contact-cairo-two-t-switch.md), which
assumes Cairo angles on every prototile.
