# Oblique-grid growth around a joint

18 December 2026. **Exact finite patches and certified periodic escapes.**
[Growth search](oblique-joint-frontier.py), [bound-2 certificate](../certificates/oblique-joint-frontier.json),
[early period search](oblique-frontier-early-period.py), [bound-3 certificate](../certificates/oblique-frontier-early-period.json),
[independent rational geometry check](../reviews/oblique-frontier-verify.py).

## Start from a partial seam and fill the boundary as it changes

The search grows a packing around a common tile endpoint. The active corner
can change type and position as each child covers some current boundary
sectors. There is no prescribed macro-outline, straight exposed parent
side, dilation factor or substitution. The finite prefix sizes are stages
of one growing patch at the scale of the original tiles.

The bound-2 run reached 66 children from one partial A–B side contact.
The two exact prototypes of this pair, labelled `0/44` in that catalogue,
are the pentagon

```
(0,0), (2,0), (4,1), (2,5), (0,1)
```

and the heptagon

```
(0,0), (1,0), (5,2), (6,4), (2,6), (1,6), (-1,2).
```

The packed children include 44 pentagons and 22 heptagons. Rational
clipping measures the largest fully covered integer-radius square
`[-r,r] × [-r,r]` centered at the initial joint. The frontier count splits
edges at every contact endpoint and counts strictly reflex turns at
boundary vertices with one incoming and one outgoing segment.

| Prefix tiles | Covered square radius | Exposed subsegments | Reflex turns |
| ---: | ---: | ---: | ---: |
| 2 | 0 | 11 | 2 |
| 8 | 4 | 20 | 4 |
| 16 | 6 | 30 | 11 |
| 24 | 6 | 38 | 14 |
| 40 | 9 | 48 | 17 |
| 66 | 12 | 63 | 25 |

Repeated oriented shapes reveal a six-tile periodic cell from these
placements. Its lattice generators are `(16,2)` and `(0,6)`. Four
pentagons and two heptagons have total area 96, equal to the lattice
covolume. Independent rational clipping tests all translates that could
intersect. Hence the pair has a periodic tiling and fails the target. A
nonincreasing number of reflex turns, recognizability, or persistence of
local shapes across stages was unnecessary to generate the finite patch.

## Domain and exact placement

The directions in a quarter-turn are `(1,0)`, `(2,1)`, `(1,2)` with
quarter-turns of these giving all twelve headings. Each edge has one to
`b` integer primitive steps. Enumerate sorted heading subsets of size five
or seven, rejecting a gap of at least 180 degrees, and solve the first
two step counts by the integer determinant after choosing the rest. The
positive closed cycles turn strictly once and give convex polygons.
Deduplicate by cyclic squared chord lists up to rotation or reflection,
keeping the first grid representative of each shape. Common metric scales
are retained separately here.

Let `t = arctan(1/2)`. Each angle is stored in integer coefficients of
`π/2` and `t`. These coefficients are unambiguous. If `t/π` were rational,
`exp(2it)=(3+4i)/5` would be a root of unity and its sum with its reciprocal,
`6/5`, would be an algebraic integer. A rational algebraic integer must be
integral. Lengths are integer multiples of `1` or `√5`. The singleton gate
skips pentagon heading words with opposite directions. A convex pentagon
with parallel edges has a path of two successive turns between their
headings, or equivalently two consecutive supplementary angles. The
remaining pentagons are screened against the literal [Rao family routine](convex-substitution-shapes.py)
using both cyclic orders. At bound 2 this removes three additional shapes
in type 2. At bound 3 it removes six. The heptagons exceed the
[six-side bound](../lemmas/side-count-and-monohedral-obstructions.md) for a
convex singleton tiling. The calculations do not use
a converse of any singleton screen.

The pair list allows two pentagons or a pentagon and a heptagon. A relaxed
angular screen requires every corner to participate in a sum of π or 2π,
allowing repetition. A native vertex has either a cyclic star or a star
with one straight sector. There can be at most 13 native angles in a full
star in this catalogue, since the minimum angle is at least `t` and
`14t > 14(1/2−(1/2)^3/3) > 2π`. Repetition and omitting all metric
compatibility in this check keep a superset of possible stars. The search
next enumerates distinct common-endpoint A–B side contacts, including unequal
arms, by quarter-turns and reflections of the retained representatives.
An optional convex centrally symmetric dimer test seeks a one-dimer period
before growth. No selected pair passed that period test in either run.

Each contact starts a depth-first placement search. A gap shorter than
180 degrees at an existing vertex has a corner along its first ray in any
completion. A point on a tile's open side occupies 180 degrees and cannot
be that next sector. Try every allowed oriented native corner along the
first ray of the nearest proper gap, using squared distance from the seed
followed by discrete tie-breaks. Other proper gaps are prechecked for an
optimistic angular sum to discard unable-to-complete branches earlier.
When there is no proper gap, try the first ray of the nearest available
larger sector to open another part of the frontier. This last operation
can miss placements, including a new tile meeting the point on an open
side. Attachment always uses the prescribed orientations. Separating-axis
projection intervals along the six unoriented edge normals reject overlap
exactly. A vertex lying on an existing open side receives the correct
half-plane mask. Thus metric fit and boundary masks are exact, while the
production search remains a bounded construction experiment.

## Early period experiment

At bound 2 there are one retained pentagon and 101 heptagons. The relaxed
angle screen removes 22 pairs. The remaining 79 contribute 3,486 joints
and 45,311 growth nodes at the 150-node per-joint limit. The largest saved
packing has 66 tiles under the 80-tile quota. Period recovery was applied
to that packing after growth.

At bound 3 there are 13 retained pentagons and 947 heptagons. The experiment
uses all 78 unordered pentagon pairs and 16 sampled heptagons per pentagon.
For pentagon index `i`, the heptagon index within its own list is
`(floor(947k/16)+17i) mod 947` for `0≤k<16`. Fourteen of 286 pairs fail
the angular gate. The remaining 272 contribute 10,530 growth calls and
127,756 nodes before period stops. Each call stops at 120 tiles or 240
nodes. Period probes at depths 24, 36, 48 and 64 use the deepest prefix
first reaching that depth on a seed. A positive proof rejects the pair
from further growth. No period is inferred from failing to find a cell.

A probe forms the twelve most supported displacement vectors between
translations of identical oriented tiles in the patch. It tries every
independent pair of those vectors and each integer origin in `[-4,4]^2`.
The proposed cell representatives are the tiles with centroids in the
half-open parallelogram. Their total area must equal the cell area, and
all potentially intersecting translates must have disjoint interiors.
The certified lattice images are locally finite, so an uncovered point
would give a positive-area open hole on the quotient and contradict the
area test. The independent verifier derives a separate finite translation
range from the transformed vertex differences and uses rational clipping
instead of the producer's projection intervals.

There were 28 probe calls in this batch, all at depth 24. Twenty-three
returned periodic cells, including 19 pentagon pairs and four
pentagon–heptagon pairs. All 23 cells pass independent clipping. An
unprobed rerun of each positive seed at the same cap measures a total of
2,139 growth nodes saved, excluding abandoned later seeds in those pairs
and the cost of the probes. The separate bound-2 `0/44` calibration at the
larger cap recovered the area-96 period at 36 tiles and 77 nodes. Its
matched search without period probes reached 104 tiles at 240 nodes.
Among the bound-3 pairs without a period proof from this probe, the
largest saved packing reached 23 tiles for pair `1/7`, covering `[-6,6]²`
with 18 reflex turns on the frontier. Its extension and periodicity remain
open in this experiment.

All 24 cells have distinct palettes under a common-scale screen using
normalized cyclic chord lists. A comparison with 351 earlier atlas rows
with both species found no matching palette, at seven decimal places to
permit the earlier drawing coordinates. This is a geometric duplicate
screen for the local atlas, without a literature novelty claim.

## Replay and drawing data

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/oblique-joint-frontier.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/oblique-frontier-early-period.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/oblique-frontier-verify.py
```

The first two commands regenerate and compare the complete certificates.
No random seeds or timeouts enter either search. A patch row `[s,l,P]`
gives species, largest squared distance of a selected gap so far, and the
Cartesian vertex cycle of the placed polygon. Draw consecutive prefixes
for the fronts. The original demonstration is `best`; the larger batch's
strongest saved packing without a detected period is `deepest`. A periodic
witness has `vectors` and a list `tiles` of `[species,vertices]` to repeat
under their lattice. Exact data for the additional cells are retained in
`periods[*].witness`. These cells certify the existence of periodic plane
tilings for the corresponding shapes. All other results concern the
finite placements and the indicated search domain.
