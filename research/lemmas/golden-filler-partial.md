# Partial contacts with a regular pentagon and a 2,3,4⁵ heptagon

18 December 2026. Internal computer-assisted proof, fresh review pending.

**Claim.** Let P be a unit regular pentagon and Q a convex heptagon
with angles 2,3,4⁵ in any order in units of 36°, with arbitrary positive
side lengths. If the pair tiles the plane with unrestricted contacts and
both hands allowed, it has a tiling with a translation.
The proof uses [the chain lemma](golden-filler-chains.md), including
its elementary bound of five unit sides on Q.

## Local rules with bounded errors

Work in the original tiling, counting in squares of side R. By
[boundary parity](golden-filler-parity.md), at most O(R) tiles and
stars violate the equality rules. Every fixed-radius neighborhood of
these exceptions still involves only O(R) tiles. All local claims below
apply away from such exceptions. All totals allow additive O(R).

Write p,q for tile counts, z for 2233 stars and f,g for F23 stars with
host P,Q respectively. Every P pays exactly once, either at a 334 with
one Q of size 3, at a 2233, at a flat switch on itself or at a native
corner on a flat Q. Therefore

    p = q + 2z + f + g.

Each P has exactly three PQ intervals. Indeed a native cost joins two
PQ sides, with the remaining sides alternating, while a flat cost means
six alternating intervals. No other subdivisions occur on P.

At a P host the PP part of its divided side has length strictly between
0 and 1. Its opposite P starts at that division and must extend beyond
the host's endpoint because both side lengths are one. It cannot itself
be subdivided before this endpoint, since the original host has already
paid. Thus the opposite P hosts another F23 at this endpoint. Both
P's spend their sole cost on this stagger. The tip Q at the original
division consequently has one short PQ side (against the host) and
one full unit PQ side (against the other P). Neither can be subdivided
along Q because a division on Q would require the incident P to pay
again. At their far ends both meet a cost-free P corner with PP on its
other side, hence a 334 with Q of size 4.

On a Q host each division has a PQ portion on one side and QQ on the
other. The PQ portion is a full unit because the incident P pays at
that division. It must reach a native endpoint of the host side, since
a second division would make the same P pay twice. Its far endpoint
is again a 334 with two P's. Thus a divided Q side has one QQ segment
with a unit removed at one or both ends. The native Q tip at this
division exposes a full unit PQ side for the same cost reason.

## Finite boundary alphabet

At a Q corner list the end labels on the preceding and following sides
in a fixed traversal of the prototile. The full choices are

| angle | pairs | meaning |
|---|---|---|
| 3 | AV VA | transition at a 334 |
| 4 | UU BV VB CC | two P's, transition, or 244 |
| 2 | DD VE EV VV WN NW | 244, Q-host F23, 2233, or P-host F23 |

A,B,C,D,E border QQ. A and B pair across QQ, C pairs with C or D,
D with C, and E pairs with the flat Q host H. V borders P at its
native cost and U borders P at a cost-free 334. W,N denote the short
and full sides at the stagger, respectively.

Join facing labels of successive corners on Q. A whole unit PQ side
('=') allows UU, UV, VU, NU, UN. A short PQ side ('<') allows UW, WU.
In particular two native costs on one P side are impossible. Otherwise
both labels must be drawn from ABCDEU, replacing each U by H to
indicate the unit removed by a cut. Store this pair unordered because
both hands are allowed. Its QQ segment length is the native length
minus its H count and must be positive. This exhausts the possibilities
by the preceding local rules.

For a Q pattern let m count '=' sides. Summing gives

    sum m = 3p − f − g = 3q + 6z + 2f + 2g.

Indeed exactly f short intervals and g intervals on divided Q sides
must be removed. For clarity, the tip at a Q-host F23 also contributes
its own ordinary unit side. Hence the mean-zero charge on a pattern is
m−3 minus 3 for VV, 2 for WN/NW, **2 for VE/EV**, or 0 for DD.
Three further charges with total O(R) are

* count of B minus one, by pairing A with B,
* count of C minus twice the count of D, by the two 4's at each 244,
* count of H minus count of E, by pairing at Q hosts.

If Q has at most three unit sides the first count already implies
z+f+g = O(R). Otherwise its unit positions form a four- or five-subset
of the seven sides.

## Replay of the remaining cases

Index corners from 0 at the tip, with angle 3 at j=1,2,3 up to reversal.
Side i follows corner i. In the basis 1,w with w = exp(iπ/5), the
directions are the powers 0 through 7 omitting j. Compute their
coordinates by the recurrence v(n+2) = φ v(n+1) − v(n) with
φ=(1+√5)/2. Impose both real closure equations and the specified unit
positions. The script checks consistency and dimension at most one for
every system it uses. On a line of solutions cut the parameter at all
isolated equalities of differences between lengths (including constant
zero) to integers from −2 to 2. Test each cut and each complementary
interval, including the two tails. This suffices even for arbitrary
real lengths since all sign, unit and QQ matching tests are constant
there. Arithmetic is exact in the positive embedding of Q(√5).

For each unit set discard incompatible patterns and repeatedly remove
any pattern lacking a possible QQ mate for some segment. A mate must
match both endpoint labels in some order and have equal residual length.
The preliminary pass relaxes the length test. Also, whenever one charge
has only one weak sign on survivors, remove all patterns with strict
sign. Each removal discards at most O(R) occurrences in an actual
tiling, by bounded neighbor counts or the charge total. Only finitely
many removals occur. Stopping early when all tips are DD is safe.

Run from repository root with assertions enabled.

```
mise exec -- conda run --no-capture-output -n arisearch python research/searches/filler_probe.py
```

The exhaustive output is

```
j=1 patterns=229 groups=12 samples=29 exceptions=0
j=2 patterns=587 groups=35 samples=109 exceptions=1
j=3 patterns=546 groups=36 samples=137 exceptions=1
```

Here groups count unit sets remaining after preliminary pruning with
some non-DD tip. Samples count tested positive metrics with the correct
unit set after partition. In either exception there are five unit sides
and the two other directions are independent, so each represents a
single metric. Outside the exceptions all surviving tips are DD.
Thus z+f+g = O(R), including in the cases of at most three unit sides.
Fixed-radius neighborhoods of all remaining divisions and defects
have area O(R), yielding arbitrarily large whole-edge disks. Normalize
at a central tile and take the finite-choice diagonal limit as in the
chain lemma. The whole-edge result now applies.

## The two exceptions

For r = √5 the script checks exactly the following residual patterns,
one per exceptional metric, without any coexisting DD pattern.

| j | lengths from side 0 | corner pairs from corner 0 |
|---|---|---|
| 2 | r,1,(3−r)/2,1,1,1,1 | VE UU VA BV UU UU UU |
| 3 | 2,1,(3−r)/2,1,1,1,1 | VE UU VB AV UU UU UU |

For drawing, start at 0 in the complex plane and add successive length
multiples of the powers of w from 0 to 7 skipping exponent j.
Both rows have side sequence EH, =, AB, =, =, =, =.
Side 0 has QQ from its start to one unit before its end, then PQ.
Side 2 is entirely QQ. The two PQ
arcs between successive QQ segments consist of sides 3–6 and of
the end of side 0 followed by side 1, respectively.

In arbitrarily large disks only this pattern occurs, by the bounded
error argument. A diagonal limit now does preserve divisions because
their exact positions on the Q sides are fixed, P sides are undivided,
and all contact intervals have lengths bounded below by a fixed
positive number. There are finitely many relative poses for each
segment. As for whole edges, adjacency balls cover growing disks by
the uniform bound on the number of tiles meeting a fixed disk and
paths avoiding vertices. Thus a plane tiling exists using only the
indicated pattern if the original pair tiles.

Follow PP chains in that limit. All PP sides are whole. Each P has a
double on one bank (the pair of PQ sides around its cost) and a single
on the other. At a double's cost the Q changes, including at a flat Q
host. At each PP endpoint one Q continues, by the 334 star. Thus the
lengths of Q arcs between successive costs on either bank are 2 or 4.
Each such arc contributes one side at each bounding double, so successive
doubles on that bank have either zero or two intervening singles.
These statements also hold on the bi-infinite lift of a closed walk.
There is no infinite tail of singles on a bank since a single Q would
have to continue indefinitely despite having at most four successive
PQ intervals. Hence in the word of bank choices every maximal run
has length exactly two. This yields alternating pairs of turns
+36°, +36°, −36°, −36° up to phase.

The center path has equal steps of directions −36°, 0°, 36°, 0° about
a suitable axis, up to cyclic shift. Each step advances strictly, so
the walk cannot close. The strip repetition proof in the chain lemma
applies verbatim with four steps per period. In detail the paths are
disjoint periodic graphs with parallel axes, since nonparallel graphs
must cross. There are infinitely many since Q always touches P.
Oriented along a common axis, two paths agree up to translation by
matching phases, including the cut pentagons fixed by the outgoing
step and center. Their gap has positive minimum by periodicity. Stack
translated copies of the intervening strip, rejoining these pentagons,
to cover the plane with a nonzero translation symmetry.

Neither exceptional metric has been proved realizable by this argument.
The result concerns the existence of a periodic alternative, leaving
possible sparse defects in the original tiling unclassified. Unequal P
side lengths invalidate the stagger argument.
