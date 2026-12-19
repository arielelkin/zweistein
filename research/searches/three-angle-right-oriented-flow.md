# Oriented incidence feasibility for all three persistent right profiles

18 December 2026. **Necessary-condition model, independent review requested.**
The input profiles are the two words 01022 and 01202, identified as 0 and
1. The profiles are 00, 01 and 11. The star hypotheses and block bound
are those of the [transverse lemma](../lemmas/three-angle-right-bank-transverse-equations.md).
The model uses normalized limiting tile-reference counts. It allows either
species to have zero frequency.

For each type, count occurrences within distance R of an arbitrary fixed
origin. All type counts are O(R²) and total tile count is Ω(R²). Divide
by the latter and take a common subsequence of radii along which the
finite vector converges. Region membership can change by O(R) for each
local incidence bijection, since the type diameter is bounded. An event
count confines its contributing tiles to a bounded-width enlargement
of the annulus and uses only boundedly many incidences per tile. The
resulting nonnegative frequencies satisfy every equation below exactly.
For a positive-frequency type its metric equations and strict inequalities
hold in the original metric.

## Type sets and incidence equations

A directed native side records the indexed corner at its start and an
increment ±1 around the native word. Each bank consists of a single
directed native side, or two sides with right corners at the internal
join. A block records an ordered left and right bank viewed from its
initial point along the supporting line. Identify a block with its
reverse by reversing the two side lists, reversing their individual
directions and swapping left and right. Reflection in the supporting line
does not identify the two banks. The allowed endpoint labels are the
pairs from a full triple, or right/right. A right/right endpoint requires
a one-by-one block to a full triple by transverse pairing. Both banks
have equal length. For a two-by-two block the first side lengths differ,
since the two internal joins must be distinct.

At an internal join on the left bank, the companions to the first
and second native sides appear in that order on the left and right
of the outgoing transverse ray. On the right bank the order reverses.
The frequency of either ordered pair obtained at internal joins must
equal its frequency at right/right block endpoints. This simultaneously
imposes whole-side transverse equalities and links the incidence of
the transverse and longitudinal blocks. Two opposite internal joins
are counted separately. A reversal-invariant block still contributes
two endpoint occurrences.

At a full triple, choose a clockwise cyclic list consisting of one
indexed alpha corner and two indexed beta corners, and an independent
handedness for each. The two sides at each corner have opposite cyclic
increments. The full triple ray between each corner and the next
contributes one ordered directed side pair. Match its frequency with
that of the same pair at ordinary block endpoints. For each indexed
nonright corner, total frequency at full triples is its species tile
frequency. Likewise for each indexed right corner at transverse
endpoints. Normalize the two species frequencies to total 1.

Writing N for limiting tile counts in this normalization, right and
nonright corner incidence give N T junctions and N full triples.
Exactly N blocks are transverse and the remaining N blocks each
connect two full triples. The latter have N two-side banks, one for
each internal T, and N single-side banks, one per nonright native slot.
The correspondence between single-side ordinary banks and nonright
slots holds pointwise. A right endpoint belongs either to a transverse
block or to the interior of a two-side bank.

These equations are a relaxation. The variables do not identify
individual tiles or impose simultaneous geometric embeddings. In
particular, a rational feasible incidence vector alone supplies no
torus assembly. An UNSAT result for the full linear relaxation
would exclude all angle values in the relevant profile. At a fixed
angle, the option to add exact vector closure makes the test stronger
while restricting its interpretation to that angle.

## Replay

The script is [three-angle-right-oriented-flow.py](three-angle-right-oriented-flow.py).
Its variables are real, and the solver receives only rational
linear arithmetic with Boolean combinations. With no alias option it
leaves all equality choices free. With `--alias i j` it imposes equality
exactly on that pair and inequality on all other distinct indexed
right-incident slots. Slot numbers 0–4 belong to the first species
and 5–9 to the second one. The `--closure` option adds the two vector
closure equations per species at cos(b) = 3/5 and sin(b) = 4/5, with
exterior turn b at beta and π−2b at alpha. It uses exact integer
rotations divided by powers of 25. Z3 4.16.0, random seed 0. Timeout default
20,000 milliseconds. The script prints the solver status, the reason
for an unknown result, and a rational metric and species frequency
projection for SAT.

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-oriented-flow.py 11 --alias 0 2 --timeout 10000

No plane tiling or geometry certificate is asserted by this model.

## Uniform single-alias exclusion conditional on neither singleton tiling

If a species fails to appear within uniformly bounded distance of every
point, translate disks of unbounded radius with no references of that
species to the origin. Shrinking each radius by the fixed maximum tile
diameter leaves disks covered by the other species alone. Compactness
of congruent tile placements yields a singleton tiling. For this
compactness step, each tile meeting a fixed disk has a bounded reference
position, orientation in a compact orthogonal group, and an interior
disk of fixed positive radius disjoint from the other tiles’ interiors.
After passing to subsequences on increasing disks, the limiting
placements cover every disk and preserve disjoint interiors. Thus if
neither singleton tiles, each species has a positive lower bound on
its fraction of tile references in large disks. Use a fixed disk radius
guaranteed to meet the species, and pack disjoint such disks into the
large disk to obtain the quadratic lower bound. This justifies adding
strict positivity of both normalized species frequencies.

An equality signature has rank one if precisely two of the eight
right-incident slots have a common length and the other six lengths
are distinct from that length and each other. The full rank-one domain
has 28 possible pairs per profile, reduced to 16 by species exchange
when both words are the same. With both species frequencies positive,
all 60 cases were UNSAT in the rational linear model without closure.
Thus, conditional on model verification, a persistent right-profile
witness either has a singleton alternative or requires at least two
independent right-slot length equalities. Together with the reviewed
[host-deficit necessity](../lemmas/three-angle-right-alpha-host-deficit.md),
this excludes every rank-zero and rank-one signature for such pairs.
No numerical geometry is used in this implication. The result is a
solver replay, with no independent UNSAT proof certificate yet.

For each of 00, 01 and 11 run:

    mise exec -- conda run --no-capture-output -n arisearch python research/searches/three-angle-right-oriented-flow.py 11 --sweep 1 --both --timeout 5000

Replace 11 with the selected profile. Detailed [rank-one replay output](../certificates/three-angle-right-oriented-flow-rank1.txt).
The model can omit block length and prefix implications with
`--incidence-only` for diagnosis. Pure incidence is insufficient:
all 16 rank-one cases for profile 00 become SAT in that relaxation.

## Rank-two domain

Rank two means either three mutually equal slots or two disjoint
equal pairs, with all other lengths distinct among right-incident
slots. The 266 raw signatures per profile are the 56 triples and
210 disjoint-pair choices. The equal-word cases have 142 signatures
after quotienting by species exchange. Test with both species
frequencies positive and no closure, using `--sweep 2 --both --timeout 1200`
under the same command as above. The timeout is per signature. The command asserts the expected slot set
for each profile before enumeration. It rejects alias endpoints outside
the right-incident slot set.
The [rank-two replay output](../certificates/three-angle-right-oriented-flow-rank2.txt)
distinguishes SAT, UNSAT and timeouts. Its SAT witnesses are projections
of the solver model and give no plane tilings. The remaining signatures
can be tested with continuous-angle closure and stronger local
constraints.

## Removing zero-frequency types before using geometric invariants

The finite support of a limiting frequency vector can be realized as
an allowed type set of another persistent witness at the same metric.
Fix a disk radius M. Along the radii defining the vector, all
zero-frequency events together occupy o(R²) reference positions.
The area within distance M plus a fixed diameter bound of their
positions is o(R²) for fixed M. Inside the large disk, find a
translated disk of radius M whose local events avoid all those types.
Let M tend to infinity.

For this compactness step the geometry of each allowed neighboring
tile placement across a positive-length contact belongs to a finite
list relative to a fixed tile pose. The two orientations of the
neighbor are determined by alignment of its indexed contact side.
Its offset is a difference of two prefixes of banks of length at
most two, starting at a simultaneous endpoint. Fix an interior
reference tile meeting the center of each disk, and normalize its
position and direction by a rotation and translation, retaining its
handedness. The possible finite rooted neighborhoods in the side-contact
graph are then finite, since each step has finite options. Extract
an exact rooted diagonal subsequence. Coverage survives because all
tiles meeting a disk of fixed radius are at bounded graph distance
from the reference tile, uniformly in the chosen disks. A small
perturbation of a segment inside a slightly larger disk avoids all
vertices and crosses only positive-length interfaces, and the number
of encountered tiles is bounded by the disk packing bound. Incidence
types stabilize on these neighborhoods and the limiting tiling uses
only positive-frequency types of the original averaged vector.

One can therefore apply the [area-form test](../lemmas/three-angle-bank-area-test.md)
using the span of the equal-bank rows of only the supported blocks.
Its integration needs equalities for actually occurring blocks;
including every accidental bounded-sum equality is optional. This
imposes an additional test on supports that pass the incidence
relaxation. This support reduction and the area test have not been
implemented in the search.

An [independent formulation](../reviews/three-angle-right-oriented-flow.py)
eliminates transverse variables and uses unordered ray pairs. Its
[complete replay](../certificates/three-angle-right-flow-review.txt)
found the following status counts for rank two with both frequencies
positive and closure omitted. These are counts of the relaxation.

| Profile | UNSAT | SAT |
| --- | ---: | ---: |
| 00 | 104 | 38 |
| 01 | 204 | 62 |
| 11 | 118 | 24 |
| Total | 426 | 124 |

An earlier CLI version selected the wrong slots of word 01022 because
it compared a character from the profile to an integer. The output
files were replaced after deriving the slot sets from the cyclic
words and adding exact domain assertions. The independent enumeration
uses explicit nonright slot indices and checks the same three profiles.

Replay the independent formulation with:

    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/three-angle-right-oriented-flow.py

The oriented replay gave 413 UNSAT, 116 SAT and 21 timeouts. Its
signature set matched the independent enumeration exactly. A
per-signature comparison agreed on all 529 conclusive oriented
decisions. The independent replay resolved the 21 timeouts as
13 UNSAT and 8 SAT.
