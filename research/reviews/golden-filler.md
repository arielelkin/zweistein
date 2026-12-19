# Hostile review of the golden filler arguments

18 December 2026. Independent review of the two named drafts, including
reflections, omitted species, arbitrarily short contacts and boundary effects.

## Boundary parity

**Verdict valid** for both exclusions and the clean-disk necessity in
[the parity lemma](../lemmas/golden-filler-parity.md).

I recomputed the stars by subtracting 0 or 5 for a flat sector from 10,
then enumerating the number of 4's (0 through 2), the number of 3's
(0 through the remaining quotient by 3), and filling the residue with
tips. Two flats leave no vertex. The tables include all resulting stars.
The only way a host can charge a switch is for the end sectors of the
other half to differ in species. In particular with 1-tips F311 can
cost twice, while with 2-tips F23 costs once for either host when 3
is P. In 2233 the maximum two is attained only for opposite P's, and
in 334 each Q of size 3 can cover at most one cost. These checks yield
the stated inequalities. For the 1-tip, p ≥ 2q up to boundary error
contradicts p ≤ q and positive total area density. For the octagon
the second bound on absolute D is needed and holds. No positive
density of either individual species was assumed.

In the last heptagon case, summing 4k−D−5(C−h) gives
5(p−sum C) up to O(R), so both nonnegative integer slacks have
O(R) total. Uniform bounds on tiles in a fixed ball follow by placing
their disjoint interiors in a larger ball. Hence even collapsing
intervals do not spoil the error bound or the exclusion of fixed-radius
neighborhoods of defects. In the clean list a P host always switches,
so same-label subdivisions cannot inflate the PP count. No defect or
repair. Nothing here guarantees that a general limit preserves partial
contacts.

## Whole-edge chains

**Verdict valid** for the implication in
[the chain lemma](../lemmas/golden-filler-chains.md).
The diagonal construction has finitely many relative poses per edge,
even with both hands, and side-adjacency distance to every tile meeting
a fixed disk is uniformly bounded by the larger-disk tile count. Hence
the limit covers and has whole edges. Counts restart in each new tiling.
The Q change at 3 and the one counted at the other Q's 4 really are
different corners. Every 2233 puts the tip strictly inside the P arc.
The two distinct endpoint costs forbid a one-side arc, including on
either side of that tip.

I checked the omitted-power convention at both extremes j=1,6. The
nearest powers to the argument of S are 3 and 4, with squared distance
1. The open argument wedge excludes the antipodes even of directions
0 and 7. A nonunit first side forces a nonunit last side via the actual
shared edge, fixing the arc length regardless of reflection. When both
at 3 are unit the first and last cannot coincide since two distinct
nonunit QQ sides are required. The counts then force the claimed
clean limit.

I tested closed chains, a bank with indefinitely many singles, and
misalignment at a translated seam. Traversing the three sides from
a double forces a single and then another double on that bank.
Applying this forward and backward on the lifted walk forces alternating
turns, excluding closure by positive axial progress. Nonparallel
bi-infinite graphs cross because their signed separation relative to
the first graph tends to opposite infinities along the second. Parallel
graphs have the same step lengths and two-step period. At a matched
center the translated directed step fixes the outgoing side, and the
turn sign fixes the incoming one. Reflection gives no extra regular
pentagon with this center and side. Cuts meet only PP midpoints and
tile interiors, and the positive periodic graph gap guarantees coverage
by all translated strips. No defect or repair. The implication gives no
particular realizable heptagon metric.
