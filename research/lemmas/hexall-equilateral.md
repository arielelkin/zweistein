# A periodic alternative for any two equilateral convex hexagons

20 December 2026. [Independently reviewed](../reviews/hexall-equilateral.md).
No realization or priority claim.

**Theorem.** If two genuine convex equilateral hexagons admit a
plane tiling, there is a doubly periodic tiling by the same pair.
The two side lengths can differ, the interior angles can be arbitrary
real numbers and all isometries, partial contacts and omission of a
species are allowed.

The first step is the following analytic order lemma. The applications
use the [honeycomb reduction, frequencies and flat gluings](hexall.md).
The final section assembles the cases and gives all verification commands.

## Order lemma

Let a genuine convex equilateral hexagon have exterior turns βᵢ in
cyclic counterclockwise order, with βᵢ at the start of side i. A
centrally symmetric example has equal opposite angles and tiles
periodically. In every other case, after a cyclic change of indexing,
write eᵢ and oᵢ for the turns at the even and odd members of opposite
pair i, respectively. Then

1. eᵢ > oᵢ for all three pairs.
2. The two triples have exactly the same weak order. Whenever
   eᵢ > eⱼ one has 0 < eᵢ − eⱼ < oᵢ − oⱼ.

There is an exact parametrization. The pair means Aᵢ = (eᵢ+oᵢ)/2
are positive and sum to π. There exists 0 < ρ < 1 such that, setting

    f(x) = arcsin(ρ sin x),   T = Σ f(Aᵢ),

one has

    eᵢ = Aᵢ + T − f(Aᵢ),    oᵢ = Aᵢ − T + f(Aᵢ).

Conversely any such data giving turns strictly between 0 and π,
in the indicated cyclic arrangement, give a closed equilateral
convex hexagon. The parametrization specifies the shape up to scale
and isometry.

## Opposite side sums

Use unit side lengths. Lift the side directions θᵢ to increasing real
arguments with θᵢ₊₆ = θᵢ + 2π. Put

    μᵢ = (θᵢ + θᵢ₊₃)/2,
    δᵢ = (θᵢ₊₃ − θᵢ − π)/2,   dᵢ = |δᵢ|.

Then μᵢ₊₃ = μᵢ + π and δᵢ₊₃ = −δᵢ. Use pair index i modulo
three for corners i and i+3. Then

    μᵢ − μᵢ₋₁ = Aᵢ,   δᵢ − δᵢ₋₁ = (βᵢ₊₃ − βᵢ)/2.

Each pair of opposite side vectors sums to −2 sin(δᵢ) exp(iμᵢ),
using the complex exponential. Closure thus gives a dependence of the
three vectors in directions μ₀,μ₁,μ₂. Taking determinants against
each direction shows its coefficients are proportional to

    (sin A₂, −sin A₀, sin A₁).

If all vanish, opposite sides are negatives and the hexagon is
central. Otherwise they alternate in sign, also across the wrap
since δᵢ₊₃ = −δᵢ. In particular every dᵢ lies in (0,π/2) and

    sin dᵢ = ρ sin Aᵢ₊₂

for a common positive ρ. The turn differences alternate, and a
shift makes the even member of every opposite pair the larger.
Consequently

    eᵢ = Aᵢ + dᵢ + dᵢ₋₁,     oᵢ = Aᵢ − dᵢ − dᵢ₋₁.

## The strict bound

The three d values satisfy strict triangle inequalities. To check
d₀ < d₁+d₂, note first that A₂ > d₁+d₂ by positivity of o₂.
Also π−A₂ = A₀+A₁ > d₁+d₂+2d₀. If d₀ ≥ d₁+d₂, then
sin² d₀ ≥ sin²(d₁+d₂). In the triangle with angles A₂,A₀,A₁ the
opposite sides may be taken to be sin d₀,sin d₁,sin d₂. Hence

    cos A₂ = (sin² d₁ + sin² d₂ − sin² d₀)/(2 sin d₁ sin d₂)
           ≤ −cos(d₁+d₂).

This contradicts A₂ < π−(d₁+d₂). Cyclic shifts give the other
inequalities. Thus d₀ < A₂ < π−d₀ and ρ < 1. Substitution gives
the stated parametrization.

For the converse reconstruct the directions by successive turns.
Their actual δ values obey the displayed difference formula and
are antiperiodic after three steps. These conditions uniquely fix
them. The alternating values with magnitudes f(Aᵢ₊₂) and with
δ₀ negative obey both conditions, so the opposite side sums cancel
by the same determinant identity. Unit vectors in strictly increasing
cyclic order with turns in (0,π) and zero sum bound a convex polygon.
Indeed, projected on the inward normal to any one edge, the subsequent
steps are first positive and then negative, allowing one intervening
zero, and return to the starting level. All other vertices are
strictly on its interior side.

Finally, if Aᵢ > Aⱼ then Aᵢ+Aⱼ < π implies sin Aᵢ > sin Aⱼ.
Moreover |f′(x)| < 1 because ρ² cos² x < 1−ρ² sin² x. Thus
0 < f(Aᵢ)−f(Aⱼ) < Aᵢ−Aⱼ. The order and difference bounds follow
from the formulas, including the tie case.

## Consequences for two equilateral species

Each cyclic word may be normalized so that β₀ ≥ β₂ ≥ β₄,
β₃ ≥ β₅ ≥ β₁, with simultaneous ties and strict superiority of the
even member of each opposite pair. Indeed parity-preserving rotations
and reversal generate all permutations of the three even indices.
This accounts for arbitrary reflected copies.

In the absence of a periodic alternative, a trivalent vertex using
only one species must repeat a native corner index. Here is a direct
check. Three distinct indices which are consecutive and sum to π in
turns force opposite sides parallel and thus centrality by the
opposite side calculation. Three alternating indices cannot sum to
π by strict superiority. The other three-element subsets are
dihedrally equivalent to 0,1,3. If β₀+β₁+β₃ = π, take four copies
with signs +,+,−,−, starting at native 0 and numbered as in the
[gluing convention](hexall.md). Pair outgoing edges by the following
involution, indexed from zero.

    6 14 18 16 10 21   0 20 12 22 4 15   8 19 1 11 3 23   2 13 7 5 9 17

The successor-of-mate cycles have native triples 0,1,3 and 2,4,5,
four of each. The sums of interior angles are 2π for both, and all
sides match. This gives a periodic tiling. This last construction
is a direct check of a monohedral escape, with no novelty asserted.

The order test and the monochromatic restriction do not classify
mixed vertices and give no periodicity theorem for an arbitrary
pair of equilateral hexagons.

## Application when one hexagon has alternating angles

**Theorem.** If two equilateral convex hexagons admit a plane tiling
and the angles of one alternate between two values, the pair admits a
doubly periodic tiling. The angles can be arbitrary real numbers.
Reflections, original partial contacts and species omission are
allowed.

Use the [honeycomb reduction, frequencies and flat gluings](hexall.md).
Omission of a species or a centrally symmetric member already gives
the conclusion. In a mixed trivalent whole-edge witness both side
lengths agree. Take exterior turns minus π/3 as the deviations,
so each legal triple has sum zero. If both species alternate, a
triple forces one deviation magnitude to be twice the other. The
[three-face construction](new-angle-two-equilateral-hexagons.md#explicit-three-face-flat-torus)
there applies to arbitrary real magnitudes.

Otherwise give the alternating A deviations p,−p,p,−p,p,−p with
p > 0. Put the B deviations in the order above, with even entries
E and odd entries O in opposite pairs. Put T = Σ Eᵢ / 2, which
equals the earlier T by the turn formulas. In addition to the order
and strict spread inequalities require

    T < Eᵢ − Oᵢ < 2T.

Indeed the difference is 2(T−f(Aᵢ)), and the d values are positive
and satisfy strict triangle inequalities. Require every three
distinct B entries (distinct positions) to have nonzero sum by the
monohedral escape above. Mode zero has all three pairs strictly
ordered. In modes one and two the first two or last two pairs
respectively are tied. Tying all three gives the alternating case.

Use the same link-frequency equations as for the four-length
theorem, with one simplification. Collapse A letters to parity,
keeping no sign. Each parity then has total incidence 3 when A
population is normalized to 1. Its far endpoint has the other
parity, independent of side choice. Keep all signed B letters and
the usual reversal rule on them. Counting projected links in a
witness proves every balance and angle implication exactly as before,
regardless of how much placement information was discarded.

The [certificate](../certificates/hexall-alternating.json) has one
row per mode. The [verifier](../searches/hexall_alternating.py)
uses Z3 4.16.0 on exact linear real arithmetic. It first removes
individually impossible links by the angle conditions, leaving
216, 156, 156 links. Mode zero has six conditional gluings, read in
the [same convention](hexall.md), of sizes 6, 9, 4, 4, 8, 8.

Each tied mode uses a single failed disk specified by a root,
radius and a rational vector x. The test allows **every** triple
having sum zero in x. It checks the disk has no such labeling
centered at a positive A at slot zero. Thus some triple not
summing to zero in x must sum to zero in the actual deviations.
The vector x need not be geometrically realizable. The test
enumerates all cyclic shifts and both hands of both six-tuples
of x. Equal six-tuples are interchangeable because all side
lengths agree. The two radii are 2 and 1. The computation checks
all three resulting systems are infeasible.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_alternating.py

This verifier finished without timeouts in the pinned environment
(Python 3.12.16). To find conditional cells the exploratory producer
used the same honeycomb quotient search as the four-length case up
to index 18, then looked for failed disks of radii one through three.
Positive gluings and explicit failed disks are rechecked directly.
No negative torus search enters the proof. This application does not
settle the case where neither equilateral hexagon alternates.

## Application when both hexagons have a reflection axis

**Theorem.** Two equilateral convex hexagons, each symmetric under
a reflection, admit a doubly periodic tiling if they admit any tiling.

Use the same reduction, notation and linear angle conditions as above.
The central and alternating cases are settled. On a noncentral member
any reflecting symmetry preserves parity because the two parity sums
differ. The reflection acts on indices by i ↦ c−i with c even, so
on the three even corners it swaps two entries. There is thus at
least one tie. Conversely a tie on the even corners also ties their
opposites and gives the corresponding reflection, since equal turns
in that reversed order and equal side lengths determine the polygon.
The two remaining nonalternating modes 1 and 2 have exactly one tie.
Take the mode pairs 11, 12 and 22 up to exchange. For two equal
modes put the species with larger or equal T first.

Because reflection of a prototype is congruent to it by an
orientation-preserving isometry, all placements can be indexed
positively. Record only positive letters at vertices and quotient
by rotation alone. The ray from i to j is paired with the ray from
j−1 to i+1, in their own blocks modulo six. This follows by going
from the start of side i to its end, and from the end of side j−1
to its start. The order reverses at the far endpoint. Thus the
corner and ray balance proof above applies with ordered rays.

The [verification](../searches/hexall_mirror.py) checks 8, 11 and 4
[conditional cells](../certificates/hexall-mirror.json) for the
three mode pairs, disallowing each one's simultaneous triple
equalities. There remain 365, 384 and 365 individually possible
oriented links. The corresponding frequency systems are all
infeasible. This completed with the same exact arithmetic engine
as above, using no timeout.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_mirror.py

The exploratory producer used a further quotient by reflection,
combining counts of mirror-related native corners. A first
reconnaissance test erroneously imposed individual native counts
after this quotient and is discarded. The final verifier uses no
such quotient, counts each positive native index and checks every
gluing directly. No claim follows for one reflection axis on just
one member unless it also satisfies the alternating theorem.

## Extension to only one reflection axis

**Theorem.** Two equilateral convex hexagons admit a doubly periodic
tiling whenever they admit any tiling and at least one of the
hexagons has a reflection axis.

The remaining cases have one mode 1 or 2 member and a mode 0
partner. Both angle orderings use the same normalization as before.
Give each hexagon its own T and normalize their sum to 1 by scaling
all twelve deviations by a common positive number. All constraints
below are homogeneous in these deviations. This test assumes only the
necessary order conditions and does not require the rescaled vector
to be the angles of actual polygons.

Use **unsigned** native triple frequencies, retaining multiplicities,
together with Boolean variables for supported whole-side matches.
Each match is an unordered pair of incident native side ends identified
with the pair of far ends. It is supported if it occurs with positive
frequency, which is the same at either end. Every actual tiling with
the bounded-distance condition supplies this Boolean assignment by
taking simultaneous subsequential limits of all signed link counts.

1. Require the unsigned corner totals 1 and m as before, and positive
   total mixed frequency. A positive triple needs angle sum zero in
   deviations. It must also have some signing whose three matches
   are supported, since at least one of the finitely many signed
   links projecting to it occurs with positive frequency.
2. At **each** end of every supported match there must be a signed
   link with sum zero whose other two matches are supported. This
   follows by the same finite sum argument. The verifier need not
   require the resulting link itself to have positive frequency.

The [verifier](../searches/hexall_joint.py) checks this relaxation,
removing individually impossible unsigned triples by the angle
conditions alone. Each mode pair leaves 257 triples and 156 possible
matches. The [certificate](../certificates/hexall-joint.json)
adds 51 and 38 conditional gluings respectively and three failed
radius-one disks in the first case. As in the alternating proof, the
rational vectors for those disks specify only triple sums. If no new
sum vanishes beyond those in the test vector, every putative field
would use only the permitted triples and fail that disk test.
The two final linear systems with Boolean variables are infeasible.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_joint.py

The initial producer used conditional quotient searches through
lattice index 16, failed disks through radius three and a second
quotient search through index 36, checking a linear model between
refinements. No failed quotient search was used as a proof. All
checks succeeded in the same pinned environment. The verifier has
no timeout. The remaining no-axis case uses the same method.

## The no-axis case and the full result

If neither noncentral equilateral hexagon has a reflection axis,
the order is strict for both, since a tie gives a reflection. This
is the mode pair 00. Sort each hexagon as above, and exchange the
species so that the first T is at least the second T. Scale both
deviation lists together to make the two T values sum to 1.
The preceding Boolean match proof applies unchanged. The individual
linear angle check leaves 270 unsigned triples. There are again
156 possible supported matches. The [same verifier](../searches/hexall_joint.py)
checks the final 00 system with the following additional conditions
from the [joint certificate](../certificates/hexall-joint.json).

* There are 162 conditional gluings. Their sizes 4, 6, 8, 12, 16
  have multiplicities 43, 5, 55, 57, 2.
* The 344 forbidden disks consist of 127 disks of radius one and
  217 of radius two. Each disk is checked by directly enumerating
  labels. A placement whose label gives a six-tuple of test values
  identical to another label's can be replaced by that other label
  everywhere in this test, since its triangle sums are unchanged.
  One may scale each test vector separately by a nonzero constant.
  The original 700 disk tests were pruned by keeping inclusion-maximal
  sets of allowed unsigned triples. Only the retained disks need to
  be checked.

The final system is infeasible. This covers the remaining case.
More explicitly, a tiling supplies a trivalent whole-edge witness.
Omission or a central member gives a singleton escape, so one may
assume a common side length and both species present with positive
lower density. After choosing the normalizations independently on
the two polygons, the number of parity ties gives the following
exhaustive division.

| Native order | Argument | Computed modes |
|---|---|---|
| Both alternating | Three-face construction | None |
| Exactly one alternating | Parity reduction | 0, 1, 2 |
| Neither alternating, both with an axis | Positive oriented links | 11, 12, 22 |
| Neither alternating, exactly one with an axis | Boolean matches | 10, 20 |
| Neither has an axis | Boolean matches | 00 |

The three replay commands, with assertions enabled, are

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_alternating.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_mirror.py
    mise exec -- conda run --no-capture-output -n arisearch python research/searches/hexall_joint.py

All disks, edge pairings and link cycles are checked by finite
enumeration. The remaining trust boundary is the indicated Z3
infeasibility checks in linear real arithmetic with Boolean connectives.
The programs do not use a solver proof log. The independently written
joint verifier uses side-end flags and the [shared gluing checker](../searches/hexall.py).
The producer used signed corners and searched abstract quotient
lattices. A preliminary check on 00 with separate real weights on
all signed links timed out at 90 seconds. No conclusion was drawn
from that query. The change to Boolean supported matches removed
the need to track a separate real weight for each signing.

This settles one pooled length for two hexagons. No inference to
pairs of arbitrary hexagons or pentagon-containing pairs follows.
