# The six-sided partner at joint length rank eight

18 December 2026. **Internal proof for independent hostile review.**
Suppose a genuine rank-five convex pentagon A and genuine convex
hexagon B of rational length rank at least five have joint length
rank eight. If they tile together and neither tiles alone, they
also admit a doubly periodic tiling. The argument is conditional on
the [winding result](winding-and-blocks.md). No metric example or
computation is used. It permits arbitrary hands and contacts in the
original tiling.

## Reductions

Use [the higher-partner counts](coherent-higher-partner.md#counts) in
the selected coherent tiling, orienting both prototypes accordingly.
All counts have O(R) error in a square of side R, and A and B also
denote tile counts, each Ω(R²). Here F = A+2B full stars and H = A
T's occur. Let C count whole AB pairs. With s counting B slots of
shared lengths, L one-T blocks, M unequal comparisons across native
corners, and D fully matched full stars, we have

    A ≤ C ≤ sB,    0 ≤ s ≤ 3,    L ≤ (3−s)B,    L ≤ H,
    M ≤ H+L,       D ≥ F−M ≥ 2B−L.

For L use one of the 3−s B slots left after marking three independent
modulo A and all s shared. Errors may be deleted on growing clean
windows as in the higher-partner proof. In particular every equality
in these bounds attained up to O(R) permits discarding the local
exceptions responsible for the slack.

Make a directed multigraph with length labels as vertices and
indexed corners as edges from preceding to following side in the
counterclockwise prototypes. Whole matches make these edges concatenate
in star order (use the successor walk of the winding proof). A matched
full star is a directed triangle. There are no loops, since adjacent
equal sides contradict the independent tile gaps in the selected
tiling. A is simple, and B has at most one repeated label, appearing
twice. A B-only triangle would require the two occurrences to be
three steps apart, with three intervening corners summing to 2π.
Then those equal sides are antiparallel. This gives a
[singleton tiling](branching-hexagon-new-chirality-collapse.md#direct-periodic-witness-from-equal-parallel-opposite-sides),
excluded. Thus every matched triangle uses two distinct shared
labels and both species.

With at most one distinct shared label we get D = 0, hence
2B ≤ L ≤ min(A,(3−s)B), impossible since A ≤ sB.
With exactly two distinct shared labels there is at most one possible
mixed triangle using the A path of length one or two between them.
Indeed the simple five-cycle supplies at most one such path in
either direction taken together. If B contributes one step it is
unique since at most one endpoint is duplicated. If B contributes
two steps and B has a repeated internal label, the required incoming
and outgoing edges at that label are uniquely fixed by the two
distinct shared labels (which in that case are not repeated). If a
shared endpoint repeats instead, the nonrepeated other endpoint
fixes the two-step path unless its intermediate label repeats, which
would require a second repeat. Thus D ≤ B and L ≥ B. Necessarily
s = 2 and L = D = B. The B slots must be distinct, since otherwise
the eight distinct joint lengths are independent, preventing one-T
blocks. The single triangle has a one-step path in one species and
a two-step path in the other, both between consecutive shared labels
in their shared cyclic orders.

The remaining case has three different shared labels, s = 3, all
eight lengths independent and L = 0. For each unordered pair of
shared labels consider the gap in each species joining them without
the third shared label, measured in steps. The two gap lengths have
opposite parity for **each** pair. Indeed the parity triples differ
in an odd number of positions since 5 and 6 have opposite parity.
If they differ in only one, alternate signs on B and on A except
for a single agreement somewhere in that discrepant gap. These signs
can agree at all shared labels by choosing the starting sign on A,
so independence realizes a rational-linear assignment with four and
six changes, violating [variation](block-sign-variation.md).

If the shared cyclic orders are the same, any mixed triangle traverses
all three shared gaps in direct steps, choosing for each gap the
unique possible species by parity. Thus at most one such triangle
exists, contrary to D ≥ 2B. For opposite orders, a mixed triangle
must use one gap in each direction on one shared pair. Indeed a
two-step path via the third shared label would require a direct
return in the other cycle, whose return instead passes that third
label. The three gap sums are odd, each at least three, and total
eleven. They are 3,3,5. Each of the two triangular gaps contributes
at most B occurrences from its indexed B corners. Both are therefore
angle-legal and saturated, and D = 2B.

## The remaining stars and their directed circuits

In both cases D = 2B−L, hence M = H+L = F−D. In clean windows every T
has a matched spoke, every unmatched full star exactly one mismatch,
and each mismatched block has either one or two internal T's. The two-T
blocks are swaps of X,Y against Y,X with X different from Y. For
three shared labels this follows from independence. For two shared
labels the nine different lengths have exactly one rational relation
up to scale, given by a one-T block, long side minus two shorter
sides. The relation has coefficient sum −1 and is primitive since
its long term occurs once. A two-against-two equality therefore
cancels identically. A one-against-three relation, of coefficient
sum −2, would be twice the one-T relation, impossible because its
sole positive coefficient is one. This proves the swap assertion.

Write each bank in tile boundary order, so the two traversals have
opposite physical directions. At a T between consecutive bank sides
X,Y the two corners form a directed path X to Y of length two
through the matched spoke. At an end where one bank starts at X
and the other finishes at Z the full star supplies a length-three
path Z to X through its two matched rays. These paths include
all the indicated native corners once. In particular:

* Each swap has both banks reading X,Y. Pair each bank's T with the
  full star at that bank's start. Together they trace a directed
  five-step closed walk, with the two T angles summing to π.
* A one-T block has short bank Y,Z and long side X. The paths in
  order are Y to Z, Z to X, X to Y, of lengths 2,3,3. They form
  an eight-step closed walk.

After removing the saturated triangles, no B corner of their B paths
remains. In the two-label case the remaining directed graph is the
A cycle and the complementary B gap, the latter closing through
the complementary A gap to a cycle of length eight. In the three-label
case it is the A cycle and the remaining B gap, closing through the
remaining A gap to a cycle of length five. Here one may keep all A
edges as possibilities even when their remaining count is zero.
In either case there are just the two simple directed cycles described,
since the additional B path has private internal vertices and no
other B edges remain. No walk of length five or eight can concatenate
two such cycles.

A swap cannot use the pure A cycle because its consecutive T angles
would give a supplementary pair. Thus for two labels all blocks
with mismatches have one T, and for three labels all such blocks
are swaps with the five-step mixed cycle. Every remaining B corner
occurs B times, so the mixed circuit occurs B times. Since each circuit
uses one T, we have A = B in both cases. In particular all triangular
and complementary paths partition the actual indexed prototype corners.

The cuts of the nontriangular cycle into paths lie at private labels.
For one T, each join uses one and the same native side at its two
endpoints, so it cannot change species, unlike either shared label
on that cycle. For a swap the pairing at X uses the same native
side, so X is private. Both five-step circuits on the block use the
same directed cycle and the same cut labels. At Y the terminal
corner of the T path on one bank and the initial corner of the full
path paired with the other bank belong to the same Y side. Thus Y
is private as well. Choose one occurring block to fix all cuts and
angle sums, allowing other blocks to make different choices.

## A four-face flat surface

Use two indexed copies of each oriented species, indices in Z/2.
A whole private side pairs to the other copy of its species in the
same slot with index change 1. Each shared side pairs across species
with an index change h assigned to that label. Take the two endpoints
of each triangular gap to have different h values. This is possible
for the single triangular gap in the two-label case and the chain of
two triangular gaps in the three-label case. All whole pairings
reverse boundary traversal. Traversing a path of native corners across
its internal matched rays changes the copy index by the sum of those
ray changes. Each triangle closes in three steps, with one private
flip and two shared changes totaling one modulo two.

For the one-T block, let r,t,u be the index changes on the three
paths Y to Z, Z to X, X to Y. Their sum is zero modulo two, since
the five internal rays comprise three private flips and the two
shared changes totaling one. For each i glue the short bank
Y_i,Z_(i+r) against X_(i+r+t), using the observed lengths and
opposite boundary traversals. These two gluings use every cut side
once. The T link closes through r and the straight sector in X,
and the end links close through t and u respectively.

For a swap write r for the change through the T path X to Y and
t through the full path Y to X. Their sum is one, since the three
internal rays consist of one private flip and the two shared changes
at endpoints of the remaining gap, which are equal. Glue the bank
X_0,Y_r against X_1,Y_(1+r) with opposite traversal, subdividing
at the two observed breakpoints. The T links close by the r pairing
and the straight sectors of the opposite sides. The end links close
since t = 1+r. The lengths differ, as in the observed block.

For clarity the bank gluings pair the coinciding elementary intervals
isometrically after subdivision. At each stated link the native
corners are distinct indexed corners, and any straight sector is at
an interior subdivision point. Thus each described circuit is a
circular link with no premature closure. These exhaust all corners
and straight sectors and have total angle 2π each. The four faces
are connected by the shared pairings with both index changes. The
result is a closed connected orientable flat surface, hence a flat
torus whose universal cover develops to the Euclidean plane with
rank-two translation deck group, as in the
[ring proof](distinct-length-obtuse-pentagon-higher.md#4-full-side-flat-torus-and-periodic-plane-tiling).
All paired sides are those of the original polygons. No priority
claim.
