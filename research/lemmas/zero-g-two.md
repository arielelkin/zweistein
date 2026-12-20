# Two positive mixed supplements

19 December 2026. Finite necessary conditions. [Independent review
](../reviews/zero-g-two.md) passed. No priority claim or new metric.

Take the same complementary pentagons and limiting counts as in
[matched triples](zero-g.md), outside the doubly periodic alternative.
By [strictness](zero-g-equal.md), at least two indexed pairs occur
with positive frequency as L joins, i.e. mixed two-corner T's on
matched spokes. Suppose there are exactly two. Then **one species
has two consecutive positive matched centers**. More precisely,
relabel by an affine transformation modulo five, with possible
species exchange, to take the first join to T47. The only possible
second joins and positive center sets are as follows. The codes P0
and Q1 for example specify the species and side name at a matched
center. A star suffix denotes an additional necessary equality below.

    second    center sets
    T16       P0P4*  P0P4Q1*  P0P4Q1Q3  P0P4Q3*
    T18       P1P2Q0Q3
    T26       P0P4Q1Q3
    T28       P1P2Q0Q3  P1Q0Q3  P2Q0Q3  P4Q0Q3  Q0Q3
    T35       P0P1  P0P1Q2  P0P1Q2Q4  P0P1Q3  P0P1Q4
    T45       P0P1Q3  P1P2Q4

Indeed scaling and translating can bring the unordered outside pair
of the first join to 2,3. Its spoke is then 1 or 4 and negation
interchanges these. Each row assumes no additional positive L joins
but allows any additional angle equations.

## Sides with both ends on L joins

Let b count native sides with both endpoints used as outside darts
of L joins. For the frequencies per tile,

    b ≤ C−M ≤ Z+L−1.

On a complete nonwhole block, any bank with k changes of label
has k ≥ 1 and at most k−1 sides of the indicated kind. Each
counted side lies between successive changes. Summing both banks
gives the first inequality on that block. On a bank of a cut or
unbounded block charge the first change of each such side alone,
choosing either direction. A fixed-width collar and the O(R) ends
on cut blocks suffice to pass to limits. The second inequality
follows from C ≤ L+U+J and M = 1+K+J−Z+W+U+R₀ in the earlier
notation. The starred entries above require b = Z+L−1. Thus
W=K=R₀=0 and C=L+U+J there. This does not require C=M.

## Verification

The [projection](../searches/zero-g-two.py) uses the 10 matched
triples, the 20 possible L joins and all 20 unordered pairs of darts
comprising mixed matched rays. These are obtained from the star
enumeration in the strictness proof, taking the matched spoke of
each L join for the ray types. Use the same angle constraints for
the polygons, require the angle sums of positive triples and joins
and exclude the same 95 sufficient cells.

Use nonnegative unknown frequencies for those triples, joins and
rays. Impose Z ≥ 1/6 and Z+L > 1, all center incompatibilities from
the upper bound proof and positive species proportions summing to
one. Each indexed corner has capacity its species proportion for
all these triples and joins together. Every mixed matched ray occurs
as often as the opposite ray with both darts flipped, and must cover
its uses at the indicated triples and joins.

For each of the ten indexed sides form a bound f on nonwhole uses
by subtracting from its species proportion the center frequency at
that side and half the sum of mixed matched ray frequencies of
that name. Indeed each centered triple requires two same-species
side incidences and each whole side has two endpoints. Each outside
dart of the indexed side is used at most f times by L joins. Over
the ten sides the sum of f is at least H+M ≥ 2(1−Z), since each
nonwhole side has both ends among the 2H outside and 2M mismatched
darts, and conversely. The cut-block collar suffices for the
converse in limiting counts.

For each indexed side add a nonnegative variable at least its total
L outside dart count minus f. These can be taken to be the individual
contributions to b, so require their sum ≤ Z+L−1. For each of the
19 possible second joins take exactly those two join frequencies
positive. Whenever the real linear solver returns a feasible model,
record the exact support of its ten center frequencies. Check whether
the last inequality can be made strict on this support, recording
a star for UNSAT. Exclude exactly that support and repeat through
UNSAT. This gives the table. These are feasible projections only,
with no inference of physical realizability. The test leaves all
listed supports and the case of three or more positive joins open.

Replay in the repository lock, Python 3.12.16 and Z3 4.16.0 with
assertions enabled, no explicit seed or timeout and no independent
UNSAT trace. Preliminary projections and the interrupted searches
over general trivalent stars are discarded reconnaissance.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/zero-g-two.py
