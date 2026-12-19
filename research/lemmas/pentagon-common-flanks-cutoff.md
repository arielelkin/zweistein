# Pentagon pairs with common flanks

18 December 2026. Analytic draft pending independent review. No novelty
claim or specific metric example. Uses [the short sign test](short-sign-cutoff.md)
and extends [the three-shared argument](pentagon-three-shared-cutoff.md)
to certain higher overlaps.

Consider genuine convex pentagons with five distinct lengths each, using
arbitrary contacts and isometries. Assume no consecutive supplementary
angles in either one (otherwise use the
[singleton alternative](coherent-pentagon-pair.md)). Assume every
equality of two nonempty lists of native lengths with at most 160
entries **combined** is a permutation, allowing repetitions. Read
their cycles of lengths, in independently chosen directions, as

    P = U X V A B        Q = V Y U A D

with equalities among letters permitted only for X=Y and B=D, either
or both. If the pair tiles, it has a tiling with at most 160 incidences
per block combined. If it tiles periodically it has such a doubly
periodic tiling. This gives a finite signature reduction by
[angular transfer](finite-angular-signatures.md). It does not decide
the resulting finite list.

## Tests and joins

Number corners 0 through 4 by the slot just before them in each
displayed word, starting at zero. Use these signs on the labels.

* U,V are positive, X,Y negative throughout.
* Take A positive with B,D both negative, or A negative and B,D
  arbitrary respecting any equality between them.

There are three or five tests. Each has four changes in each species.
The unique agreement is corner 2 when A is positive. When A is
negative the agreement is corner 4 if the last letter is positive
and corner 3 otherwise. In particular every top corner (2,3,4)
agrees somewhere.

Use the square counting graph of the short sign test. A good physical
star has zero walk excess on all tests. At most one gap agrees per
test on such a star, including tile gaps and block gaps with bank
sign factors. If a top corner occurs then the native star must be
a full triple or two-corner half-fan by the turn sum. Call a block
ordinary if complete with at most 160 slots and exactly two changes
on each signed block rotation. A free bank join is through a
two-corner half-fan at which the two bank sides agree on all tests
while both native corners change on all tests.

In a path of free joins every interior side is X on P or Y on Q.
At a join between two interior sides the transverse sides are U or V.
Require that transverse block to be ordinary and the far star at the
end of the shorter starting side to be good (common end for ties).

1. If transverse labels differ, both banks of the transverse block
   use the same multiset, and its initial end contributes a change
   on every test. A test seeing both signs on one bank gives a
   change on each bank and therefore at least three changes. Thus
   at every internal break the same-bank signs agree on every test.
   The shorter starting side ends at such a break with a top corner,
   contradicting goodness there.
2. With equal labels the transverse match is whole. Two tiles of
   one species would repeat a top corner at the far star, impossible.
   Hence the species alternate with aligned flanks U/U or V/V.

Suppose two consecutive interior joins pass these requirements.
They use both flanks, giving two bottom angle sums of π and the
total of all six top angles equal to 4π. The far stars contain the
pairs P4,Q2 at U and Q4,P2 at V. At least one is full since otherwise
the two apex angles P3,Q3 would sum to 2π.

At a full U star the third corner cannot be 2 or 4 of either species
because of repeated agreement on the first test or the test with
A negative and B,D positive. A bottom corner has fixed signs on
each side throughout. On those two tests the signs of B and A
both reverse. Across each of the two remaining rays the signs
must match before bank multiplication on both tests, since one
tile gap already agrees. This rules out a bottom corner. Thus
the third corner is P3 or Q3. For distinct B,D it cannot be Q3,
since A,D negative and B positive gives two tile agreements.
At V the analogous conclusion interchanges P,Q. Consequently
the two far angle sums are complementary to P3 and Q3 respectively
in a full turn, possibly interchanging these apex roles when B=D.
The second equality follows from the total 4π even if just one
full star was used.

## Periodic alternative

Glue P and Q along U/U and V/V in opposite boundary orientation.
This gives an annulus with one straight boundary X,Y and the other
boundary A,B,A,D starting at the V join. Glue two copies along
this four-edge boundary by reversing boundary order, exchanging
endpoints of each B and each D between copies and swapping the
two A edges. The U join then meets P3 and V meets Q3, in both
copies. For the interchanged option with B=D exchange endpoints
of each A instead and swap the B,D edges. Each glued link has
angle 2π by the preceding sums. Glue the straight boundary circles
in opposite order matching X and Y respectively. The connected
compact orientable flat surface develops to a doubly periodic
tiling by the universal cover argument of
[bank deformation](bank-length-deformation.md). All sides match whole.

## Count when the periodic alternative fails

Write b for the number of complete oversized blocks, p for the number
of other complete blocks failing ordinariness, d for the total block
changes on oversized and exceptional blocks, and x for total walk
excess. Exceptional means incomplete or unbounded, numbering O(R)
in the side-R square. The short sign count and permutation hypothesis
give

    d + x + 2p ≤ 10b + O(R).

Indeed small complete blocks pay two per test and the nonordinary
ones at least two extra by parity. On both banks of oversized and
exceptional blocks cut included strings at nonfree joins. There
are at most 2b+h+O(R) free paths with h ≤ d+x+O(R) since each
nonfree join costs a change or uses a distinct half-fan walk excess,
except in the fixed boundary collar. Mark interior joins failing
the transverse block or far star requirements above. Their count m
satisfies

    m ≤ 2(b+p) + 5x + O(R).

Each transverse block supplies at most its two ends. A bad far
star of k corners has excess at least one and at least k−4 by
the turn sum. Charge the top corner on the shorter starting side,
breaking ties once. Each such corner specifies the unique flank
and hence the original join. Missing walks are confined to the
fixed boundary collar. These are the same estimates as in the
[three-shared count](pentagon-three-shared-cutoff.md).

With no two consecutive unmarked interior joins, each path has
at most four sides plus twice its marks. The total n on oversized
and exceptional blocks therefore satisfies

    161b ≤ n ≤ 4(2b+h) + 2m + O(R) ≤ 152b + O(R).

Hence n=O(R). The clean disk limit and periodic replication in
the short sign test give the claim.

## Four further word pairs

With P=AXBCD the following Q words also satisfy the same cutoff
under the same permutation and genuine distinct-side hypotheses,
where all different letters now denote distinct lengths. The rows
give sign tests in alphabetical order ABCDXY (omit Y if absent).

    YADBC   +++---  ++---+  ++----  +-+-+-  +-+---
    YADCB   +++---  ++-+--  ++----  +-+-++  +-+-+-  +-+--+  +-+---
    YCBAD   ++---+  +-+-++  +-+-+-  +-+--+  +-+---
    XADCB   +++--   ++-+-   ++---   +-+-+   +-+--

Direct substitution gives four changes per test per species and
no side whose two corners both change on every test. Thus no
two free arrows occur consecutively. Use the directed short sign
test with a=1 and t≤7, giving cutoff at most 32.

These families leave open for this method, for example, P=AXBCD
with Q=YABDC, YCABD, XABDC or XCABD. The proof does not treat
additional short nonpermutation relations.
