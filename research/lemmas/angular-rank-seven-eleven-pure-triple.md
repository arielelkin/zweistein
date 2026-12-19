# Eleven slots with a pure triple

18 December 2026. **Internal proof awaiting review.** Under the
[eleven-slot partition](angular-rank-seven-eleven.md), assume at least
one triple is pure. A periodic alternative exists with at most eight
native tiles per translation cell. P denotes the pentagon, Q the hexagon.

As in [the seam lemma](angular-rank-seven-eleven-seam.md), the four
group indicators and the P row generate the rational-mass row space.
A mixed group exists by the unequal witness. In every nonnegative
integral row, entries on a pure group are equal, and within mixed
groups there is a common integral P-minus-Q difference. Remove full
group multiples by subtracting each group's minimum entry on that
group. What remains is a multiple of one species' residual, meaning
its labels in mixed groups. Hence the only full or fan rows are sums
of groups and residuals with total mass two or one respectively.

List the number x of P labels in X and the sorted numbers in the
triples. Requiring at least one pure triple and at least one mixed
group leaves the following cases by adding to five.

## A pure P triple U

For x=0 and (0,2,3) a single Q residual angle would equal π,
impossible. The other cases are x=0 with (1,1,3) and x=1 with
(0,1,3). The two P residual labels are supplementary and nonadjacent
by the singleton hypothesis. Each thus has both neighbors in U.
At an occurring PQQ triple both P sides end at U. Neither can
terminate early or simultaneously against Q, so each Q side ends
first at a fan. For x=0 the residual masses are 1,3. A fan
containing Q must be X, purely Q. Continuing along the P side now
only encounters more Q sides until U, still impossible. This chain
is finite by the minimum length.

For x=1 residual masses are 1,2. A fan containing Q must be the
mixed X. Both Q labels at PQQ therefore neighbor the Q label of X,
exhausting its two neighbors. But at the ray inside that fan the
P edge goes to U and the Q edge to a PQQ label. Neither belongs
to a fan, and they cannot meet, a contradiction.

## x=1 with (0,2,2)

Write U for the pure Q triple and A,B for the other triples.
The residual masses are 3,2 so the only extra row is the Q residual
triple. Split every doubled X into two mixed fans as in the seam
lemma. Each seam between the two fan corners ends at a mixed triple
because both terminal labels are outside X. Thus the Q label of X,
denoted Y, has a mixed neighbor. At least one of the Q labels A,B
also neighbors U since Y alone cannot separate both ends of a
nonempty proper U run. At that mixed triple the ray toward U is
shared with P. The P side must end first at X and continue along
a Q side from Y to U, since a U label cannot terminate in a fan
or against P. Hence Y neighbors U and, say, A. Also the P label
of X must neighbor A for its seam. It has only one remaining
neighbor, so B cannot have two U neighbors in Q. Indeed both P
sectors at B would then have to use a distinct X-incident slot
there. Thus B neighbors A and U, and the Q cycle is Y A B U U U.
The ray from B toward U forces the second P neighbor of X to be B.

Each P tile thus has a uniquely specified seam with Q, ending at A.
Every occurrence of A on P is at a mixed vertex, and every such
vertex receives a seam since its designated P slot always supplies
it. No claim that all Q
residual vertices disappear is needed.

Merge each actual seam locally. The seven plain sides and the
combined B-to-U side have fixed lengths and far colors wherever
the original triple inventory applies. At mixed A the two P sectors
and Q sector use the seam. At mixed B one Q ray goes toward U
against the combined B-to-U side and the other goes toward A
against a P side. Every P end away from X reaches a mixed triple.
Thus mixed vertices have consistent far colors, including the
Q A-B ends since these rays involve P. At U choose an occurrence
at the end of the matched B-to-U ray from mixed B. There the
two external ends are matched, and remaining sides are U loops.
This gives exactly the three local matchings for the fixed seam
octagon needed by the [one-color gluing](angular-rank-seven-eleven-seam.md).
Any fourfold group must be between A and B since only two ends
leave U. Its choices synchronize by following a ray as there.

## x=2 with (0,1,2)

Write A for PPQ, B for PQQ and U for the pure Q triple. The residual
masses are both two. Only X can be a fan and its labels are
nonadjacent on P. After splitting doubled X, every seam runs from a
fan to A or to the pure P residual vertex. Each receives at most
one. The number of seams in large disks is the P count up to perimeter
error, by counting both X labels. The number of these receiving
vertices is also the P count up to perimeter error by counting one
P label of A. Thus only zero density of A vertices can lack a seam.
There are positive density of A vertices by counting the Q label of
A or the P label of B and using unequal mixed point density. More
precisely the A and B counts agree up to perimeter error by counting
one P label of each, and these are the only unequal mixed types.

At A both Q rays share with P. Each must end at a residual Q label
because even a P continuation through an X fan ends at P. Therefore
the Q cycle is A B U U U B. At B each Q side to U must meet its
counterpart on the other Q sector by the same argument. Their lengths
agree, and at that U vertex the remaining four ends are U loops.

Choose an A vertex receiving a seam. The two P labels there must
use different X labels for the seam. The P cycle cannot be X A A Y B
where X,Y denote the supplementary labels, since the two unused A
sides would end at A while both Q sides end at B. Hence up to reversal
and relabeling it is X A B Y A. The seam uses the first A to X and
last A to Y, the unique matching of A labels to supplementary labels.
The remaining two incident sides at X,Y combine from the last A
to B. At the chosen A vertex the plain A-B side and the initial end
of this combined side match the two Q sides going to B. The combined
side indeed uses that specified continuation because its far endpoint
must be B, and the only supplementary side to B is Y-B.

Keep this seam, the combined side and the plain A-B side of P,
and all six Q sides. At B choose the vertex reached along the
plain A-B matched ray. It is mixed, and the U ends are matched as
above. The remaining Q end must therefore meet the remaining P end.
Its length agrees with the proposed combined length by the matching
at A, even if the physical continuation at this B vertex differed.
These choices synchronize the four A-B ends. The U matching is
taken at the endpoint of the B-to-U ray. This is precisely the
eight-side incidence construction of the
[nonadjacent pure-pair gluing](angular-rank-seven-eleven-pure-pair.md),
with the seam now within P. Its nonloop graph is connected by A-B
and B-U. The two-sheet parity correction applies unchanged.
