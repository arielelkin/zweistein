# Independent review of monochrome pentagon rows with repeated lengths

19 December 2026. **Verdict — valid.**

## Claim and assumptions

I checked [the theorem and the local consequence](../lemmas/rail-low-monochrome.md).
For two genuine convex pentagons choose two nonadjacent X edges each.
A whole-edge plane witness pairs X within species and the remaining Y
edges within or across species. Then the unmarked pair admits a doubly
periodic tiling. The two X lengths may coincide with one another or
with Y lengths. Both hands are allowed. The local variant allows
changes of species across X, assumes a repeated Y length in at least
one species, and requires four consecutive monochrome rows in the
defect-free stack. It also excludes arbitrarily long aligned stretches
of those four rows when there is no periodic alternative.

I used the [imported monohedral theorem](../lemmas/pentagrid-pentagon-monohedral-filter.md)
when a species tiles alone, and the [reviewed row argument](pentagon-two-rail.md)
for distinct Y lengths, the stack, and the uniform turn estimate.
The nonnegative excess of Y rays, the formal angles, and the proof
that each strip is between successive proper Y lines require only
the X/Y partition. In a monochrome row the absolute turn per tile
between consistently directed X sides is a common nonzero constant
unless the base angles are supplementary, which gives a singleton.
Its sign changes with the bank carrying the base. The uniform
sublinear estimate for the sum therefore bounds both run lengths
and gives equal asymptotic counts even for an individual monochrome
row surrounded by mixed rows. Each seam of two monochrome rows
then has the same Y multiset on both banks by edge counts.

## Attempts to evade the cap construction

Tips alternate between banks until a crossing because a roof uses
both edges at its tip. A chain with arbitrarily many tips would
force unbounded consecutive roofs. A same-species cap for Y lengths
a,a,b with base b has no base-to-roof match. With base a, the edge
joining the two tips has length b. Hence TG and ED agree, also true
for three equal lengths. For T+C+D = 2π the remaining consecutive
angles are supplementary. For T+C+E = 2π order the vertices
T,G,E,D,C. The outgoing edges at indices 0 and 2 agree, and angles
1 and 3 are supplementary, the reflected Type 2 test in the
[reviewed family list](pentagons-six-lengths.md). Counting both
banks, each isolated tip consumes two bases. Balanced counts rule
out covering a seam this way even with extra base-base matches.

With two species and multiset a,a,b, two bases b leave only roof
against roof wherever a roof occurs, giving unbounded runs. With
two bases a, the alternating edge sequence from a to a uses an
odd number of edges, hence an even positive number of tips in any
nonempty chain. Its two caps have opposite tip species and common
edge b. With different bases, roofs share only a, and the unused
roof edges have the foreign base lengths.

I checked the [independent pairing construction](../lemmas/pentagon-rail-equal.md)
when numerical equalities permit ambiguous labels. In each species
select the native roof edge offered at the other species' tip. Its
adjacent X slot is x. The equation at that tip uses a base corner
at x, or the other base corner with equal X lengths. The tip angle
of this same pentagon in the other equation is independent of the
choice of x. This permits even two cap equations inferred separately
when one roof has repeated lengths. Alternating up and down tiles
point x toward the partner on the roof seam. Reversing the pairing
parity across a row selects the opposite base corner and needs equal
X lengths. Without reversal each X match respects slots. The two
row parity decisions repeat and after four rows restore the parity.
Each pair has three matching seam edges in the prescribed order.
The two cap equations leave 2π for the crossing by subtraction from
the two pentagon angle sums.

For the global step, place the three seam segments of each pair
in a two-position interval of an abstract horizontal line. Tile
breaks on the two boundary lines of a row have the same strict
index order. Straight joins thus give disjoint X edges and a
topological cellulation invariant under shifts by two positions
and four rows. Taking that quotient and substituting the genuine
pentagons gives a compact oriented flat surface, including at the
circular vertex links. Its complete simply connected flat cover is
the plane. The deck group acts freely by direct isometries, hence
translations, with rank two by compactness. Face disks lift and
develop isometrically with disjoint interiors. No extension of an
observed finite patch or local periodicity of the witness is needed.

## Counts on opposite seams

After excluding two compatible caps, use A for the species without
a cap. I tested sparse K blocks and unrelated row phases. In an
interval of n B tiles the other bank has n+o(n) tiles since both
use 3/2+o(1) edges per tile. At least n/2+o(n) edges must be roof
against roof by subtracting the A base count from the B roof edge
count. Each such edge is in K, of bounded size. The excess of A
tips over B tips is I−J−K up to bounded endpoint errors, hence
I=J+K+o(n). All comparisons across a row use the very same n tiles
on both seams. Cutting through a block costs O(1).

Every I marks a distinct join of B roofs on the opposite seam.
If all marked joins separate blocks, there are at most J'+K' minus
the number of B roof runs there, up to bounded errors. Each run
consists entirely of J or K blocks, and their number of runs is
at least a positive constant times n by balance and bounded length.
Adding the reverse inequality gives a contradiction. Thus a join
inside a K is marked. Its two ends face A tips. With different
bases, B must have base a for I to exist, so the two roof corners
at the join both use the unique a slot opposite the two copies of
its base corner. The two equations equate these corners and yield
the missing cap with no X length change. With equal Y lengths the
same-slot case gives the same cap. Different slots require equal
B legs and the two centered sums h. In particular 0<h<π/2 by
the genuine B tip angle π−2h.

## Metric and slot degeneracies

With base endpoints 0 and 1 and X lengths x,y the complex chord
from C to G is

    1 + i y exp(−i e) − i x exp(i d).

The roof directions are d+c and d+c−2u. Projection on direction
w=(d−e)/2 gives cos w + (x+y) sin m, m=(d+e)/2. For x=y the
chord simplifies as in the lemma. The imaginary parts before and
after rotation by −w give the stated sign and sine identities,
since |w|,|v|<π/2, |w−v|<π and cos u>0. For B, p=0 forces q=0
and the missing cap. Otherwise reflection allows p>0, the sine
identity gives q>0 and the sign gives p>q.

For K with j=1, the inward sum exceeds d+e by 3h, forcing two
copies of the larger corner and c=g. Attaching both roof slots
to that base slot makes x=y, whence c=g forces d=e. For j≥2
a mixed-slot roof join forces c+g=2h and equal legs. If c=g
the bases would both have centered angle −h/2 and could not
supply h. Otherwise every roof join is mixed, leaving one c and
one g at the ends. Their required base corners are distinct and
sum to 2h, whereas d+e=−h. With only same-slot joins, c=g=h
would force base angles h and −2h in centered units. The chord
projection above is strictly less than 1 since m=−h/2, but the
chord points along w and has length 2 cos(h/2)>1. This also
excludes unequal legs. Therefore just one slot can join itself,
forcing two roofs per K and c=h after naming that slot.

The possible base values are now −2h and 2h−g. A J would require
g=h or g=−2h. The former was excluded. The latter requires
different slots at J and equal legs, but would equate cos(3h/2)
and cos(h/2) after dividing the sine identity by 2 sin(3h/2).
Both arguments lie strictly between 0 and π/2. With J absent,
balance gives I=K=Z=n/6+o(n). If x=y and d alone is required
inward, the opposite bases of every internal c,c join present d
to each other. Neither can use that d next to a roof as K would
require. They consume two distinct Z blocks per K, impossible.
Equal base angles with equal legs would give c=g. When x differs
from y, a tie of base angles is harmless because g must join e
by length. Thus d=−2h and h<π/4 in every remaining case.

## Crossing and limit tests

For equal A legs, w−v=−3h/2 and the sine identity force w<v<0.
The sign identity then gives m>0 and g<0. If g≤−2h, putting
t=|v|≥3h/2 gives

    2 cos(h/2) = cos(3h/2) + cot(t) sin(3h/2) ≤ 2 cos(3h/2),

impossible. The argument uses the principal angle ranges above.

Each internal c,c join on the other seam of the A row requires
a distinct d,d crossing here because J is absent. These crossings
need n/3+o(n) d slots, more than the Z supply. A K end therefore
participates, giving 3h in {2q,p+q,p−q}. The sine identity
compares p with 2h exactly as q compares with h. Thus p<2h
is impossible. For 2h<p<3h only 2q=3h could work. If 3h≤π/2,
then sin p would exceed sin(3h). For π/6<h<π/4 both cos h
and sin(3h/2) exceed 1/√2, so sin p would exceed 1.

At an I end c, pairing to K would need p=q in absolute value.
Pairing to another c would need 2p=3h. For equal X lengths the
extra partners g and e require 2h+g or 4h−g in {0,±2p}. The
two open intervals (0,2h) and (4h,6h) contain none of these
values. Consequently the n/6+o(n) I ends c exhaust the Z ends d
up to o(n). The d,d crossings then use all but o(n) K ends.
Every maximal run of K has bounded size by the B roof bound, so
a positive linear number of K ends must instead meet other blocks.
This is the required contradiction.

For four consecutive monochrome rows a same-species seam with
distinct Y lengths would force bases to align and roofs to continue
indefinitely. Together with the cap test this forces alternation.
Both species occur, so both share the repeated multiset. The inner
B row supplies the two-sided I argument and the inner A row supplies
the K and crossing counts. All other constraints are on individual
seams. For aligned finite stretches in a stack the four anchors
are at bounded distance by the successive contacts. Fixing one
native pose gives finitely many labeled windows at each radius by
packing and whole-edge propagation. Diagonal extraction retains
every finite length along all four rows. The defect-free stars
persist, and the strip theorem keeps the four successive rows
distinct in the limit.

## Defects, repairs and uncertainty

No mathematical defect found and no repair required. The review
takes the cited classification as an external theorem and does
not replay its exhaustive computation. No numerical or finite
search enters this review. The claim leaves general mixed rows
and essential partial contacts open. It asserts no new realized
metric and does not settle the unrestricted pair problem.
