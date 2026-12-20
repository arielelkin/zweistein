# Independent review of the five-piece Hat and the three-hexagon test

20 December 2026. **Verdict — valid** for the three claims below. The
pair fails the unrestricted two-tile objective.

## Claims and assumptions

* [Five-piece Hat](../lemmas/switch-hat.md). Tile(2,√3) admits the indicated
  dissection. Every plane tiling obtained by this dissection is free of
  nonzero translations even after forgetting the parents. Its hexagon alone
  also tiles periodically.
* [Three-hexagon test](../lemmas/switch-fit.md). Congruent genuine convex
  hexagons satisfying the given ordered whole seams, corner sums and length
  groups necessarily admit a periodic monohedral tiling.
* [Drawing](../searches/switch-drawing.md). The window realizes the specified
  three-level H construction, with the given pose convention and disjoint
  piece interiors.

I checked the two JSON certificates, three search scripts and their proofs.
[An independent check](switch-check.py) reads the certificates and uses
the cited source recurrence only for the old Hat coordinates. It imports
none of the three switch scripts.

## Parent and dissection

I checked Smith, Myers, Kaplan and Goodman-Strauss,
[*An aperiodic monotile*, v3](https://arxiv.org/html/2303.10798v3).
Theorem 2.1 gives existence for the original Hat. The end of
[§5](https://arxiv.org/html/2303.10798v3#S5) rules out even a single
translation, and Appendix A, Lemma A.6 addresses unaligned copies.
[§6](https://arxiv.org/html/2303.10798v3#S6) defines the first parameter
using the original unit steps, including the two halves of the straight
side. I compared the marked boundary to the
[reference outline](../certificates/hat-voronoi-primary-geometry.js-2026-10-19.txt).
Halving the steps of squared length four and leaving those of squared
length three unchanged recovers that outline with the extra midpoint.
Thus the ratios in Theorem 6.1 are √3/2 and √3, both positive and unequal
to one.

I tested whether a change of lengths could break a period via sliding
contacts. The proof of Theorem 6.1 ends with homogeneity of step type
along each maximal segment, using alignment at the original ratio.
The marked subdivisions therefore agree across the segment. The changed
displacement along each marked step equals that along its translate. The
connected marked graph gives a common vertex displacement, which cannot
vanish by injectivity. This handles both directions and reflected parents.
I take the published Hat theorem as an external dependency.

In the cut certificate all five orders are strictly convex and positive.
I checked congruence by rotations through multiples of 60° and translations.
The interior seams are 0–14, 14–3, 14–15, 15–12, 9–16, 5–16 and 15–16.
Each cancels once, leaving the marked parent with the given orientation.
The winding-number argument works off the finite edge set and extension
by closure is justified since all polygons are closures of their interiors.

## Attempted loss of parent structure

A translated cut could conceivably have a second grouping, and a
translation could permute the groupings. The proof avoids assuming
uniqueness. In both pentagons 0–14 is intrinsic as the middle of three
consecutive √3 sides. In each hexagon the two units lead to the other two
hexagons about 16. These are whole internal seams whose relative interiors
are already occupied on both sides. No external contact can interfere.
Lengths and side counts distinguish the two group types under translation
even when the original copies include both hands.

I checked whether a matching could be lost in the infinite quotient.
Every group is bounded, so the cyclic action is free. The neighboring groups
meet a bounded region, and a uniform diameter bound plus disjoint interiors
of positive fixed areas gives finite degree and countability. For either
side of any finite subset in the quotient, the finitely many edges at
its representatives give a uniform shift bound. The original matching on
N consecutive lifts then gives both Hall inequalities by division by N
and passage to the limit. Finite degree permits the diagonal argument for
each injection, and the stated Cantor–Bernstein partition retains only
graph edges. Even if several shifts realize a quotient edge, one chosen
orbit covers both endpoint orbits exactly once. Reassembling the matched
groups cannot cause interior overlap, which would contain a point away
from every piece boundary. This produces the forbidden periodic parent.
The argument starts with a dissection tiling and says nothing about
recovering groups from arbitrary tilings by the two shapes.

## Periodic escape and metric test

I tried to find overlaps missed by pairing lattice edge classes. For the
three concrete hexagons the axial coordinates lie in [1,8] × [−3,4].
Any interfering shift (x,y) therefore has both coordinates bounded by 7
in absolute value. Its lattice indices are (4x−y)/21 and (5x+4y)/21.
The independent check tests all ordered hexagon pairs and the full
integer box [−1,1] × [−3,3] except identity comparisons. In each case a
support line separates interiors. The total area 21 equals the lattice
determinant, so the closed locally finite union leaves no open gap.

I attacked the fit computation with reflected and cyclic registrations.
The independent script encodes angles as deviations from 120°, sums by
site, and identifies lengths from unordered pairs of consecutive corner
indices. It checks every vector of exact nullspace bases for each of the
12² registrations. The ordered cases give 128 direct, 11 missing side 2,
4 missing side 3 and 1 mirror case. The latter maps rows two and three
to (0,5,4,3,2,1) and (4,5,0,1,2,3) respectively. The missing-side cases
have four consecutive 60° turns between five equal edges, so vector
closure supplies the regular sixth edge. In the mirror case the bisector
reverses the unit directions in paired order with a minus sign. Adding
the reflected closure cancels the 0/5 and 1/4 pairs, leaving precisely
the claimed 2/3 difference. The 120° corner ensures distinct directions.
For the referenced H(t), the turns at 7 and 11 are 90°−t, those at 5 and
9 are t−90°, and those at 4, 6, 8, 10 are 60°. The length hypotheses
hold independently of the position of 3 on the double step.

For the general repeat I checked the sense of rotation with a
counterclockwise boundary. Rotating successively at F, D and B sends
A to E to C to A, with linear part I. Thus RD+R²F=0 when B=0.
The rotations pair the two edge types at each alternating corner
bijectively over group elements by right multiplication. The outer
triangle determinants sum to −[D,R²D] and the central determinant is
[D,−R²D]. The claimed factor of three between cell and hexagon areas
follows. Reversed occurrences balance every generic crossing, and the
mean multiplicity is one. Neither argument uses a necessity theorem for
hexagon tilers.

## Window and reproducibility

I compared the H, T, P, F initialization, patch rules and child selections
to the [saved viewer source](../certificates/hat-voronoi-primary-hat.js-2026-10-19.txt).
The independent check verifies all 14 old step vectors per pose, accounting
for the half-scale in the source, and the bijection on 7,402 boundary
marks. It tests all 5,780 convex pieces for pairwise interior disjointness
by sweeping axial bounding boxes and checking support lines for every
remaining pair, reversing mirrored cycles first. This independently
confirms the median-triangle test. Each of the 1,156 parents contributes
6 × 68 triangles, totaling 471,648, with 147 mirrored parents. This
finite verification is separate from the imported plane theorem.

Replayed to completion under Python 3.12.16 and SymPy 1.14.0, with
assertions enabled, no solver, seed or search limit.

    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/switch-hat.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/switch-fit.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/switch-drawing.py
    mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/switch-check.py

## Defects, repairs and limits

No mathematical defect found. No repairs made to the reviewed artifacts.
The published Hat results remain the external trust boundary. This review
does not establish priority, classify tilings of the cut shapes or exclude
alternate incidences. The explicit hexagon repeat falsifies aperiodicity of
this pair as defined in the [problem](../../research-problem.md).
