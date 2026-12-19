# A finite transfer test for AXBCD and YCABD

18 December 2026. Draft pending independent review. Exact finite Z3
tests, no priority claim or new example. Uses
[depth-four rays](pentagon-flank-depth.md), [cycle drift](bank-cycle-drift.md),
[strip transfer](bank-strip-transfer.md) and their cited sign, angular
and rooted-graph results.

Take two genuine convex pentagons with length cycles in some hands

    P = A X B C D          Q = Y C A B D.

Assume all six letters denote distinct lengths and neither polygon has
consecutive supplementary angles. There is a computable positive integer
N independent of all metrics with this property. If all length equalities
on at most N slots **combined** are permutations (repetitions allowed),
plane tileability and existence of a tiling with a nonzero translation
are determined by the finite angular signature together with these
label data. This uses all hands, partial contacts and omissions. The
proof yields an algorithm for N without evaluating that integer. There
is no bound here on actual block lengths. The resulting finite list is
undecided. This does not treat the five-shared arrangement with X=Y.

## Local data

Use units of π. Take one sign test, positive on A,B,Y and negative on
C,D,X. Each pentagon changes four times. Use the square graph of the
short sign count. A physical star is good if its walk has zero excess.
Thus each full triple or two-corner half-fan has exactly one unchanged
gap, and each full quadruple or three-corner half-fan has none.
No higher valence is good. A block here is ordinary if complete with
the same multiplicities on both banks and exactly two changes. There
is **no size restriction** on ordinary blocks.

Require a paired ray between consecutive native corners to pass depth
four as in the depth-four proof. At each positive depth require an
ordinary block, both starting sides' far stars good, and all paired
rays there passing the previous depth. Depth zero is automatic.
Use the following finite necessary tests, with no global geometry
assumption on the local alternatives.

At a whole match, the two far corners lie on a common star.
Try all four kinds of good stars, preserving their angle sums and
unchanged-gap counts. Additional full-star corners run between the
two remaining rays. In a three-corner half-fan one extra corner can
attach at either end of the given pair. At unequal starting labels
each side ends at an internal T, by the permutation condition.
Enumerate its two possible good fan sizes. If the starting labels
have the same sign then both banks have constant sign throughout
by the two-change budget. Require the next sign likewise. At each
enumerated star require previous-depth tests on the newly used paired
rays. One can omit a return ray toward the starting pair. There is no
requirement that the two T's from unequal starting sides choose
compatible completions.

A free join is a two-corner half-fan with bank signs agreeing and both
tile corners changing. It is good. Consider paths of interior states
of free banks, namely oriented sides with both corners changing. A
transition must use complementary angles, the same bank sign, and a
depth-four transverse ray. We study all simple directed cycles in
these finite state graphs, counting departures by length label. A
loop would require consecutive supplementary angles. The three
positive slots are P's A,B and Q's Y. The negative slots are Q's
C,D and P's X. The relabeling

    A→C, X→Y, B→D, C→B, D→A, Y→X

interchanges species up to reading direction and interchanges signs.

## Finite cycle tests

The [replay](../searches/pentagon-complement-cycle.py) uses the twenty
corner-side ports as in depth-four rays. At each of four levels use
210 unordered port pairs with repetition, with implication only from
a true pair to its tests. In the code one sign is stored twice as
identical bits for compatibility with the earlier comparisons.
Equal tile signs, equal same-bank signs and unequal across-bank signs
are unchanged gaps. In the additional valence cases every tile gap
changes, every paired ray has agreeing signs, and the two outside
sides of a half-fan have opposite signs. Thus the extra corner of
a three-corner half-fan at a whole match may be oriented against
either remaining ray, which have equal signs. All selected angle
equalities hold also in a second weak angle vector described below.
When no limit is required take it equal to the original.

On each sign use six states indexed by which end of the bank side is
its departure. The listed ports point down the transverse side there.
Successor state j is entered through its other end, indexed by toggling
the low bit. Enumerate permutations of 2 to 6 distinct states with
the smallest first. Reject an unequal transverse start with either
far corner agreeing, since the unchanged same-bank gap would prevent
goodness at that T. The remaining 59 candidates on each sign require
the join angle sums and depth-four tests. Three checks yield unsat.

1. Among the 1565 unordered positive cycle pairs with nonproportional
   counts, none can both pass at the same angles. Boolean ray witnesses
   can be united since lower-level requirements occur only positively.
2. One positive and one negative cycle cannot both pass except within
   the orbit of the angle list

       (6,4,7,6,1 ; 2,2,7,6,7) / 8.

   The orbit has four vectors, enumerated by all 720 permutations of
   letters preserving the unordered pair of unoriented cyclic words.
   Corner indices are shifted on reversal to retain the correct gap.
3. No positive cycle admits the vanishing scenario below, over 637
   choices of a cycle and nonempty subset of labels outside it.

For the exceptional angles in item 2 use the representative displayed.
The P edge headings in units of π/8 are 0,2,6,7,9, and the Q headings
0,6,12,13,15. Put r=sin(π/8), s=cos(π/8), t=sin(π/4). P closure
gives t(X+B)=r(D−C), then

    A = s(C+D)+t(B−X) > (s+r)C+(s−r)D > C.

Here s>r and s+r>1. Q vertical closure gives A=tC−sB−rD<C.
Thus no positive metric realizes these angles. All cycles at any
fixed admissible metric therefore have counts that are positive
integer multiples of one primitive vector w, if any exist.

## Preventing collapse of the cycle length

Suppose along a sequence of actual metrics a passing cycle has total
length tending to zero after normalizing the largest label to 1.
Pass to a fixed cycle and fixed choices in the finite tests, and to
convergent lengths and angles. By symmetry use a positive cycle.
The limit angles lie in [0,1] with pentagon sums 3. All selected
angle equalities persist. In the replay `angles` can be any genuine
vector in this subsequence, and `limit` is the weak vector. We
impose no consecutive nonsupplementary requirement at the limit.

The set of surviving positive labels is nonempty and avoids every
cycle label. On each polygon with any surviving label, form the
angular gaps between consecutive surviving directed sides by adding
all intervening exterior turns (including the turn off the starting
side). These gaps either are all strictly below 1 or all belong to
{0,1}. Indeed closure passes to the limit. A gap above 1 would put
the surviving vectors in an open semicircle, and a gap of 1 in a
closed semicircle forcing all vectors parallel to its boundary by
positive lengths. This includes coincident directions and a singleton
would have gap 2. This is exactly the weak test in item 3, giving
the contradiction.

Consequently there is an integer H≥1 with largest length at most H
times the physical length of w, since each cycle has at most six
departures. H is computable. For trial integers h in increasing order
ask by real quantifier elimination whether genuine indexed polygons
with the label constraints and some passing simple cycle have maximum
length greater than h times that cycle length. Use the actual angles
also as weak angles here. The test only needs sums of one or two
half-turns at the specified stars and joins, hence is semialgebraic
as in [angular signatures](finite-angular-signatures.md). The first
negative answer terminates by the preceding compactness proof.
Take H=6h. This calculation requires no short permutation hypothesis.

## Counting nonpermutation blocks

Let b count complete nonpermutation blocks and p complete permutation
blocks failing ordinariness. Let d be the total signed changes on the
former and on exceptional blocks, x total walk excess. The square
sign count gives

    d + x + 2p ≤ 2b + O(R).

Use only the two banks of the b blocks. Cut at nonfree joins, numbering
at most d+x+O(R) by the half-fan payment. Mark interior free joins
whose transverse ray fails depth four. As in the depth-four proof,
a failure traces back from a nonordinary block end or a bad star
along at most three good predecessor steps after the initial
incidence. With k≤5 times the excess at a bad k-corner star, marks
number at most

    585 (2b+2p+10x) + O(R) ≤ 12870b + O(R).

The factor is 1+8+64+512. This count uses only the ends of failed
blocks, regardless of their size. Missing walks and exceptional
block ends cost O(R) by the boundary collar. Split at marks also.
There are at most 12874b+O(R) paths. Each path loses at most two
end slots before its remaining transitions are all accepted by our
cycle test. Erase simple cycles of the interior state walk, leaving
at most six slots. Thus the total number of residual slots is at
most 102992b+O(R).

For one complete nonpermutation block with m residual slots the bank
difference in label counts is r−r'+jw where r,r' are the residual
lists' counts. The actual equality of totals gives |j|≤mH, and w
has at most six entries counting multiplicity. With no cycles omit
the term. Thus a nonpermutation equality of at most m(1+6H) combined
lengths exists, putting jw on the appropriate bank. Both lists after
cancellation cannot be empty since the difference was nonzero, and
positivity rules out only one empty list. Take

    N = 103000 (1+6H).

The short permutation hypothesis then forces each such block to have
more than 103000 residual slots. Hence b=O(R).

## Transfer and replay

In a doubly periodic source every nonpermutation finite block would
replicate quadratically, so none occurs. Use strip transfer to avoid
any additional line lap equations. For general tilings, at every
fixed depth, nonpermutation blocks of that bounded size spoil O(R)
roots in the rooted graph tests by the [cycle drift argument](bank-cycle-drift.md).
Use the rational kernel generated by label identities. The compatible
rooted graph therefore supplies tileability in every target preserving
the stated angular signature and label equalities. These arguments
start from angularly purified witnesses as in the cited proof. This
proves the two assertions, including the finite reduction by sampling.
No claim of a bounded-block tiling is needed.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-complement-cycle.py

The replay uses exact linear real arithmetic with Booleans. No
seed, timeout or numerical tolerance. The three checks above are the
only solver conclusions used. Numerical evaluation of H is separate
and was not attempted.
