# Five lengths suffice for an edge-to-edge pentagon pair

20 December 2026. Computer-assisted argument. [Independent review passed](../reviews/pentagons-five-short.md), relying on Z3 decisions without checked proof traces. No new metric or priority claim.

**Theorem.** Let two genuine convex pentagons admit an
edge-to-edge plane tiling. If there are at least five different
numerical lengths among their ten sides, then the unmarked pair
admits a doubly periodic plane tiling. The two shapes can share
lengths, repeat them in arbitrary positions and be reflected. The
alternative may omit a shape or use partial contacts.

Consequently any aperiodic pair of pentagons has at most four
lengths in total or else partial contacts occur in every tiling.
Only the existence of a single whole-edge witness is assumed here.

## Reductions

Use the [six-length proof](pentagons-six-lengths.md) for all larger
numbers of lengths, and the [five-distinct proof](pentagons-distinct-whole.md)
if both species are internally distinct. For the other five-length
cases take the [canonical census](pentagon-rail-palette.md). Its
reduction uses no geometry of a specific example. As in that proof,
exclude tileable singletons by the [monohedral result](pentagrid-pentagon-monohedral-filter.md).
A putative counterexample has both species at positive lower density.

Of the remaining 313 pairs of cyclic words in side names, 154 have
a [pair of marks](pentagon-marks.md). Of the others, 19 have at least
four different lengths on each pentagon and are [already settled](pentagons-five-more.md).
Of the final 140, twelve have at least three indices on one
pentagon whose lengths each occur just once in all ten positions.
Apply the [three-index theorem](three-selected.md) to these. The
[checker](../searches/pentagon_five_short.py) regenerates the 128
remaining inputs and requires exactly these certificate keys.

## Necessary conditions and conditional witnesses

Use the [six-length argument](pentagons-six-lengths.md) with its
corner numbering, exclusions on angles, link conventions and
limiting count equations. In units of π each polygon has angle sum
three. Valences three and four are called low. A term is either an
entire signed low link or one signed ray at a higher vertex. Links
are read cyclically, with reversal coupled to flipping all signs.
Record every indexed corner even if some have equal angle. Use one
subsequence for the finitely many local counts for this metric,
normalizing by the number of copies of the first pentagon.

Each certificate map is tested by the [closed gluing check](../searches/pentagon_six_lengths.py).
It verifies matching lengths and a fixed-point-free pairing of
oppositely traversed face sides. The cycles of mate followed by
face successor are the vertex links. If every cycle has angle sum
two, a component develops as the plane with a rank-two group of
translations, as proved there. In a counterexample each listed map
must therefore have a cycle with sum different from two. These maps
are conditional tests. They need no prior realization of their
angle data as polygons.

Use the following additional necessary conditions as specified in
the certificate or for the projections below.

* For each triple of side indices on one species, the sum of
  occurrence weights of rays matching one of the three with any
  **different index** must be positive. Otherwise those three
  indices match only themselves at positive density. The limiting
  form of [three selected sides](three-selected.md) supplies a
  periodic alternative. At a ray ((i,d),(j,g)), the two side
  indices are i for positive d and i−1 for negative d, and j−1
  for positive g and j for negative g. Use the actual indexed high
  variables of the base model for this test.
* When the two sides incident to i are equal, at either neighboring
  corner j the angle exceeds the base angle of the isosceles
  triangle, so aᵢ+2aⱼ>1.
* The [anchor equations](pentagons-five-more.md#conditioning-on-a-single-neighbor)
  split local counts by one common choice of neighbor on each tile.
* The [two-endpoint test](sparse-tori.md) is monotone. If, on
  removing some terms, the test deletes t, a positive weight of t
  forces at least one of the removed terms to have positive weight.
  This applies to every actual support inside the starting set.

The triangle test uses the five side lengths per pentagon, shared
by name, and a length for each diagonal. At each vertex i take
the increasing angles from the outgoing ray to the rays toward
i+1 through i+4. They range from zero to aᵢ. In all ten triangles
of each polygon the three differences of these readings sum to one.
The three opposite sides and angles have identical weak orders and
the side lengths obey the strict triangle inequalities. For every
two triangles with two incident side names in common, their included
angles and third lengths have the same weak order by the cosine law.
These necessary tests are linear with Boolean connectives. They do
not assume that unequal diagonal names have different lengths.

## Direct tests

On 96 words use the base system with the maps. On 18 more add the
ray and isosceles constraints, with anchor equations on five.
The direct cases use 25 additional implications in all.

* Four `g` tests exclude simultaneous angular equalities by the
  triangle test.
* Nine `f` tests apply two-endpoint deletion to the high rays
  and low links.
* Twelve `ang` tests use the linear anchored counts after dropping
  angle assertions. If forcing all signed low links with certain
  unsigned multisets to zero is infeasible, at least one of those
  multisets has angle sum two.

## Projecting the remaining fourteen systems

The [projection checker](../searches/pentagon_counts.py) uses a
Boolean for each unsigned low multiset t indicating positive total
weight among its signed links. Positive weight implies the angle
equation. At least one triple has positive weight, since total
vertex weight per tile is 3/2 and the number of native corners is
five. For 00012 and 00034 we can independently reverse each run
of three equal sides, exchanging its two private length names.
Order angles 0≤3 and 5≤8 by these reversals, breaking ties by
1≤2 and 6≤7 respectively. Here comparisons refer to the angles
at those indices. Exchange species to order 4≤9, which preserves
the first two choices. No gluing constraint is imposed until
after these choices of labeling.

Use the angular restrictions and map failures together with the
following certified exclusions.

1. For a count exclusion `cl`, let N be a set of multisets assumed
   absent and P a set of which at least one must occur when P
   is nonempty. Use just the anchored linear count system. Ignore
   implications and write the remaining rows as equalities to zero,
   weak lower bounds zero or strict lower bounds zero. All variables
   are nonnegative as checked from single-variable rows. The
   certificate gives an integer combination with nonnegative
   coefficients for inequality rows. Discard the variables forced
   to zero by N. All remaining coefficients and the constant must
   be nonpositive. Contradiction follows from a strict row used
   positively, a negative constant, or strict negativity of every
   coefficient on every signed variable of P when P is nonempty.
   For entries without a combination the checker instead proves
   the same exclusion by exact linear arithmetic directly.
2. The tests `g` and `gmap` use the triangle test with specified
   angle sums, adding all map failures for the latter.
3. For `sub`, assume all the listed low multisets occur. Allow
   additional low multisets. Impose their necessary angle equations
   when positive. Exclude individual possibilities only after the
   triangle test with the required sums and map failures rules them
   out. Use the extended anchored model. When the high corners are
   confined to a specified subset, apply two-endpoint deletion
   with the full remaining low universe and just the high rays
   on that subset. Each deletion is conditioned on zero high counts
   at all outside corners.

For this last test resolve high valences 5 through K, with K=5 or 6.
Enumerate every cyclic signed link at each of these valences and
group them by unsigned multiset. Give each possible multiset a
nonnegative count, requiring its angle equation when positive.
Subtract the indicated counts and corner incidences from the high
vertex and corner counts. Each remainder is nonnegative. Residual
corners must number at least K+1 per residual vertex in total and
vanish when the residual vertex count vanishes. There is **no**
upper bound imposed on the valence of actual vertices.

If a test model remains, require the checker to fail unless the
residual vertex count is zero. For that model take the positive
signed low links and **all** signed realizations of the positive
higher multisets. Run two-endpoint deletion with these complete
links at every valence. Each deleted low link, or unsigned higher
multiset with no surviving realization, must vanish if there is
still no residual vertex and no expansion of this support. Add
exactly that implication and repeat until infeasible. Monotonicity
justifies the implication for every subset of that support. This
procedure is used only when every indicated test finishes with
a contradiction.

## Certificate and replay

The [gzip JSON certificate](../certificates/pentagon-five-short.json.gz)
contains 218 closed gluings on 4 to 24 faces. Its fourteen projections
use 10,804 count exclusions (10,802 integer combinations and two
direct tests), four geometry tests, seven geometry tests with gluing
constraints, and 27 conditional support tests. The 27 tests resolve
valence five in fourteen cases and five and six in thirteen cases.
All 128 inputs have returned UNSAT in the component checks. The combined
replay passed in five shards with arguments i 5 for i = 0 through 4.
The [audit](../reviews/pentagons-five-short.md) verified the full key set.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon_five_short.py

Use the repository Python 3.12.16 and Z3 4.16.0, assertions enabled,
no seed override or timeout. Optional integer arguments i n check
indices i, i+n, ... in the sorted list, starting with index zero.
The argument depends on Z3's exact Boolean and linear real decisions,
without separate proofs of its UNSAT answers. No floating-point
decision is used in the replay.

For discovery, iteratively take a trial angle and low support model,
try small gluings by pairing equal sides and closing links, then try
to separate the support by the anchored count relaxation, two-endpoint
deletion or the triangle test. OR-Tools linear programming supplied
candidate combinations. Clear rational denominators and check
integers, or solve the exact count implication directly. Removing
unused clauses via solver cores reduces replay size. Earlier pilots
with high-ray indices assigned in a different order from the base
model were discarded. Every ray now comes directly from the
[base constructor](../searches/pentagon_high_stars.py). Each retained
map, deletion, geometric test and count exclusion is rechecked.
No timeout, unsuccessful gluing search, estimate from the pilot
or upper bound on search size supplies a mathematical exclusion.
