# The extremal joint angle rank beyond two pentagons

18 December 2026. **Internal proof awaiting review.** No computation or
priority claim.

Let two genuine convex polygons P,Q with m,n ≥ 5 sides tile under
unrestricted isometries and contacts, with neither tiling alone.
Let N=m+n. The rational rank d of their combined indexed interior
angles satisfies

    d ≤ floor(N/2)+2.

Equality is impossible for N≥13. At N=10 or 12 equality gives a
doubly periodic alternative with at most eight tiles per cell.
The N=11 case of equality is left open here.

Use units of π. As in [rank seven](pentagon-angle-rank-seven.md)
the rational space H of rows having rational angle sum has
dimension N+1−d and contains both species indicator rows C,D.
By the same unequal-point density, averaging and positive-support
reduction there are s distinct nonnegative integral star rows of
mass 2 (double a straight fan) with positive weights giving C+rD,
where 0<r≤1 after relabeling. At least one row is mixed. Their
projections modulo C,D are affinely independent, so

    s ≤ N−d.

When equality holds here, H is spanned by the rows and C,D.
Set a=(m−2)/2, b=(n−2)/2. Total weight is a+rb. Every weight
is at most one, and weights of rows containing Q are at most r.
Their count h strictly exceeds b since a mixed row cannot spend
its full angle budget on Q. Thus

    s ≥ a+b+(1−r)(h−b).

This proves the bound. At equality s=ceil(a+b). Also counting
slots with multiplicity gives m+rn≥3(a+rb), since mass 2 takes
at least three angles, so m−6+r(n−6)≤0.

## Large totals

For even N at equality r=1, whence N≤12. If N≥13 is odd,
m=5 and n≥8 is even. Then h−b≥1, so r≥1/2, but r≤1/(n−6).
The only possibility is n=8 and r=1/2. Then h=4, s=5,
all rows are triples and the four Q-bearing rows have weight
1/2 each. The remaining pure P triple U has weight one. Its
complement X in P consists of two nonadjacent supplementary
corners by the [half-turn construction](two-angle-pentagon-pair-cairo-reduction.md).
Each Q label occurs once, each X label twice among the four rows.

In H use the five rows and X as generators (D follows by balance).
The coefficient of U equals the common entry on U, and each
coefficient of a Q-bearing row equals the entry on any of its Q
labels. Hence a nonnegative integral mass-two row meeting U can
only be U by positivity of all angles, directly from the three U
entries. The coefficient t of X is integral. If t<0 the sum of
the four Q-bearing rows with their coefficients must cover each
X label at least −t times. No row contains both X labels since
its remaining angle would be 1. Each row has at most two P entries
with multiplicity. For t=−1 at least two rows are needed and the
resulting mass is ≥3. For t≤−2 at least −t rows are needed and
the mass is ≥−t, so only t=−2 with exactly two rows can work.
In that case both rows have two equal P entries, one row per X
label. Their two remaining Q angles would sum to 2, impossible.
Hence t≥0. Only U, the four rows and 2X occur, with X the only
possible straight fan. An actual mixed triple must have an X
corner sharing a ray with Q. Their sides end at U and Q labels,
neither eligible for a straight fan nor possible together. This
excludes the last odd case.

## Twelve corners

For N=12 at equality, r=1 and the four unit weights partition
the slots into four triples, called colors. Every triple occurs
in the tiling since it cannot be a doubled fan. They span H
together with C. At each pure color the entries of any mass-two
row are constant and so any use of such a label forces exactly
that triple. On each mixed color the difference between P and Q
entries is a common integer t. A positive t includes the entire
P residual (all P labels in mixed colors), repeated t times.
The excess row is a nonnegative combination of mixed triples,
with coefficients read off at Q labels. A negative t works the
same way for Q. Consequently extra rows can only be multiples
of one residual of mass one or two, since residual masses are
positive integers.

For 5+7 a pure pentagon triple leaves a supplementary nonadjacent
pair, exactly as above. The heptagon has at most one pure triple
since two would leave a single corner of angle 1. Thus the
heptagon residual has mass at least three. As before a mixed ray
at a mixed triple would end at a pure label and a heptagon label,
impossible. Without a pure pentagon triple there are no extra rows.

For 6+6 each species has at most one pure triple, and its residual
then has mass two. All possible rows are triples, so there are no
partial contacts. If only P has a pure triple, each of three mixed
triples has a single P label. Every P residual corner thus needs
both neighbors residual since both rays shared with Q must end at
mixed vertices. This is impossible in the P cycle. If both species
have pure triples, the mixed triples have types PPQ and PQQ.
At the latter the single P label requires both neighbors residual,
so the three P residual labels form a run with that singleton in
the middle. The corresponding Q run has the single Q of PPQ in
the middle. Thus even when extra residual vertices occur we can
use the original four colors at both ends of every indexed side
in the following sense. At a mixed triple the two mixed rays go
to the other mixed triple, and the same-species ray goes to that
species' pure triple by the run description. At a pure triple,
only two ends lead outside its pure run. They must match each
other since an endpoint in a pure triple cannot share a vertex
with any residual corner. Both lead to the same mixed color by
the run description. All other ends lead to that pure color.

## Periodic gluing

In every surviving case there is therefore at each occurrence of
each original color a matching of its six indexed side ends from
actual rays, with equal lengths and identical opposite colors on
paired ends. When there are no extra rows this follows directly
from the partition, since doubled fans are impossible. The side
graph on colors is connected by the two polygon cycles sharing a
mixed color. Multiplicities between distinct colors are even and
cannot reach six since that would isolate two colors. Fourfold
groups are disjoint at their endpoints by degree six. Each color
has at most two loops by connectivity. For each fourfold group
choose the two local matchings across one actual common ray.
This is possible since at the other end one sees that original
color even in the extra-row case (the same-species boundary rays
between pure and mixed colors have multiplicity two, and fourfold
rays there are mixed). Agreeing on one pair fixes its complement.
Use arbitrary occurring matchings elsewhere. Loop ends and
twofold pairs need no coordination.

This gives the same one-sheet quotient data as in the
[rank-seven gluing](pentagon-angle-rank-seven.md#removing-self-pairings).
The twelve sides still give even self-pair count, and connectivity
still permits correcting link parities on a spanning tree. The
two-sheet construction and possible orientation cover thus give
at most eight faces in a periodic cell. N=10 is the cited theorem.
No metric realization of these conditional maps is asserted.
