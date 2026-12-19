# Two shared labels and one additional short metric relation

18 December 2026. [Independent review](../reviews/pentagon-extra-metric.md) passed for the revised case split. No priority
claim or new tiling. Uses the [short sign count](short-sign-cutoff.md)
and [transverse charging](pentagon-three-shared-cutoff.md).

## Claim

Take two genuine convex pentagons each with five different lengths,
exactly two shared. Assume neither has consecutive supplementary angles.
Choose boundary directions and names, exchanging species if needed, to
obtain one of the three rows below. Different letters are distinct.

    UVabc   UVdef
    UVabc   UdVef
    UaVbc   UdVef

With cutoff N=50000, take differences of multiplicity vectors of
equal-length lists of at most N sides **combined**. Assume their span
is one-dimensional and its generator has nonzero coefficients among
both abc and def. Only the signs of its nonzero coefficients matter.
Exclude the following supports with the indicated sign splits (order
of the two parts immaterial).

    Row 1   none
    Row 2   Ub | f     Vb | e     ae | b     b | cf
    Row 3   U | ad     V | ad

Then if there is any tiling there is one with at most N incidences
combined in every block. If there is a periodic tiling there is such
a doubly periodic one. Reflections, partial contacts and omissions
are permitted. Thus the finite angular signature together with these
short data suffices for both existence questions by angular transfer.
In particular no support of size at least four under these hypotheses
needs an exception. This does not decide the remaining signatures.

## Finite sign obstruction

Use every label signing giving four cyclic changes on each species,
modulo global reversal, except those agreeing with the generator signs
on its support up to overall reversal. Each retained test gives at
least two block changes for any complete block of size at most N.
Indeed zero changes would require constant opposite signs on the two
banks before multiplication, so no common term and a forbidden sign
pattern. There are 1 to 17 tests as checked below.

Use the square graph of the short sign count. Ordinary blocks are
complete of size at most N with two changes per test. A good star has
zero walk excess on every test. Thus at most one unchanged gap per test
is allowed there, counting tile agreements and block agreements after
bank multiplication. Any agreeing tile gap forces a full triple or a
two-corner half-fan. Use free joins through two-corner half-fans where
both corners always change and the two bank sides always agree.

Consider a string of free joins. Its interior oriented sides have both
corners always changing. Store each as (v,y,x,z,w), a cyclic word read
in either direction with central bank side x. At a join of two such
states the transverse sides (fourth slot on the first, second on the
next) have equal signs throughout since they oppose the bank signs.
If bank slots are identical their joined ends must have the same index
by the consecutive supplementary exclusion.

Require an ordinary transverse block and good stars at the far ends of
**both** starting sides (common end at equality). With equal starting
labels the far corners cannot both agree on the same test. With unequal
labels define each label's mask as the tests where it differs from
the starting sign. On each bank these sets increase by inclusion, and
sets on opposite banks are disjoint. Indeed the start already contributes
one block change on every test, leaving at most one internal change
across both banks. Hence any nonempty mask label can occur on only
one bank. If one occurs then the difference vector is nonzero, so
these labels used are in the generator support, on banks determined
by coefficient signs up to reversal. Consequently when the
difference vector is nonzero, masks on its support must be nested
for coefficients of the same sign and disjoint for opposite signs.
This also holds trivially if all support masks are empty.

When the difference vector vanishes, both banks are permutations, so
all used masks are empty. With unequal starts both banks must have
at least two sides. Hence both far endpoints are interior T's with
an unchanged same-bank gap on every test. Thus both far corners must
always change. The replay bypasses mask comparisons in this case.
In all other unequal-start cases the shorter far T needs a change
on every test where its starting tile corner agrees. If such a test
exists, the next side has nonempty mask, so belongs to the support.
This gives the last necessary test in the replay's possible function,
allowing either starting side as the shorter.

The [replay](../searches/pentagon_extra_metric.py) lists the two
directions of every interior side and draws arrows subject to the above
necessary tests. Removing arrows without a successor twenty times leaves
those admitting twenty further joins. Thus the first two arrows of a
22-join string survive. Outside the exceptions either none survive or
we are in row 3 and every surviving arrow joins a to d or vice versa
with matched U or matched V. In the latter case the first two joins
use one of each. The two bottom sums are π, leaving 4π total for the
six upper angles at Vb,bc,cU,Ve,ef,fU.

At each matched far pair (cU,fU or Vb,Ve), at least one tile gap agrees
on some test. For a full triple let h be the transverse side, x,y the
other two sides there, z,w the third corner's sides respectively facing
x,y. The sum of the five indicators

    h=x, h=y, x≠z, y≠w, z=w

on **signs** must equal one on each test, counting unchanged gaps.
Enumeration leaves only bc or ef as possible third corners. In five
cases at least one pair admits no third. This is impossible since two
half-fans leave 2π for bc and ef, and one half-fan and one full triple
using either of those corners leave π for the other.

In the last two cases the generator support consists of two proportional
labels b,f or c,e, always of identical signs. A full triple must occur
and every possible third puts these two distinct labels across a ray.
Require again that its block is ordinary and the shorter starting
endpoint's far star good. All used masks on this block are empty since
both support labels have empty masks. But every corner incident to
either label agrees somewhere, impossible at the shorter far T.

## Accounting

Write B,P for counts of oversized complete blocks and other complete
nonordinary blocks, D for total changes on oversized or exceptional
blocks, X for total walk excess. As in the three-shared count,

    D + X + 2P ≤ 34B + O(R).

On oversized and exceptional banks cut at all nonfree adjacencies,
yielding at most 2B+D+X+O(R) free paths. Mark joins of interior
states failing either requirement (ordinary transverse block and both
good far stars). Also mark if at a good full far triple either
other ray fails these same requirements. Missing walks cost O(R)
throughout since at most two side lengths are traversed.

The mark count m satisfies

    m ≤ 10(B+P) + 50X + O(R).

A failed block end identifies the original join directly or specifies
the intermediate good full triple. At that triple each of three rays
could lead back to the original join, determined by the common whole
side going back (the secondary test is needed only after a matched
primary ray, so apply it only then). This costs at most four charges
per failed block end. A failed star of k native corners has at most
2k incident native side ends, each specifying one predecessor via the
opposite endpoint. Each predecessor can be the original join or allow
at most three predecessors as before. Since k ≤ 5 times that star's
total excess by the turn sum, this fits the displayed bound.

There cannot be 22 consecutive unmarked interior joins. Thus a path
with j marks has at most 25(1+j) sides, including both ends. Total
incidences n on oversized and exceptional blocks satisfy

    (N+1)B ≤ n ≤ 25(2B+D+X+m)+O(R) ≤ 43650 B + O(R).

This forces n=O(R). Apply the clean disk limit and periodic replication
arguments of the short sign count separately.

## Replay

Run with assertions in the locked arisearch environment.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_extra_metric.py

Deterministic exhaustive Python standard library check. No solver, seed
or resource limit. All ternary vectors on eight labels with both signs
and both private groups represented, modulo negation, give 2846 per
row. The five choices of agreeing corner per species and relative sign
enumerate all tests. The graph has at most twenty states. No metric
realizability pruning is used. Completed output counts by row follow.

    row    short   half   proportional   open
     1     2846      0        0            0
     2     2842      0        0            4
     3     2837      5        2            2

Open counts represent only failures of this obstruction. No claim is
made for generators internal to a species or multiple relations.
