# Complementary pentagons via the first joins on a block

19 December 2026. [Independently reviewed](../reviews/zero-metric.md). No
new metric or priority claim. The proof uses [matched triples](zero-g.md)
and the [95 sufficient angle systems](parity-five-one.md). It does not
use the discrepancy space, strictness of the spoke bound or the table
for two joins.

**Theorem.** Take two genuine convex pentagons with cyclic side words
P = 01234, Q = 02413. Equal digits are equal lengths. Assume every
equality of two nonempty lists of lengths, repetitions allowed, with
at most **8192 combined terms** is a permutation. If the pair tiles
the plane, it admits a doubly periodic tiling. Hands, contacts, and
omissions are unrestricted. In particular this covers rationally
independent lengths.

## Counts and length errors

Suppose no doubly periodic tiling exists. Exclude consecutive
supplementary angles by the
[periodic singleton construction](pentagrid-pentagon-angular-reduction.md)
and exclude all 95 sufficient systems. The cells there use only
whole matches or permutations on at most three sides per bank.
The 85 checked gluings work here since different proper prefixes with
different multisets cannot have equal lengths. The other ten angle
pairs use whole sides.

Take common subsequential limits per tile on growing squares in a
witness. We use the notation and block decomposition of
[matched triples](zero-g.md). In particular H counts T's, M counts
mismatched rays between native corners, C counts T's with distinct
outside labels, D = H−M. At a full triple we count Z for three matched
rays, S for one mismatch, B for at least two mismatches. W sums the
number of mismatches less one on each B triple. At two-corner T's,
U counts a mismatched spoke, L a matched spoke with distinct outside
labels and V the remaining case. Let Q₄ count full vertices with at
least four corners and H₃ count T's with at least three. On these
respective classes K sums the excess over four corners and J sums
the excess over two. R counts mismatches on the union of the two
classes. Thus

    H = L+U+V+H₃,       M = S+U+B+W+R,
    H + 2(Q₄+K+J) = 1,  Z+S+B = 1+K+J,
    Z = D + W + U + R + 2Q₄ + 3K + 3J.

These are incidences and angle sums, unaffected by length relations.
The upper bound Z ≤ 2/3 and the center incompatibilities from matched
triples use only distinctness of the labels and exclusion of periodic
systems, so still hold.

Let e count complete blocks whose banks are not permutations. A
nonwhole finite block has exactly two mismatched ends. With n combined
sides its n−2 internal T's give contribution n−4 to D. This is at least
8189 on a nonpermutation block and nonnegative on a permutation block.
In all block counts below cut or unbounded blocks cost only O(side
length of the window) ends by the fixed-width collar. We retain their
internal T's in the upper bounds, regardless of how numerous. Hence

    8189e ≤ D ≤ Z ≤ 2/3,        11000e < 1.

Each nonwhole permutation block has at least one change of label
within each bank. Thus M ≤ C+2e ≤ H−V+2e. For each of the 15 nontrivial
bipartitions of the labels, mismatches crossing the cut number at most
the T's whose outside pair crosses it, plus 2e. Indeed a permutation
block with a crossing mismatch uses both parts on each bank.

We record the small adjustment to the lower bound on Z. Ends of
nonwhole blocks other than swaps have frequency at most D+4e.
Permutation nonswaps give at least four internal T's for two ends.
Allow a loss of four on each nonpermutation block. Thus the
[mirror count](zero-g.md#counting-the-remaining-mirrors) applies
with 3D replaced by 3D+12e in its bound on N+I, using its local
arguments for swaps unchanged. Its other uses of the length hypothesis
are covered by the periodic exclusions. With V ≤ D+2e this gives

    1−Z ≤ 3D + 12e + V + 5U + 6J + 5B + 3R + 4Q₄
        ≤ 5Z + 14e.

We use 6Z ≥ 1−16e.

## Whole rays and two uses of a change

A dart is an indexed corner and one of its incident sides. Write
d' for the other end of that side. At d let u(d) count outside darts
of T's, and y(d) count darts of mismatched rays. For a matched ray
use the unordered pair of its two darts, with repetition allowed.
Its count equals the count for the flipped pair at the other end,
since equal starts match whole sides. For each dart d,

    u(d) + y(d) + matched occurrences of d = species proportion.

Here repeated darts count twice. The sum of u is 2H and that of y
is 2M. A mismatch start has an outside dart at the far end of its
side unless that bank has just one side. This exception is possible
only on nonpermutation or cut blocks, so y(d) ≤ u(d')+2e.

For each indexed side count its copies with both ends outside on
L joins. Their count is at least the sum of L uses at its two darts
less u(d)+y(d), since the latter counts all nonwhole copies. Write
b for the total of these double uses. On a bank with k changes of
label such a side lies between successive changes, so contributes
to a total of at most max(k−1,0). Permutation blocks have a change
on both banks. Charge at most k on a nonpermutation bank, and also
on a cut bank by charging the first of each counted pair of changes
in one traversal direction, up to a bounded collar error. This gives

    b ≤ C−M+2e ≤ Z+L−1−W−R+2e,

using C ≤ L+U+H₃ and J ≥ H₃.

We now count a second phenomenon. Call an outside dart at an L join
**incompatible** if the other end of its side is at a mismatch whose
unordered pair of labels differs from the outside pair. Write A for
their total. We claim

    A ≤ 2(C−M)+8e ≤ 2(H−M−V)+8e.

Indeed let k be the total number of changes on the two banks of a
nonwhole permutation block. For k=2 the labels at the two ends of
every change are the same pair as at either mismatch. The value 3
is impossible. Three or more distinct labels require at least two
changes per bank. With only two labels the different starts and
different finishes force the numbers of changes to have equal parity.
Thus if any incompatible dart occurs, k ≥ 4, and there are at most
four such darts, bounded by 2(k−2). On a nonpermutation block even
k=0 costs at most an additional eight in this bound. Cut blocks
contribute negligible ends.

For each indexed L join i and each of its outside darts a, let O count
uses of a' on mismatches with a different label pair, counting only
mismatches on S and U. Let l be the frequency of i. The contribution
to A from that join and dart is at least

    l + O − u(a) − 2e.

Indeed all but at most 2e of O lead to outside darts a. Intersect
those uses with the l uses among the u(a) occurrences. This bound
applies separately at each join and dart. Their actual contributions
are disjoint.

## Finite projection

The [verifier](../searches/zero-metric.py) keeps exactly the low stars
Z,S,L,U,V. The larger stars and the triples with two or three
mismatches are allowed through their aggregate counts with no angle
test. No bound on their valence is needed.

Index corners before the outgoing sides by 0 to 4 on P and 5 to 9
on Q. A sign +1 points to the outgoing side, −1 to the incoming one.
As in [mixed parities](bank-parities.md), list sectors by their first
dart, comparing the other dart with the first of the next sector.
Take the minimum under reversal (also switching darts), and cyclic
rotation for full stars. Enumerate all lists of two sectors on T's,
and all triples with at most one mismatch on full stars. Exclude
adjacent supplementary corners and triples of three consecutive
corners. The latter would make the remaining two angles supplementary.
This gives 300 stars on 175 distinct angle equations. Only a star
with the correct sum (π or 2π) may have positive frequency.

There are 450 nonnegative columns. Alongside the 300 stars take
two species counts with sum N = 1, seven counts B,Q₄,K,H₃,J,R,W,
50 matched ray counts, 20 each for u and y, ten double-use counts,
40 incompatible counts and e. The 50 ray types exhaust the possibilities
at every valence. Each label occurs on four darts, giving ten unordered
pairs per label with repetitions. Use all equalities and bounds above,
W ≥ B and J ≥ H₃. Each matched pair, outside dart and mismatch
dart count must cover all its occurrences on the enumerated stars.
In each cut inequality retain only enumerated mismatches and allow
H₃ alongside the enumerated crossing outside pairs. Use N in
place of 1 in the count formulas and impose N ≥ 1.

Normalize the positive Z centers by affine changes of names modulo
five and exchange of species. They are nonempty by the lower bound.
Each species has at most two centers, consecutive on its cycle, and
no name occurs on both. A single center normalizes to P0. With one
of each, put the P center at 0 and use negation to leave Q1 or Q2.
Otherwise take P0,P1. A lone Q center is 2,3 or 4, with 4 equivalent
to 2 under i ↦ 1−i. Two Q centers must be 2,4. For each case impose
the angle equations of its centers and zero count for all other Z
stars. No lower bound on an individual positive center is used.

## Certificate

The [integer lists](../certificates/zero-metric.json) give linear
combinations of the rows, indexed from zero with inequalities first,
equalities second. Inequalities are written with left side at least
right side. In the verifier signed column numbers denote repeated
summands with coefficients +1 or −1. A loss of t means that t copies
of the e column have been added to the left side.

Each list is checked using integers. All inequality multipliers are
nonnegative, the combined right side h is positive, the e coefficient
is at most 11000h, and every other positive coefficient belongs to
an enumerated star. Thus at least one of those stars must occur
with positive frequency, since 11000e < 1. Impose the disjunction
of their angle sums. For each case the exact real solver checks these
disjunctions, the center sums, native angles strictly between 0 and
π, both polygon sums, exclusion of consecutive supplements and
failure of all 95 sufficient systems.

    centers      lists    result
    P0              38    UNSAT
    P0Q1            52    UNSAT
    P0Q2            56    UNSAT
    P0P1            90    UNSAT
    P0P1Q2          46    UNSAT
    P0P1Q3          65    UNSAT
    P0P1Q2Q4        23    UNSAT

This contradiction proves the theorem. Replay with assertions in
the repository lock, Python 3.12.16 and Z3 4.16.0, default settings,
no explicit seed or timeout. There is no separate trace of the
angular UNSAT answers.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/zero-metric.py

For provenance, numerical linear programming suggested multipliers
by seeking counts minimizing mass on blocked angles. At infeasible
supports a dual search sought combinations with positive coefficients
confined to the blocked stars, allowing the e error. Candidate
coefficients were rationally reconstructed and denominators cleared.
This scouting, including preliminary projections and interrupted
solver runs, is discarded reconnaissance. The certificate check above
requires neither the optimization nor its branch choices.

The result gives no decision for arbitrary short length relations
or for general pairs of convex polygons.
