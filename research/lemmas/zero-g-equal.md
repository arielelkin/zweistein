# Strictness of the mixed spoke bound

19 December 2026. [Independent reviews](../reviews/zero-g.md) [passed](../reviews/zero-g-two.md).
No new metric or priority claim. Under the assumptions and with
the notation of [matched triples and spokes](zero-g.md), every
witness outside the doubly periodic alternative satisfies

    Z + L > 1.

In particular the unmarked pair admits a doubly periodic tiling
whenever it tiles and at most one pair of indexed angles, one from
each species and sharing an incident side label, sums to π.
The hypothesis counts pairs of indices even for equal angles.

## Consequences of equality

Suppose Z+L=1. In the cited accounting the inequalities

    1−Z ≤ M ≤ C ≤ L+U+J

can be sharpened using M = 1+K+J−Z+W+U+R₀. Hence K=W=R₀=0,
M=C=L+U+J. This **alone** does not imply absence of quadruples
or of three-sector T's.

More precisely, W=0 removes every full triple with two or more
mismatches. K=0 allows no full vertices of degree above four.
R₀=0 forces every ray matched in full quadruples and between native
sectors on all T's with at least three sectors. Equality C=L+U+J
forces distinct outside labels at every U vertex and every T with
at least three sectors, and excludes T's with more than three
sectors. All assertions concern positive limiting frequencies.

On a complete nonwhole block, the two end mismatches are paid for
by at least one internal change of label on each bank. Equality
C=M implies that the complete blocks with more changes have
o(area) ends, taking growing squares on the chosen subsequence.
The same is true of ends of cut or unbounded blocks by the collar
estimate in the cited proof. Thus for almost every mismatch in
this limiting sense each bank changes label just once. The two
labels are the ones at the mismatch, by the permutation hypothesis.
In particular at the far end of each starting side the outside
labels on the T are equal or are the same unordered pair as at
the mismatch.

## Exact support test

Use the [mixed parity conventions](bank-parities.md) for darts,
flips, canonical stars and endpoint pruning, without any restriction
from signs. Enumerate sequences on 20 darts with exactly the sizes
and mismatch bounds above. Exclude consecutive supplementary angles
and full triples on three consecutive angles. The endpoint pruning
leaves 465 stars.

Use a Boolean per star for positive limiting frequency. Impose
all of the following necessary conditions.

* The angles are real in (0,1) in units of π, each species sum
  is 3 and consecutive angles never sum to 1. Active stars have
  their required angle sum. Every indexed corner occurs, by
  [uniform density](two-type-uniform-density.md) after the
  [periodic singleton escape](pentagrid-pentagon-monohedral-filter.md).
* Some mismatch occurs by M ≥ 1−Z ≥ 1/3 and there is a fully
  matched triple by Z ≥ 1/6. By affine relabeling modulo five
  with possible species exchange, require a fully matched F018.
* Every whole ray has its flipped pair in an active star. At any
  mismatched ray the flip of either starting dart is an outside
  dart of an active T satisfying the label condition just proved.
  Conversely at an outside dart the flip has to occur outside
  another T or at a mismatch with that same condition. The
  implementation stores for labels i,j the symmetric difference
  of their singleton sets. The outside set must be contained in
  the mismatch set. This works since every nonempty set here has
  size two.
* For every active sector its tile can be completed using active
  sectors around its five corners. Use the
  [single discrepancy test](parity-five-one.md) for tile cycles,
  keeping the opposite dart at a whole match and just M or T
  for a mismatch or an outside dart. The permitted transitions
  across one side are flipped whole mates, M to T, T to M and
  T to T. All involved endpoints are at bounded distance and
  have bounded multiplicity, so exceptional incidences of zero
  limiting frequency cannot obstruct this necessity.

Finally impose the failure of every one of the 95 sufficient angle
systems of the single discrepancy proof. Their checked flat gluings
apply independently of any sign assumptions, since all finite
length equalities here are permutations. The resulting formula
is UNSAT. This excludes equality Z+L=1.

[Replay](../searches/zero-g-equal.py) in the repository lock with
assertions enabled, Python 3.12.16 and Z3 4.16.0, exact linear real
arithmetic and Booleans with defaults. No timeout, explicit seed
or independent UNSAT proof trace. Earlier trivalent-only tests,
interrupted count searches and population projections are discarded
reconnaissance.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/zero-g-equal.py

## A single supplementary pair

Suppose just one indexed pair occurs among the L joins. Its
angles specify the spoke uniquely since the two corners have
only one incident label in common. Its frequency is at most
min(r,s). In every center case except two centers of each species
the upper bound argument in [matched triples](zero-g.md) gives
Z ≤ max(r,s). This contradicts strictness.

In the last case use the normalization x₀,x₁,y₂,y₄ > 0. For every
name i among 0,1,2,4 the frequencies of nonwhole P and Q sides of
that name are each at most 1−Z. Indeed a P side has upper bound
r−xᵢ−fᵢ and a Q side has upper bound s−yᵢ−fᵢ. To verify the first
bound is at most 1−Z, at i=0,1 the terms of Z omitted by xᵢ+fᵢ
are respectively y₄,y₂, each ≤ s. At i=2,4 the omitted terms
are respectively x₀+y₂ and x₁+y₄, each ≤ s by the common flank
at 4 or 2. For Q, at i=2,4 the missing terms are x₀,x₁, each
≤ r. At i=0,1 they are x₀+y₄ and x₁+y₂, each ≤ r by the common
flank at 1 or 0.

The L joins have distinct outside labels so at least one of the
two is among those four names. The prescribed outside dart is a
specified endpoint of a nonwhole side in one species, hence
L ≤ 1−Z, again impossible. Thus at least two indexed pairs occur.

This leaves open the case of multiple mixed supplements with
Z+L > 1, including positive-frequency stars of higher valence.

## If all L joins exchange the same pair of labels

In fact at least two **different unordered pairs of outside labels**
must occur among L joins with positive frequency. Otherwise normalize
the unique pair to 2,3. We just proved that both T47 and T29 must
occur. By these equations the two full angle equations F018,F356
are equivalent, and together would give a periodic cell. Thus
neither center at name 0 occurs. The P centers 2 and 3 would use
F239 and F347, impossible by T29 and T47 respectively. As the two
P centers 1 and 4 cannot both occur, reverse labels by negating
modulo five if needed to leave only 1 possible.

Every T29 uses one whole P side of name 1. Its other end has
corners 1,8. It cannot also carry a matched triple, since the
only matched triple using that pair at name 1 is F018. A fixed
P side carries at most one T29 since its P corner is specified.
Likewise every T47 uses a whole Q side of name 4, with corners
0,8 at the opposite end, again allowing only F018 among matched
triples. Thus the mixed flank capacity inequalities yield

    freq(T29 among L) ≤ r − x₁ − f₁ ≤ r − x₁ − y₃,
    freq(T47 among L) ≤ s − y₄ − f₄ ≤ s − y₄ − y₁ − y₂.

Adding gives L ≤ 1−Z, a contradiction.
