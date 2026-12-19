# Final independent review of the two-angle pentagon theorem

18 December 2026. **Verdict VALID** for the [synthesis](../lemmas/two-angle-pentagon-pairs.md).
If two distinct convex pentagons with five genuine corners each and at most
two interior angle values in union tile the Euclidean plane, they admit
a doubly periodic tiling. This includes arbitrary real lengths, partial
contacts, both hands and omission of a type. The conclusion concerns
existence of a periodic alternative. No uniqueness, novelty or solution
of the general two-polygon problem follows.

## Attempted exceptions to the angle argument

I checked the stronger rank-two conclusion in the proofs themselves.
Merely negating aperiodicity of a tileable pair would only give one period.

Write the two angles as x<y in units of 180°. Equating angle sums forces
the same multiplicity k of x on both shapes, even if only one occurs.
With only one value, 3/5 cannot fill a turn or half-turn. At a genuine
corner all incident genuine sectors sum to 1 or 2, by local finiteness
and convexity. A second flat sector would already consume the entire
turn. Counting genuine sectors in growing squares incurs linear boundary
error by the positive minimum tile area and bounded diameter. Thus sparse
occurrence of one type cannot affect a contradiction of quadratic order.

* For k=1, unless x=1/3, a star cannot contain three y sectors.
  Two y sectors need at least two x and a single y needs at least one x.
  This contradicts the supplied ratio 1 to 4.
* For k=2, substituting y=1−2x/3 shows that two y would require 4/3
  small sectors, and a half-star with y would require 2/3. Three y
  force x=1/2. Otherwise every y needs at least three small sectors,
  impossible at ratio 2 to 3.
* For k=3, 1/3<x<3/5. With p small sectors, full stars with one, two
  or three y require x equal to 1/(2p−3), 1/(3−p) or 5/(9−2p).
  Half-stars with y give 1/(3−2p). Only 1/2 and 5/9 survive. At 5/9
  no star can contain a small corner, even a pure star.
* For k=4 every sector exceeds 1/2, so every genuine star has exactly
  three genuine corners and no flat. Summed angles would then be
  2(5/3) per tile up to boundary error, contradicting 3.

The k=1 escape, the k=3 right-angle case, and k=2 with adjacent right
corners each give consecutive supplementary angles on a member.
A half-turn across the shared side midpoint produces a centrally symmetric
convex hexagon with lattice translates. The two constituent pentagons
repeat on that lattice. This leaves precisely the Cairo word in the
[angle reduction](../lemmas/two-angle-pentagon-pair-cairo-reduction.md).

## Cairo dependencies and boundaries

The unique 120°–120° side fixes the base. Reversing the four arms while
preserving the base corresponds to changing hand. The two real closure
equations in the synthesis follow by summing the five edge vectors.
I checked the following potential gaps.

1. The [singleton theorem](../lemmas/partial-contact-cairo-monohedral-classification.md)
   gives rank-two witnesses for all its escapes. Outside them, both types
   must occur, so testing every native corner is necessary without assuming
   a lower density. Closure makes a=d equivalent to b=c. Simultaneous
   a=b and c=d force all equal. Removing a=c and b=d leaves precisely
   D, R01, R23 and S. The [generic inventory](../reviews/partial-contact-cairo-generic-repeated-patterns-review.md)
   matches classes by partial bijections but retains each geometric slot.
   The Y criterion for given shapes uses the shifted words (b,c,d,e,a),
   hence Qd=Pb and Qa=Pc. It requires no freedom to choose a new Q.
   Both sufficient partner cones hold with added metric equalities.
2. Within D/D, the arm intersection has size zero through four.
   [Zero and one](partial-contact-cairo-one-shared-classification-synthesis-review.md)
   use unrestricted obstructions. For two, the [native reduction](../lemmas/partial-contact-cairo-two-cross-native-reduction.md)
   partitions 72 matchings into 13 orbits. Its exclusions use exact
   necessary conditions and its escapes use explicit lattice constructions.
   The surviving six targets have [reviewed ring witnesses](cairo-rings.md).
   Three and four are the full [dense domain](cairo-dense.md).
   In particular no generic residual-length refinement is required.
3. I tested the handoff of the same sufficient carriers to repeated
   metrics. With Pa=1 and w=√3, flat 239 needs b>w/4 by positivity.
   The ring covers b<w/3 in that range and the high carrier includes
   b=w/3. At equality Q itself is (w/3,1,1,w/3,2w/3), a periodic S
   singleton. For 46, positivity gives w/3<b<3w/2. Its swapped 49
   parameter u=3w−2b is positive and u<w whenever b>w. At b=w
   both words are (1,w,w,1,2), also a periodic singleton. These seams
   leave no missing point. The other imported cones work on the entire
   positive domain or are fixed positive rays.
4. An accidental arm/base equality cannot create a whole contact because
   one endpoint would identify 90° and 120°. A T has two right corners
   and their perpendicular arms end together at 120°. From a 120° star,
   a base hosting a T meets two whole arms. Unequal opposing arms m<M
   create a second T before the opposite 120° end, with m+n=M+q.
   Thus the residual identity M−m=n−q always comes from a recorded event.
   Repeated lengths leave this proof unchanged. Splitting at actual
   vertices creates no artificial pair of straight sectors. Both hands
   of every subdivision are retained. The actual neighbors around any
   occurrence give a supported cycle at every deletion pass by induction.
   Empty inventories therefore rule out plane tilings of any size.
5. The [repeated map review](cairo-repeated.md) verifies all 125 positive
   chambers and the eight final rejections after splitting the deferred
   domains. The positive atomic lengths solve all original side equations
   throughout each chamber. Heading lifts separate self-mates by half
   a turn. A vertex walk cannot return prematurely because the accumulated
   turn would change its heading. Complete flat development gives the
   plane and compactness forces a rank-two translation lattice preserving
   the faces. Neither solver completeness nor extension of a patch enters.

## Additional independent first-pass audit

I ran [this checker](two-angle-pentagons-final.py) in the locked environment.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/two-angle-pentagons-final.py

It uses the reviewed registry and the independent [dense checker](cairo-dense.py)
for corner tests, interval signs, carrier annihilators and cyclic fan
enumeration. It imports no discovery code. The exact field has the
positive embedding of √3. There is no randomness or timeout.

The audit constructs all initial event differences once per repeated
representative, including both bases. It traverses intersections by rank,
adding independent equations in increasing order and keeping the earliest
index tuple yielding each subspace. To see completeness, for a target
intersection scan its vanishing equations in order and greedily retain
independent rows. Every prefix is the lexicographically earliest basis
for its span, since all equations in that span vanish on the target.
Thus neither duplicate suppression nor proportional restricted rows can
remove the greedy path. Its prefixes contain the target metric and pass
positivity and arm-partition tests. A missing corner suppresses only the
current open stratum. Exact field inequalities test nonempty real cones
by homogeneity. At dimension two every sign interval at Pa=1 is sampled.
Skipped boundaries violate positivity or have another exact arm pattern.

The run completed on 61 representatives. It identified 176 singleton
and 71 carrier strata, independently exhausted 557 empty chambers, and
matched all 130 deferred records by pattern, actual ten-side column
space and arm-order signs where split. The latter consist of 127 chambers
and three unsplit domains, giving 133 after the final split. The two
carrier sources both list 46 and 49, so the checker counts distinct
carrier names. No mathematical defect or repair was required.

The finite obstruction transfers to other families only if they have
a justified exhaustive subdivision list and a proof that actual matches
survive all sign and identity tests. A third angle can permit new flat
stars or longer seams. The two-T argument and this finite domain do not
establish such coverage there.
