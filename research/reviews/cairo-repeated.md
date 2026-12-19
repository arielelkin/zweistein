# Independent review of the repeated-arm Cairo classification

**Verdict: VALID** for the [repeated Cairo arm theorem](../lemmas/cairo-repeated.md)
and its consequence for all convex pentagon pairs whose combined angle set
has at most two values. The latter follows because the reviewed
[two-angle necessary reduction](../lemmas/two-angle-pentagon-pair-cairo-reduction.md)
forces both members of any such aperiodic pair into the Cairo angle family.
The [dense review](cairo-dense.md), the [ring review](cairo-rings.md), and the
previous at-most-one theorem supply the internally distinct part of the Cairo
case. The present proof covers the complementary repeated-arm case.

## Checks of the domains and exclusions

The independently reviewed singleton and generic classifications supply
the four internal arm partitions and the complete 738-pattern registry.
Removing D/D in this branch is exhaustive once the distinct-arm result is
imported. Singleton escapes are sufficient under the original convention
that a tiling may omit a type. Otherwise both types must occur, so testing
every native corner is necessary. A canonical repeated-label word encodes
the equality partition of all eight slots. Its symmetry group includes
independent native reflections and species exchange. Identical classes in
corresponding positions of both four-arm words produce equal corresponding
lengths, with the fifth length determined by native closure. Such a case
has only one congruence class. I reproduced 61 representatives and closure
dimension counts 13, 33, 13, 2 in dimensions 2 through 5.

The event equations use all native right-corner slots before identifying
their length values. A repeated length therefore never collapses distinct
geometric slots. Within a fixed exact arm pattern, the list of perpendicular
pairs remains fixed under further restriction. To reach the full intersection
of event hyperplanes through a permitted metric, choose independent
equations in succession. Every proper prefix contains that metric and
therefore survives the strict positivity and exact arm-pattern tests. A
failed 120° star can reject only the open stratum at its own level. The
recursion continues to test its children. Echelon comparison of the ten
native rows identifies the same intrinsic side-length subspace after a
change of kernel coordinates. The positivity test with each side at least
one is equivalent to strict positivity by scaling. Dimension-two chamber
splits and equality boundaries are justified as in the dense review.

The imported periodic carriers have sufficient full positive domains. The
two separated cones omit a seam with b=√3. At this parameter, both
corresponding words have a=d=1 and b=c=√3 with e=2. This is the S singleton
escape, even without the former distinct-arm hypothesis. Hence it remains
safe to use those carriers in the repeated-arm branch.

The three deferred higher-dimensional strata each have exactly one
comparison between distinct arm forms with a common event sum, up to sign.
Both strict sign regimes were explicitly considered. Its zero case is an
extra arm equality, which belongs to a different exact pattern. All
optional subdivisions and native incidence tests are constant on each of
the two open strata in that comparison. Further event equalities inside
one such region have their own arrangement strata. The independent map
test verifies positivity on the entire selected sign cone, including any
points ignored by the open-stratum contact argument.

## Gluings, area and drawing data

The independent checker constructs the atom-incidence matrix from the
involutive dart table and solves a full rank independent set of its
equations. It then verifies the remaining equations against each declared
reordered native metric. It tests strict positivity against the entire
homogeneous chamber. In particular, if positivity does not follow by
literal comparison with one positive chamber row, it tests infeasibility
of that atom being nonpositive with all strict chamber inequalities scaled
to at least one. This uses exact field arithmetic. The construction is
independent of how the quotient solver found the involution. Vertex cycles
are verified through the full turn, and the same heading-lift argument
from the ring review applies on every actual covered metric.

A disposable replay matched all three first-pass inventory files
byte-for-byte, including 557 propagation rejections. The independent
checker covered all 133 retained domains, verified the whole-chamber
periodic maps on 125, and independently confirmed the remaining eight
propagation rejections by its vertex-fan rules. It also checked that the
lattice repeats for all 14 drawing samples have disjoint interiors by
exact separating axes and cover the plane by their exact area identities.

The 14 drawn representatives were screened by normalized cyclic and
reflected sidewords. Minimum discrepancy is about 0.0944 among them,
0.0930 against the six new ring samples, and 0.0385 against earlier atlas
geometry. These are robust duplication checks on serialized drawings and
carry no priority conclusion.

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/cairo-repeated.py

The result excludes the entire two-angle convex pentagon-pair family.
Convex pentagon pairs with more angle values and other side counts remain
outside the theorem.
